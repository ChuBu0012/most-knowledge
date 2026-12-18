---
title: "How-To: คัดแยกข้อมูลและส่งต่อตาม Confidence"
topic: jev
type: how-to
status: published
updated: 2026-12-18
aliases:
  - jev classify
  - confidence routing
  - choice score noul threshold
  - แยกเคสก้ำกึ่งให้คนตรวจ
tags: [jev, how-to, routing, confidence]
---

# คัดแยกข้อมูลและส่งต่อตาม Confidence

**ใช้เมื่อ:** ต้องการจัดหมวดหมู่ข้อความ (เช่น Support Ticket) แล้วแยกเคสที่มั่นใจสูงส่งอัตโนมัติ กับเคสลังเลส่งให้คนตรวจ

## ขั้นตอน (💻 เครื่องเรา)

1. ส่งคำถาม `choice`, `score`, `noul` พร้อมกันใน `client.systemOne()` รอบเดียว:

```ts
import { choice, noul, score, TypeSafeClient } from "@typesafe-ai/sdk";

const client = new TypeSafeClient();

const { answers } = await client.systemOne({
  state: {
    ticket: "Payment API returned 500 for all checkouts for 15 minutes.",
  },
  questions: {
    team: choice("Which team should handle this ticket?", {
      technical: "API errors, bugs, outages",
      billing: "Invoices, refunds, payment failures",
      sales: "Pricing, upgrades, contracts",
    }),
    urgency: score("How urgent is this issue?", [
      "Low - general question",
      "Medium - minor inconvenience",
      "High - degraded experience",
      "Critical - production blocked",
    ]),
    is_urgent: noul("Does this block production or require immediate action?"),
  },
});
```

2. เขียน `if/else` ตัดสินใจจาก `confidence`, `probabilities`, และ `noul`:

```ts
const isDefinitelyUrgent = answers.is_urgent.noul >= 0.7;
const isBorderline = answers.is_urgent.noul > 0.3 && answers.is_urgent.noul < 0.7;
const techProb = answers.team.probabilities.technical ?? 0;

if (answers.team.confidence < 0.4) {
  console.log("Route -> HUMAN TRIAGE (low confidence)");
} else if (isDefinitelyUrgent && techProb >= 0.85) {
  console.log("Route -> AUTO-PAGE On-Call");
} else if (isBorderline) {
  console.log("Route -> Senior Support Review");
} else {
  console.log(`Route -> ${answers.team.choice} queue`);
}
```

## ตรวจว่าสำเร็จ

- รัน `node --env-file=.env index.ts` แล้วได้ผล routing ชัดเจน
- ลองเปลี่ยนข้อความใน `state.ticket` เป็นเคสก้ำกึ่ง (เช่น `"Dashboard feels slow, also how much is Pro plan?"`) ต้องถูกส่งไป `HUMAN TRIAGE` หรือ `Senior Support Review`

## ถ้าไม่ได้

- `score` ไม่ตรงกับที่คิด → จำไว้ว่า `score` เริ่มนับจาก **`0`** (`0..3` สำหรับ 4 ระดับ)
- เคสที่ไม่เข้าพวกถูกบังคับเลือก 1 ทีม → เพิ่ม Companion Noul (ดูใน [[JEV-Composite-Scoring-Pipeline]])

## ลึกกว่านี้

[[01 - Four Primitives]] · [[02 - Confidence and Policy Gates]]
