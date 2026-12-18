---
title: "How-To: วางระบบ Eval, คุม GCA Loop Budget และ Optimize ด้วย DSPy"
topic: ai-agent-engineering
type: how-to
status: published
updated: 2026-12-18
aliases:
  - Trajectory Evaluation
  - GCA maxIterations Loop Budget
  - DSPy SIMBA GEPA Overfitting
  - LLM-as-a-Judge Regression
tags: [ai-agent-engineering, ai, agent-engineering, evaluation, gca, dspy, how-to]
---

# วางระบบ Eval, คุม GCA Loop Budget และ Optimize ด้วย DSPy

**ใช้เมื่อ:** ต้องการคุม Cognitive Loop ไม่ให้วนไม่รู้จบ วัดผล Agent ก่อนปล่อยจริง และปรับจูน Prompt อย่างเป็นระบบ

## ขั้นตอน (คุม Loop + วัดผล + Optimize)

### 1. ตั้ง Termination Guardrails ให้ GCA Loop

ทุก Autonomous Loop ต้องกำหนด 3 ค่านี้ในระดับโค้ดเสมอ:
- **`maxIterations`** เพดานจำนวนรอบสูงสุด (เช่น 4–6 รอบ) เพื่อกัน Infinite Loop
- **`tokenBudget` และ `timeout`** เพดานค่าใช้จ่ายและเวลารอต่อ 1 คำขอ รวมถึง Fallback เมื่อ Tool ล่ม
- **State Compression** สรุปรอบที่จบแล้วเหลือเฉพาะ Working State ก่อนส่งเข้ารอบถัดไป

### 2. สร้างชุด Eval ที่วัดทั้ง Trajectory และ Outcome

- แยกชุดข้อมูลเป็น **Train / Dev Set** กับ **Untouched Test Set** (20–50 ตัวอย่างขึ้นไป) ห้ามนำ Test Set ไปจูน Prompt
- เขียน Metric ให้ตรวจครบ 3 จุด: เรียก Tool ถูกตัวและถูกลำดับหรือไม่ (**Trajectory**), รูปแบบข้อมูลตรงสเปกหรือไม่ (**Constraint**) และแก้โจทย์จบจริงหรือไม่ (**Outcome / LLM-as-a-Judge**)

### 3. ปรับจูนเชิงโปรแกรมด้วย DSPy (แทนการแก้ String ด้วยมือ)

1. ประกาศงานเป็น **Signature** (เช่น `question, trajectory, tools -> next_tool, args`) แยกสเปกออกจากตัว Prompt
2. รัน Optimizer อย่าง `SIMBA` หรือ `GEPA` บน Train/Dev Set โดยใช้ Metric จากข้อ 2
3. เปิดอ่าน **Compiled Artifacts** เพื่อเช็กคำสั่งและ Few-shot Examples ที่สร้างออกมา ก่อนวัดผลซ้ำบน **Untouched Test Set** และ Regression Suite

## ตรวจว่าสำเร็จ

- เมื่อจำลอง Tool Error ติดต่อกัน GCA Loop หยุดทำงานตาม `maxIterations` และ Escalate อย่างปลอดภัยแทนการเดาคำตอบ
- คะแนนบน **Untouched Test Set** เพิ่มขึ้นใกล้เคียงกับ Train Set (ไม่เกิด Overfitting) และไม่ทำเคส Regression เดิมพัง

## ถ้าไม่ได้

- **คะแนน Train สูงมากแต่ Test ร่วง** → จำนวนตัวอย่างน้อยเกินไปหรือใช้ Trainset ซ้ำกับ Test; เพิ่มความหลากหลายของข้อมูลและเช็ก Overfitting
- **Agent ได้คะแนน Outcome ดีแต่เรียก Tool มั่ว** → Metric วัดเฉพาะ Exact Match คำตอบสุดท้าย; เพิ่ม Penalty สำหรับ Trajectory ที่เรียก Tool ผิดลำดับ

## ลึกกว่านี้

- [[Agent-Production-HITL-Eval-GCA|Multi-Agent, HITL, Eval, Production และ GCA (Groups 8–12)]]
- [[Agent-Security-and-Optimization|Agentic Security และ Prompt Optimization (Groups 13–14)]]
