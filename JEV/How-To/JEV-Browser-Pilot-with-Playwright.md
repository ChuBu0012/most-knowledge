---
title: "How-To: ทำ Browser Automation ด้วย Playwright + JEV"
topic: jev
type: how-to
status: published
updated: 2026-12-18
aliases:
  - jev browser pilot
  - playwright dom candidates
  - human handoff browser
tags: [jev, how-to, playwright, browser]
---

# ทำ Browser Automation ด้วย Playwright + JEV

**ใช้เมื่อ:** ต้องการให้ Agent อ่านหน้าเว็บแล้วตัดสินใจคลิกปุ่ม/กรอกฟอร์ม โดยสกัดเฉพาะ DOM candidates ที่โต้ตอบได้ให้ Jev เลือกและหยุดรอคนเมื่อไม่มั่นใจ

## ขั้นตอน (💻 เครื่องเรา)

1. ติดตั้ง Playwright และ Chromium (ทำครั้งเดียว):

```bash
npm install playwright
npx playwright install chromium
```

2. สกัดเฉพาะ element ที่คลิกได้จากหน้าเว็บ (แทนการส่ง HTML ทั้งหน้า) แล้วส่งเป็น `state`:

```ts
import { choice, noul, TypeSafeClient } from "@typesafe-ai/sdk";

const client = new TypeSafeClient();

const domCandidates = {
  btn_edit_addr: "button: 'Edit Address'",
  btn_place_order: "button[primary]: 'Place Order ($49.00)'",
  link_cancel: "a: 'Cancel and return to cart'",
};

const { answers } = await client.systemOne({
  state: {
    goal: "Submit checkout order without changing shipping address",
    dom_candidates: domCandidates,
  },
  questions: {
    next_action: choice("Which DOM element should the agent click next?", domCandidates),
    needs_human_confirm: noul("Does this click trigger a final payment or irreversible action?"),
  },
});

if (answers.next_action.confidence < 0.6 || answers.needs_human_confirm.noul >= 0.7) {
  console.log("PAUSE -> Ask human before clicking:", answers.next_action.choice);
} else {
  console.log("AUTO-CLICK:", answers.next_action.choice);
}
```

## ตรวจว่าสำเร็จ

- ดูโค้ดเต็มใน `/Users/most-too/Desktop/JEV/examples/03-browser-pilot.ts`
- สำหรับ `btn_place_order` ระบบต้องเลือก `btn_place_order` และหยุดที่ `PAUSE -> Ask human`

## ถ้าไม่ได้

- ค่า `confidence` ต่ำตลอด → DOM candidate มีชื่อซ้ำกันหรือกำกวม ให้ใส่ text/role ที่ชัดเจนขึ้นตอนสกัด

## ลึกกว่านี้

[[01 - Four Primitives]] · [[02 - Confidence and Policy Gates]]
