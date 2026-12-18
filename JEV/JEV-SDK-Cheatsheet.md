---
title: "JEV SDK Cheatsheet (@typesafe-ai/sdk)"
topic: jev
type: reference
status: published
updated: 2026-12-18
aliases:
  - jev cheatsheet
  - typesafe sdk syntax
  - choice score noul box syntax
  - "@typesafe-ai/sdk"
  - jev syntax
tags: [jev, typesafe-ai, cheatsheet, typescript]
---

# JEV SDK Cheatsheet (`@typesafe-ai/sdk`)

## Client & Basic Call

```ts
import { choice, score, noul, box, image, TypeSafeClient } from "@typesafe-ai/sdk";

// อ่าน TYPESAFE_API_KEY จาก env อัตโนมัติ
const client = new TypeSafeClient();

const { answers, usage } = await client.systemOne({
  state: { ticket: "..." }, // string | JSON object | image(...)
  questions: {
    // ประเมินแบบ Parallel ใน 1 request
  },
});
```

## 4 Primitives

| Helper | Input | Output | หมายเหตุ |
|---|---|---|---|
| `choice(instr, { k: desc })` | Record ของตัวเลือก | `{ choice, probabilities, confidence }` | เช็ก `probabilities[k]` สำหรับงานเสี่ยง |
| `score(instr, [l0, l1, ...])` | Array ของ Rubric | `{ score, legend, probabilities, confidence }` | **`score` เริ่มนับจาก `0` เสมอ** |
| `noul(instr, { true?, false? })` | คำถาม Yes/No | `{ noul }` (`0.0..1.0`) | `>= 0.7` Yes, `<= 0.3` No |
| `box(instr)` | รูปภาพ PNG/JPEG | `{ box: { top, bottom, left, right }, confidence }` | ต้องใส่ header + `model: "jev-preview"` |

## Experimental Image & Box

```ts
import { openAsBlob } from "node:fs";

const visionClient = new TypeSafeClient({
  defaultHeaders: { "TypeSafe-Danger-Zone-Images": "true" },
});

const { answers } = await visionClient.systemOne({
  model: "jev-preview",
  state: image(await openAsBlob("./photo.jpg")), // PNG หรือ JPEG เท่านั้น
  questions: {
    target: box("Primary object in the photo"),
  },
});
```

## Threshold Defaults ([Confidence Docs](https://docs.typesafe.ai/confidence))

| ค่าที่เช็ก             | เกณฑ์แนะนำ             | การตัดสินใจ                             |
| ---------------------- | ---------------------- | --------------------------------------- |
| `noul`                 | `>= 0.70` / `<= 0.30`  | ช่วง `0.30–0.70` ให้คนตรวจ              |
| `probabilities[risky]` | `>= 0.90`              | Action เสี่ยงสูง (โอนเงิน / ลบ / บล็อก) |
| `confidence`           | `< 0.35` หรือ `< 0.40` | โมเดลลังเล → Human Triage               |

## ลึกกว่านี้

- [[01 - Four Primitives]]
- [[02 - Confidence and Policy Gates]]
- [[JEV-Home|JEV Knowledge Home]]
