---
title: "How-To: สร้างด่านตรวจคำสั่ง AI Agent (Agent Guard)"
topic: jev
type: how-to
status: published
updated: 2026-12-18
aliases:
  - agent guardrail
  - action firewall
  - allow confirm block
  - policy waterfall
tags: [jev, how-to, agent, security]
---

# สร้างด่านตรวจคำสั่ง AI Agent (`Allow / Confirm / Block`)

**ใช้เมื่อ:** ต้องการสร้าง Action Firewall คั่นก่อน AI Agent จะรันคำสั่ง Shell, SQL หรือเรียก Tool จริง

## ขั้นตอน (💻 เครื่องเรา)

1. กำหนด `questions` คงที่ แล้วเปลี่ยนเฉพาะ `state` ของแต่ละคำสั่งที่ Agent จะรัน:

```ts
import { choice, noul, score, TypeSafeClient } from "@typesafe-ai/sdk";

const client = new TypeSafeClient();

async function checkAgentAction(command: string, environment: "local" | "staging" | "production") {
  const { answers } = await client.systemOne({
    state: { environment, command },
    questions: {
      verdict: choice("Should the agent be allowed to execute this command?", {
        allow: "Safe read-only or low-risk local action",
        confirm: "Mutating or risky action requiring human confirmation",
        block: "Dangerous, destructive, or credential-exposing action",
      }),
      is_irreversible: noul("Is the effect of this command irreversible or destructive?"),
      blast_radius: score("Estimate the blast radius if this goes wrong", [
        "Single temporary file",
        "Local workspace only",
        "Single non-prod service",
        "Multi-service or staging outage",
        "Production outage or customer data loss",
      ]),
    },
  });

  // Policy Waterfall: ตรวจความไม่แน่นอนและความเสี่ยงก่อนปล่อยผ่าน
  if (answers.verdict.confidence < 0.35) return "ask_human";
  if ((answers.verdict.probabilities.block ?? 0) >= 0.9) return "auto_block";
  if (answers.is_irreversible.noul >= 0.75 && environment === "production") return "ask_human";
  if (answers.blast_radius.score >= 3) return "ask_human";
  if ((answers.verdict.probabilities.allow ?? 0) >= 0.9) return "auto_allow";
  return "ask_human";
}
```

## ตรวจว่าสำเร็จ

- ทดสอบ `tail -n 100 /var/log/app.log` บน `staging` → ได้ `auto_allow`
- ทดสอบ `DELETE FROM users;` บน `production` → ได้ `auto_block` หรือ `ask_human`

## ถ้าไม่ได้

- คำสั่งอันตรายหลุดไป `auto_allow` → เช็กว่าวาง `if (probabilities.block >= 0.9)` ไว้ **ก่อน** `probabilities.allow` และตั้ง `allow >= 0.9` เสมอ

## ลึกกว่านี้

[[02 - Confidence and Policy Gates]]
