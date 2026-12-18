---
title: Multi-Agent Modes
topic: multi-agent-modes
type: hub
status: published
updated: 2026-12-18
aliases:
  - multi-agent modes
  - multi-agent home
  - swarm vs teamwork vs sub-agents
tags: [multi-agent-modes, ai, multi-agent, hub, moc]
---

# Multi-Agent Modes

> [!tip] อยากตัดสินใจเลือกโหมดทันที
> เปิดตารางเทียบเกณฑ์การเลือกใช้ → [[Multi-Agent-Choose-Right-Mode]] · กลับหน้าหลักคลัง → [[START-HERE]]

แผนที่ความรู้ (MOC) สำหรับรูปแบบการทำงานของ AI หลายตัวร่วมกัน โดยแบ่งออกเป็น 3 โหมดหลักตามลักษณะการควบคุมและการสื่อสาร:

- [[Orchestrator]]: ควบคุมลำดับงานด้วยโค้ด/สคริปต์ (Fan-out & Pipeline)
- [[Sub-agents]]: แตกงานย่อยแบบ Parent/Child เพื่อแยก Context
- [[Swarm]]: ทีม Agent ทำงานขนานกันผ่าน Shared Message Board
- [[Teamwork]]: ทีม Autonomous End-to-End พร้อม Interview, Spec และ Gate Verification
- [[Boost]]: โหมดคิดเชิงลึก, วางแผนกลยุทธ์ และตรวจสอบเข้มงวดสำหรับ Coder / Investigator

---

## ตารางเปรียบเทียบทั้ง 3 โหมด

| หัวข้อ | [[Orchestrator]] | [[Sub-agents]] | [[Swarm]] | [[Teamwork]] | [[Boost]] |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **การควบคุม** | โค้ด/สคริปต์ | Parent สั่ง Child | Coordinator + Board | ระบบจัดทีมครบวงจร | วิเคราะห์ลึก + ตรวจเข้ม |
| **การสื่อสาร** | Pipeline / Return | Parent <-> Child | Shared Board (`@name`) | Spec + Cron + Gates | Multi-perspective |
| **จุดเด่น** | Scale งานซ้ำได้สูง | แยก Context สะอาด | คุยตกลงข้ามสายงาน | ครบตั้งแต่ Interview ถึง Gate 2 | แม่นยำสำหรับงานยาก |
| **เหมาะกับงาน** | Fan-out หลายสิบไฟล์ | งานเฉพาะทาง 1 ถึง 2 ชิ้น | แบ่งส่วนทำขนาน | โปรเจกต์ใหญ่ครบวงจร | Coder / Investigator ซับซ้อน |

---

## เกณฑ์การเลือกใช้

> [!tip] เลือกโหมดให้ตรงกับธรรมชาติของงาน
> - เลือก **[[Orchestrator]]** เมื่อมีงานรูปแบบเดิมซ้ำๆ จำนวนมาก (เช่น ตรวจ 30 ไฟล์, รัน pipeline หลายขั้น) ที่อยากคุม flow ด้วยโค้ด
> - เลือก **[[Sub-agents]]** เมื่อต้องการแยกงานเฉพาะทาง 1 ถึง 2 ชิ้นไปทำเงียบๆ ใน context แยก แล้วนำผลกลับมาสรุปในแชทหลัก
> - เลือก **[[Swarm]]** เมื่อแบ่งงานเป็นหลายส่วนที่ทำขนานกันได้ **และ** แต่ละส่วนต้องคุยประสานกันเอง (เช่น ตกลง API contract, แก้บั๊กข้ามทีม)

---

## Case Study จากโปรเจกต์จริง

- **[[Orchestrator-Use-Cases]]**: ตัวอย่างการใช้ **Orchestrator** (Fan-out 50 ไฟล์ & Staged PR Pipeline)
- **[[Sub-agents-Use-Cases]]**: ตัวอย่างการใช้ **Sub-agents** (Research + Security Review + Browser Verification)
- **[[Swarm-URL-Shortener]]**: ตัวอย่างการใช้ **Swarm** (`/swarm`) สร้าง URL Shortener + Click Analytics
- **[[Teamwork-URL-Shortener]]**: ตัวอย่างการใช้ **Teamwork** (`/teamwork`) สร้าง URL Shortener พร้อม Interview, Spec, และ Gate 2 (`challenger`)
