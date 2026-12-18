---
title: 03 - Production Patterns
topic: jev
type: concept
status: published
updated: 2026-12-18
aliases:
  - speculative fan-out
  - screen with noul
  - companion noul
  - composite scoring
tags: [jev, concept, patterns]
---

# 03 - Production Patterns

รูปแบบสถาปัตยกรรมที่แนะนำใน [TypeSafe Patterns](https://docs.typesafe.ai/patterns) เพื่อลดต้นทุน เพิ่มความเร็ว และป้องกันเคสหลุดในระบบจริง

## 1. Patterns ลดต้นทุนและความเร็ว

- **Speculative Fan-out:** ส่งคำถามหลัก + คำถามเฉพาะทางทั้งหมดใน 1 `systemOne()` call (เพราะประเมินแบบ Parallel อยู่แล้ว) แล้วค่อยเลือกอ่านเฉพาะคำตอบที่ตรงเงื่อนไขใน TypeScript
- **Screen with a Noul First:** ใช้ `noul()` ราคาถูกเป็นด่านคัดกรองแรก ก่อนส่งข้อมูลต่อไปยังขั้นตอนหรือ LLM (System 2) ที่ช้าและแพงกว่า

## 2. Patterns เพิ่มความปลอดภัยและกันเคสหลุด

- **Companion Noul:** แนบ `noul` คู่กับ `choice` เพื่อถามว่า *"ข้อความนี้เข้าพวกกับตัวเลือกที่มีจริงไหม?"* ป้องกันไม่ให้ `choice` บังคับเลือกตัวเลือกมั่วเมื่อเจอข้อมูลนอกขอบเขต
- **Routing by Confidence / Probability:** แยกเคสความมั่นใจต่ำส่งคน และตั้ง threshold สูงขึ้นสำหรับ Action เสี่ยง

## 3. Composite Scoring (แยกคะแนนแล้วถ่วงน้ำหนักในโค้ด)

แทนที่จะถาม *"ให้คะแนนผู้สมัครคนนี้ที"* ในข้อเดียว ให้แยกเป็นหลาย `score()` อิสระ (เช่น `ts_depth`, `system_design`, `leadership`) แล้วนำมา Normalize (`score / (levels - 1)`) และคูณ Weight ใน TypeScript ข้อดีคือปรับ Priority ได้ทันทีโดยไม่ต้องแก้ Prompt

## ใช้งานจริง

- สร้าง Pipeline คัดกรองและให้คะแนนหลายมิติ → [[JEV-Composite-Scoring-Pipeline]]
- กลับไปหน้าหลัก → [[JEV-Home|JEV Knowledge Home]]
