---
title: "Multi-Agent Modes: เลือกโหมดให้ถูกงาน (Sub-agents / Orchestrator / Swarm / Teamwork / Boost)"
topic: multi-agent-modes
type: how-to
status: published
updated: 2026-12-18
aliases:
  - เลือก multi-agent mode
  - swarm vs teamwork
  - sub-agents vs orchestrator
  - เมื่อไรใช้ /swarm
  - เมื่อไรใช้ /teamwork
  - เมื่อไรใช้ /boost
tags: [multi-agent-modes, how-to, swarm, teamwork, sub-agents, orchestrator, boost]
---

# เลือก Multi-Agent Mode ให้ถูกกับงาน

> [!summary] ใช้เมื่อไร / คืออะไร
> ใช้ก่อนเริ่มงานใหญ่ที่มีหลายส่วนหรือซับซ้อน เพื่อเลือกโหมดการทำงานของ AI Agent ให้คุ้มค่า Token และได้ผลลัพธ์แม่นที่สุด ไม่เสียเวลาใช้โหมดใหญ่เกินจำเป็น

---

## วิธีเลือกแบบเร็ว (Decision Table)

| ลักษณะงาน | โหมดที่ควรใช้ | ตัวอย่างงานจริง |
|---|---|---|
| งานย่อย 1–2 ชิ้นที่อยาก **แยก Context** ไม่ให้ห้องหลักรก | **[[Sub-agents]]** | ส่ง `research` ไปสำรวจ codebase, ส่ง `browser` ไปเช็กหน้าเว็บ, ส่ง `code-review` ตรวจ diff |
| งานแตกหลายชิ้นแบบมีสูตรตายตัว (**Fan-out / Pipeline**) | **[[Orchestrator]]** | รีวิว 20 ไฟล์พร้อมกันด้วยสคริปต์ Python (`run_workflow`), แปลงข้อมูลหลายขั้น |
| งานขนานหลายบทบาทที่ต้อง **คุยประสานกันเอง** บนกระดานกลาง | **[[Swarm]]** (`/swarm`) | ทำ Frontend + Backend + Test พร้อมกันแล้วให้ worker คุยแก้ API contract กันเอง |
| โปรเจกต์ End-to-End ที่อยากได้ **สัมภาษณ์สเปก + วางแผน + Gate ตรวจคุณภาพ** | **[[Teamwork]]** (`/teamwork`) | สร้างระบบใหม่ตั้งแต่ศูนย์ เช่น URL Shortener พร้อม Review/QA Gate |
| งานจุดเดียวที่ **ยาก/ลึก/บั๊กซับซ้อน** ต้องคิดหลายมุมและตรวจเข้ม | **[[Boost]]** (`/boost`) | ไล่ root-cause บั๊กยาก, ออกแบบสถาปัตยกรรมสำคัญ |

---

## ตัวอย่างการสั่งใช้งานจริง

```text
# 1. งานวิจัยหรือรีวิวแบบแยก context (ไม่ต้องใช้ slash command)
ช่วยส่ง subagent ไปเช็กไฟล์ทั้งหมดในโมดูล auth แล้วสรุปช่องโหว่กลับมา

# 2. งานขนานหลายสายที่ต้องคุยกัน
/swarm สร้างระบบ URL Shortener โดยแบ่ง worker ฝั่ง API, Frontend และ Test

# 3. งาน End-to-End ที่มี Interview + Gate
/teamwork ออกแบบและสร้างระบบแจ้งเตือนผ่าน Webhook พร้อม test ครบ

# 4. งานยากจุดเดียว
/boost หา root cause ที่ memory leak ใน worker pool แล้วเสนอทางแก้
```

---

## ตรวจว่าเลือกโหมดถูกหรือไม่

- **ไม่เกินตัว:** งานไฟล์เดียว/แก้บั๊กเล็ก ไม่ควรเปิด `/swarm` หรือ `/teamwork` (เปลือง token และ overhead การประสานงาน)
- **ไม่ขาดพลัง:** ถ้ารอบเดียว context เริ่มแน่นหรือต้องทำหลายโมดูลพร้อมกัน ให้ขยับจาก single agent → `Sub-agents` → `/swarm` หรือ `/teamwork`

---

## ลึกกว่านี้

[[Multi-Agent-Modes-Home|Multi-Agent Modes]] · [[Orchestrator]] · [[Sub-agents]] · [[Swarm]] · [[Teamwork]] · [[Boost]] · [[Swarm-URL-Shortener]] · [[Teamwork-URL-Shortener]]
