---
title: 02 - Confidence and Policy Gates
topic: jev
type: concept
status: published
updated: 2026-12-18
aliases:
  - confidence vs probabilities
  - policy waterfall
  - threshold routing
tags: [jev, concept, confidence, security]
---

# 02 - Confidence vs Probabilities และ Policy Gates

หัวใจของการนำ Jev ไปใช้ในระบบจริงคือการไม่เชื่อคำตอบแบบ 100% ตลอดเวลา แต่ใช้ตัวเลขความน่าจะเป็นมาเขียน **Deterministic Policy Gate** ในโค้ด

## 1. `confidence` ต่างจาก `probabilities[option]` อย่างไร?

| ค่า | ความหมาย | เหมาะใช้ทำอะไร |
|---|---|---|
| `confidence` (`0..1`) | **ความกระจุกตัว**ของ probability ทั้งหมด (เทไปทางเดียว = 1.0, กระจายเท่ากัน = ต่ำ) | ดักเคสที่โมเดลลังเลเพื่อส่งต่อให้คนตรวจ (Human Review) |
| `probabilities[option]` | **โอกาสตรง ๆ** ที่ตัวเลือกนั้นถูกต้อง (เช่น `block: 0.92`) | ตั้ง Threshold ตามความเสี่ยงของแต่ละ Action |

### ตัวอย่างการตั้ง Threshold ตามความเสี่ยง
- **อ่านข้อมูล / ดูยอดเงิน:** `probabilities.read >= 0.70`
- **โอนเงิน / ลบข้อมูล / บล็อกอัตโนมัติ:** `probabilities.approve >= 0.90`
- **Noul:** `>= 0.70` = Yes, `<= 0.30` = No, ระหว่าง `0.30–0.70` = Borderline (ส่งคนตรวจ)

## 2. ลำดับ Safety Waterfall (ตรวจจากเสี่ยงสุดไปปลอดภัยสุด)

1. `confidence < 0.35` → `ask_human` (โมเดลลังเล ห้ามเดาเอง)
2. `probabilities.block >= 0.90` → `auto_block` (อันตรายชัดเจน)
3. `is_irreversible.noul >= 0.75` (บน Production) → `ask_human` (ย้อนกลับไม่ได้)
4. `blast_radius.score >= 3` → `ask_human` (ผลกระทบกว้าง)
5. `probabilities.allow >= 0.90` → `auto_allow` (ปลอดภัยชัวร์)

## ใช้งานจริง

- สร้าง Agent Guardrail → [[JEV-Build-Agent-Guardrail]]
- Browser Pilot + Human Handoff → [[JEV-Browser-Pilot-with-Playwright]]
- บทถัดไป → [[03 - Production Patterns]]
