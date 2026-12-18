---
title: Teamwork
topic: multi-agent-modes
type: concept
status: published
updated: 2026-12-18
aliases:
  - teamwork
tags: [multi-agent-modes, ai, multi-agent, teamwork, orchestrator, gate-verification]
---

# Teamwork (`/teamwork`)

> กลับไปหน้าหลัก: [[Multi-Agent-Modes-Home|Multi-Agent Modes]] · ดูตัวอย่างจริง: [[Teamwork-URL-Shortener]]

**Teamwork** (`/teamwork`) คือโหมด Multi-Agent แบบ **Autonomous End-to-End Team** ที่ระบบจัดทีมงานให้ครบวงจรตั้งแต่การสัมภาษณ์เก็บความต้องการ, ร่างสเปก, แยกทีมพัฒนา/เขียนเทสต์, ไปจนถึงด่านตรวจสอบคุณภาพและความปลอดภัยอัตโนมัติ (Gate 1 & Gate 2)

---

## ขั้นตอนการทำงาน (Lifecycle)

1. **Interview & Approval (`teamwork_interviewer`)**:
   - ถามคำถามสำคัญ (วัตถุประสงค์, directory เป้าหมาย, storage, ข้อจำกัด/integrity mode, test suite)
   - สร้าง **Draft Task Prompt** ให้ User ตรวจสอบและอนุมัติก่อนลงมือทำ *(หากต้องการข้ามขั้นตอนนี้ ให้พิมพ์ `/teamwork [skip-interview] ...`)*
2. **Spec Phase (`spec_miner` → `spec_reviewer`)**:
   - วิเคราะห์ความต้องการและเขียน `SPEC.md` กำหนดโครงสร้างไฟล์และ contract
   - ส่งให้ `spec_reviewer` ตรวจทานแบบ read-only ก่อนเริ่มเขียนโค้ด
3. **Implementation & Testing (`orchestrator`)**:
   - กระจายงานให้ทีมพัฒนา (Backend / Frontend) และ `test_writer` ทำงานขนานกันตาม `SPEC.md`
   - รายงานความคืบหน้าเป็นระยะผ่าน Cron หรือเมื่อ User สอบถาม
4. **Gate 1 & Gate 2 Verification**:
   - **Gate 1**: ตรวจ syntax (`node --check`) และรันชุดทดสอบ (`node --test`)
   - **Gate 2**: ตรวจโดยผู้ตรวจอิสระ (`teamwork_reviewer` + `teamwork_challenger`) เพื่อหาบั๊ก, edge cases, และช่องโหว่ความปลอดภัย หาก `challenger` เจอปัญหาจะตีกลับให้ทีมแก้และเพิ่ม regression test แล้วรัน Gate 1 & 2 ซ้ำจนผ่าน

---

## เทียบกับ `/swarm`

| ประเด็น | [[Swarm]] (`/swarm`) | [[Teamwork]] (`/teamwork`) |
| :--- | :--- | :--- |
| **การตั้งทีม** | User/Coordinator กำหนดชื่อ worker และบรีฟเอง | ระบบจัดบทบาทให้ครบ (`interviewer`, `spec`, `dev`, `test`, `reviewer`, `challenger`) |
| **การเก็บ requirement** | เริ่มทำจาก prompt ทันที | มี Interview + Draft Prompt Approval (หรือใส่ `[skip-interview]`) |
| **การตรวจสอบท้ายงาน** | Coordinator สั่งรันเทสต์หรือเพิ่ม `verifier` เอง | มี **Gate 1 & Gate 2** (รวม `reviewer` + `challenger`) เป็นมาตรฐาน |
| **เหมาะกับ** | งานที่อยากคุม worker และคุยบน board เองละเอียดๆ | โปรเจกต์ขนาดใหญ่/ครบวงจรที่อยากให้ทีมรันเองตั้งแต่ต้นจนจบ |
