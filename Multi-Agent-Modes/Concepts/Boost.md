---
title: Boost
topic: multi-agent-modes
type: concept
status: published
updated: 2026-12-18
aliases:
  - boost
tags: [multi-agent-modes, ai, multi-agent, boost, coder, investigator, verification]
---

# Boost (`/boost`)

> กลับไปหน้าหลัก: [[Multi-Agent-Modes-Home|Multi-Agent Modes]]

**Boost** (`/boost`) คือโหมดการทำงานสำหรับ **โปรเจกต์เขียนโค้ดหรือวิจัยที่ซับซ้อน** ซึ่งต้องการ **การคิดเชิงลึก (Deep Thinking), การวางแผนเชิงกลยุทธ์ (Strategic Planning), มุมมองที่หลากหลาย (Multiple Perspectives), และการตรวจสอบอย่างเข้มงวด (Rigorous Verification)**

---

## ภาพรวมการทำงาน

```mermaid
flowchart LR
    Q["Complex Problem"] --> Plan["Strategic Planning<br/>(Deep Thinking)"]
    Plan --> Multi["Multiple Perspectives<br/>(Architecture / Edge Cases)"]
    Multi --> Exec["Execution<br/>(Coder / Investigator)"]
    Exec --> Verify["Rigorous Verification<br/>(Tests / Security / Repro)"]
```

---

## Use Cases หลัก

### 1. Coder (งานพัฒนา/Refactor ที่ซับซ้อน)
ใช้เมื่อต้องสร้างฟีเจอร์ใหญ่หรือแก้สถาปัตยกรรมที่มีผลกระทบหลายส่วน:
- **Strategic Planning**: วิเคราะห์ผลกระทบข้ามโมดูล, เลือก pattern ที่เหมาะกับขนาดงาน, และวางลำดับขั้นที่ย้อนกลับได้ (reversible)
- **Multiple Perspectives**: พิจารณาทั้งด้าน Performance, Security, Maintainability และ Edge cases ก่อนลงมือแก้
- **Rigorous Verification**: เขียนและรัน unit/integration tests ครอบคลุม logic หลัก พร้อมตรวจซ้ำหลังแก้จนมั่นใจว่าไม่ทำส่วนอื่นพัง

### 2. Investigator (งานสืบหาต้นตอของบั๊กที่แก้ยาก)
ใช้เมื่อเจอบั๊กที่เกิดเป็นช่วงๆ (intermittent), ปัญหา performance regression, หรือบั๊กที่ยังหาสาเหตุไม่เจอ:
- **Hypothesis-Driven Repro Loop**: ตั้งสมมติฐาน -> สร้างชุดทดสอบหรือ log เพื่อทำซ้ำ (reproduce) -> ตัดตัวแปรทีละชั้น
- **Multiple Perspectives**: ไล่เช็กทั้งฝั่ง Frontend (network/DOM/state), Backend (race condition/memory/queries), และ Config/Environment
- **Verified Root-Cause Report**: ไม่เดาและไม่แก้แบบสุ่ม แต่ยืนยันต้นตอด้วยหลักฐานจริง พร้อมเสนอทางเลือกการแก้ไขและข้อดี-ข้อเสียก่อนลงมือแก้โค้ดจริง

---

## เกณฑ์การเลือกใช้ `/boost`

> [!tip] เมื่อไหร่ควรใช้ `/boost`
> - ใช้เมื่อ **ความถูกต้องและคุณภาพสำคัญกว่าความเร็ว** เช่น บั๊กเรื้อรังที่แก้มาหลายรอบแล้วยังไม่หาย, การออกแบบระบบสำคัญ, หรือการ refactor โค้ดที่มีความเสี่ยงสูง
> - ถ้าเป็นงานขนาดใหญ่ที่ต้องแตกทีมหลายบทบาททำขนานกัน ให้พิจารณา [[Teamwork]] หรือ [[Swarm]] ร่วมด้วย
