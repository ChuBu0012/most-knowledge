---
title: "How-To: สร้าง Pipeline คัดกรองและให้คะแนนหลายมิติ"
topic: jev
type: how-to
status: published
updated: 2026-12-18
aliases:
  - composite scoring
  - speculative fan-out
  - companion noul
  - screen with noul
tags: [jev, how-to, patterns, scoring]
---

# สร้าง Pipeline คัดกรองและให้คะแนนหลายมิติ

**ใช้เมื่อ:** ต้องการประเมินข้อมูลหลายด้านพร้อมกัน (เช่น คัดกรองใบสมัคร/Ticket) โดยลดค่าใช้จ่ายด้วย Noul Screen และปรับน้ำหนักคะแนนในโค้ดได้โดยไม่ต้องแก้ Prompt

## ขั้นตอน (💻 เครื่องเรา)

1. ส่ง `Screen with Noul` + `Companion Noul` + `Score` หลายมิติใน 1 request:

```ts
import { choice, noul, score, TypeSafeClient } from "@typesafe-ai/sdk";

const client = new TypeSafeClient();

const { answers } = await client.systemOne({
  state: {
    candidate: "5 years TypeScript & Node.js, built payment APIs, led 3-person team.",
  },
  questions: {
    meets_minimum: noul("Does the candidate meet core TypeScript backend requirements?"),
    ts_depth: score("Rate TypeScript depth", ["None", "Junior", "Mid", "Senior", "Staff"]),
    leadership: score("Rate leadership", ["None", "Mentor", "Team Lead", "Manager", "Director"]),
    system_design: score("Rate system design", ["None", "Basic", "Solid", "Strong", "Principal"]),
  },
});
```

2. คัดกรองด้วย `noul` ก่อน แล้วคำนวณ **Composite Score** ด้วยการ normalize หารด้วยคะแนนสูงสุด (`4`):

```ts
if (answers.meets_minimum.noul < 0.5) {
  console.log("SCREENED OUT (skip ranking)");
} else {
  const finalScore =
    (answers.ts_depth.score / 4) * 0.45 +
    (answers.system_design.score / 4) * 0.35 +
    (answers.leadership.score / 4) * 0.20;

  console.log("Composite Score (0..1):", finalScore.toFixed(2));
}
```

## ตรวจว่าสำเร็จ

- เมื่อเปลี่ยนสัดส่วนน้ำหนัก (เช่น เพิ่ม `leadership` จาก `0.20` เป็น `0.40`) ผลอันดับเปลี่ยนทันทีโดยไม่ต้องยิง API ใหม่หรือแก้คำถาม

## ถ้าไม่ได้

- ค่า `finalScore` เกิน `1.0` → เช็กว่าผลรวมน้ำหนักเท่ากับ `1.0` และหารด้วย `criteria.length - 1` (เช่น 5 ระดับให้หารด้วย `4`)

## ลึกกว่านี้

[[03 - Production Patterns]]
