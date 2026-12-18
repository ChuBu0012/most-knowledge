---
title: 00 - JEV System One Overview
topic: jev
type: concept
status: published
updated: 2026-12-18
aliases:
  - system one model
  - RLCD
  - Jevons Paradox
tags: [jev, concept, overview]
---

# 00 - JEV System One Overview

**Jev** คือโมเดลประเภท **System One** จาก [TypeSafe AI](https://docs.typesafe.ai/introduction) ที่สร้างขึ้นภายใต้แนวคิด **"Don't Chat. Decide."**, ออกแบบมาเพื่อเป็นตัวตัดสินใจความเร็วสูงในระบบ Automation (Machine-to-Machine) ไม่ใช่แชตบอทสำหรับเขียนบทความหรือสร้างโค้ด

## 1. ทำไม LLM ทั่วไปถึงฝืดในงาน Automation?

| มิติ | Traditional LLM (System 2 / Chat) | Jev (System One / Decision) |
|---|---|---|
| **วิธีสร้างคำตอบ** | Autoregressive เดาคำทีละ token แม้ตอบ Yes/No | ประมวลผล `state` + `questions` รอบเดียวแล้วคืนความน่าจะเป็น |
| **โครงสร้างผลลัพธ์** | Text / JSON Mode (ยังมีโอกาสหลุด key) | Typed Schema 100% ตาม Primitive ที่กำหนด |
| **การวัดความมั่นใจ** | ไม่มีค่าความมั่นใจที่ calibrate มาเพื่อทำ Routing | คืน `probabilities` และ `confidence` พร้อมเขียน `if/else` |
| **ราคา Output** | คิดเงินตามจำนวน Output tokens | **Output ฟรี ($0)** คิดเฉพาะ Input tokens |

## 2. RLCD และ Jevons Paradox

- **RLCD (Reinforcement Learning for Calibrated Decisions):** แทนที่จะฝึกแบบ RLHF เพื่อเอาใจมนุษย์ในการสนทนา Jev ถูกฝึกให้ค่าความน่าจะเป็น (`probabilities`) และ `confidence` สะท้อนความแน่นอนจริง เพื่อนำไปตั้ง threshold ในโค้ดได้อย่างปลอดภัย
- **System 1 vs System 2:** System 1 คือการตัดสินใจแบบฉับพลัน (Gut-check) สำหรับงานซ้ำ ๆ ปริมาณมาก ส่วน System 2 คือ LLM ทั่วไปที่เก็บไว้ใช้เฉพาะงานที่ต้องการการคิดวิเคราะห์ซับซ้อน
- **Jevons Paradox:** ที่มาของชื่อ "Jev": เมื่อต้นทุนการตัดสินใจด้วย AI ถูกลงและเร็วขึ้น นักพัฒนาจะนำ AI ไปใส่ในทุก `if` statement ของซอฟต์แวร์

## 3. โครงสร้างราคา

- **Input Tokens:** `$0.042 / 1M` (หรือ `$42 / 1B` บน TypeSafe / OpenRouter)
- **Output Tokens:** **ฟรี ($0)** เพราะไม่ได้สร้างข้อความยาว

## ใช้งานจริง

- ตั้งค่าโปรเจกต์และรันครั้งแรก → [[JEV-Setup-Project-and-Key]]
- บทถัดไป → [[01 - Four Primitives]]
