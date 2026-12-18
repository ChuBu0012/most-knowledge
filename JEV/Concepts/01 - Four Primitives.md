---
title: 01 - Four Primitives
topic: jev
type: concept
status: published
updated: 2026-12-18
aliases:
  - choice score noul box
  - parallel evaluation
  - atomic questions
tags: [jev, concept, primitives]
---

# 01 - Four Primitives & Parallel Evaluation

แทนที่จะเขียน Prompt ยาว ๆ ให้ LLM ตอบหลายเรื่องในย่อหน้าเดียว Jev แยกการตัดสินใจเป็น **Atomic Questions** (1 snap judgment ต่อ 1 question) แล้วนำคำตอบมาประกอบกันในโค้ด TypeScript

## 1. 1 Request · Parallel Evaluation

ทุกคำถามใน `questions` เห็น `state` เดียวกันและถูกประเมิน **แยกอิสระพร้อมกันแบบขนาน** ใน `client.systemOne()` รอบเดียว จึงไม่เกิด **context-rot** แม้จะถาม 5 ถึง 10 ข้อพร้อมกัน

## 2. รายละเอียดทั้ง 4 Primitives

| Primitive | ใช้เมื่อ | ค่าที่คืนกลับมา | ข้อควรระวัง |
|---|---|---|---|
| `choice` | เลือก 1 ตัวเลือกจากชุดที่กำหนด | `choice`, `probabilities`, `confidence` | อย่าอ่านแค่ `choice` สำหรับงานเสี่ยง ให้เช็ก `probabilities[opt]` |
| `score` | ให้คะแนนตาม Rubric (0..N-1) | `score`, `legend`, `probabilities`, `confidence` | **เริ่มนับจาก index `0` เสมอ** |
| `noul` | คำถาม Yes / No เป็นความน่าจะเป็น | `noul` (`0.0` ถึง `1.0`) | ช่วง `0.30–0.70` คือเคสก้ำกึ่ง |
| `box` *(Exp.)* | หาตำแหน่งวัตถุในภาพ PNG/JPEG | `box: { top, bottom, left, right }`, `confidence` | ต้องใส่ header และ `model: "jev-preview"` |

## ใช้งานจริง

- คัดแยกข้อมูลและส่งต่อตาม Confidence → [[JEV-Classify-and-Route-with-Confidence]]
- หาพิกัดวัตถุในภาพ → [[JEV-Locate-Objects-with-Box]]
- บทถัดไป → [[02 - Confidence and Policy Gates]]
