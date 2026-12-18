---
title: "JEV (System One Model): Home"
topic: jev
type: hub
status: published
updated: 2026-12-18
aliases:
  - jev home
  - jev system one
  - typesafe ai home
tags: [jev, typesafe-ai, knowledge-base, index]
---

# JEV (System One Model)

ศูนย์รวมความรู้และการใช้งานจริงของ **Jev** (System One Model จาก TypeSafe AI) ด้วย TypeScript และ `@typesafe-ai/sdk`

## เลือกตามงาน (How-To)

- ตั้งค่าโปรเจกต์, API Key และรันครั้งแรก → [[JEV-Setup-Project-and-Key]]
- คัดแยกข้อมูลและส่งต่อตาม `confidence` → [[JEV-Classify-and-Route-with-Confidence]]
- สร้างด่านตรวจคำสั่ง AI Agent (`Allow / Confirm / Block`) → [[JEV-Build-Agent-Guardrail]]
- ทำ Browser Automation + หยุดรอคน → [[JEV-Browser-Pilot-with-Playwright]]
- สร้าง Pipeline คัดกรองและถ่วงน้ำหนักหลายมิติ → [[JEV-Composite-Scoring-Pipeline]]
- หาพิกัดวัตถุในรูปภาพ (`image` + `box`) → [[JEV-Locate-Objects-with-Box]]
- รวมคำสั่งและ Syntax `@typesafe-ai/sdk` → [[JEV-SDK-Cheatsheet]]

## ลึกกว่านี้ (Concepts)

1. [[00 - JEV System One Overview]]: ทำไม LLM ทั่วไปถึงฝืด, System 1 vs System 2, RLCD, Jevons Paradox และราคา
2. [[01 - Four Primitives]]: เจาะลึก `choice`, `score` (0-indexed), `noul`, `box` และ Parallel Evaluation
3. [[02 - Confidence and Policy Gates]]: `confidence` vs `probabilities[option]`, Thresholds และ Safety Waterfall
4. [[03 - Production Patterns]]: Speculative Fan-out, Screen with Noul, Companion Noul และ Composite Scoring

กลับไป [[START-HERE]] สำหรับแผนที่รวม Vault
