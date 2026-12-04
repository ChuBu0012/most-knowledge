---
title: Multi-Agent Modes
tags: [ai, multi-agent, hub, moc]
type: hub
status: published
---

# Multi-Agent Modes

แผนที่ความรู้ (MOC) สำหรับรูปแบบการทำงานของ AI หลายตัวร่วมกัน โดยแบ่งออกเป็น 3 โหมดหลักตามลักษณะการควบคุมและการสื่อสาร:

- [[Orchestrator]] — ควบคุมลำดับงานด้วยโค้ด/สคริปต์ (Fan-out & Pipeline)
- [[Sub-agents]] — แตกงานย่อยแบบ Parent–Child เพื่อแยก Context
- [[Swarm]] — ทีม Agent ทำงานขนานกันผ่าน Shared Message Board

---

## ตารางเปรียบเทียบทั้ง 3 โหมด

| หัวข้อ | [[Orchestrator]] | [[Sub-agents]] | [[Swarm]] |
| :--- | :--- | :--- | :--- |
| **การควบคุม** | ควบคุมด้วยโค้ด/สคริปต์ | Parent สั่ง Child เป็นงานๆ | Coordinator คุมทิศทาง + Workers คุยกันเองได้ |
| **การสื่อสาร** | Return value / Pipeline | Parent <-> Child เท่านั้น | **Shared Message Board** (`@mention` หากันได้) |
| **ความยืดหยุ่น** | ตายตัว (Deterministic) | ปานกลาง จบในงานย่อย | สูง ปรับแผนและตกลง contract ข้ามสายงานได้ |
| **การรอ & ต้นทุน** | รันตามขั้นตอนจนจบสคริปต์ | รอผลลัพธ์กลับ Parent | `waiting` ไม่เสีย token จนกว่าจะถูก `@` เรียก |
| **เหมาะกับงาน** | งานปริมาณมากที่รูปแบบซ้ำๆ | งานเฉพาะทาง 1–2 ชิ้น | งานหลายส่วนที่ทำพร้อมกันและต้องประสานงานกัน |

---

## เกณฑ์การเลือกใช้

> [!tip] เลือกโหมดให้ตรงกับธรรมชาติของงาน
> - เลือก **[[Orchestrator]]** เมื่อมีงานรูปแบบเดิมซ้ำๆ จำนวนมาก (เช่น ตรวจ 30 ไฟล์, รัน pipeline หลายขั้น) ที่อยากคุม flow ด้วยโค้ด
> - เลือก **[[Sub-agents]]** เมื่อต้องการแยกงานเฉพาะทาง 1–2 ชิ้นไปทำเงียบๆ ใน context แยก แล้วนำผลกลับมาสรุปในแชทหลัก
> - เลือก **[[Swarm]]** เมื่อแบ่งงานเป็นหลายส่วนที่ทำขนานกันได้ **และ** แต่ละส่วนต้องคุยประสานกันเอง (เช่น ตกลง API contract, แก้บั๊กข้ามทีม)

---

## Case Study จากโปรเจกต์จริง

- [[Orchestrator-Use-Cases]] — ตัวอย่างการใช้ **Orchestrator** (Fan-out 50 ไฟล์ & Staged PR Pipeline)
- [[Sub-agents-Use-Cases]] — ตัวอย่างการใช้ **Sub-agents** (Research + Security Review + Browser Verification)
- [[Swarm-URL-Shortener]] — ตัวอย่างการใช้ **Swarm** (`/swarm`) สร้างโปรเจกต์ URL Shortener + Click Analytics (`swarm-test`) พร้อม Sequence Diagram
