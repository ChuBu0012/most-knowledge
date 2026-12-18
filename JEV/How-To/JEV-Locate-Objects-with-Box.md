---
title: "How-To: หาพิกัดวัตถุในรูปภาพด้วย image() และ box()"
topic: jev
type: how-to
status: published
updated: 2026-12-18
aliases:
  - jev box primitive
  - TypeSafe-Danger-Zone-Images
  - jev-preview
  - หาตำแหน่งในรูปภาพ
tags: [jev, how-to, vision, box]
---

# หาพิกัดวัตถุในรูปภาพด้วย `image()` และ `box()`

**ใช้เมื่อ:** ต้องการให้ Jev ระบุพิกัดกรอบสี่เหลี่ยม (`top`, `bottom`, `left`, `right` ช่วง `0..1`) ของวัตถุในภาพ PNG หรือ JPEG

## ขั้นตอน (💻 เครื่องเรา)

1. สร้าง `TypeSafeClient` โดยส่ง Header `"TypeSafe-Danger-Zone-Images": "true"` (บังคับสำหรับ Experimental Image)
2. ระบุ `model: "jev-preview"` และส่งรูปภาพผ่าน `image(await openAsBlob(...))`:

```ts
import { openAsBlob } from "node:fs";
import { box, image, noul, TypeSafeClient } from "@typesafe-ai/sdk";

const visionClient = new TypeSafeClient({
  defaultHeaders: { "TypeSafe-Danger-Zone-Images": "true" },
});

const { answers } = await visionClient.systemOne({
  model: "jev-preview",
  state: image(await openAsBlob("./sample-product.jpg")), // รองรับเฉพาะ PNG หรือ JPEG
  questions: {
    target_box: box("The primary product or object in the image"),
    is_damaged: noul("Is there visible physical damage on the object?"),
  },
});

console.log(answers.target_box.box); // { top, bottom, left, right } ค่า 0..1
```

## ตรวจว่าสำเร็จ

- ได้ค่า `box` เป็นสัดส่วน `0..1` พร้อม `confidence` (หากต้องการแปลงเป็น pixel บนภาพขนาด `W x H` ให้คูณ `left * W`, `top * H`)

## ถ้าไม่ได้

- Error เรื่อง Image header หรือ model → ตรวจว่าใส่ `"TypeSafe-Danger-Zone-Images": "true"` และ `model: "jev-preview"` ครบทั้งสองจุด
- ส่งไฟล์ `.webp` หรือ `.gif` แล้ว error → แปลงเป็น **PNG** หรือ **JPEG** ก่อนส่ง

## ลึกกว่านี้

[[01 - Four Primitives]] · [[JEV-SDK-Cheatsheet]]
