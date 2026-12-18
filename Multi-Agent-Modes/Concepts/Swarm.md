---
title: Swarm
topic: multi-agent-modes
type: concept
status: published
updated: 2026-12-18
aliases:
  - swarm
tags: [multi-agent-modes, ai, multi-agent, swarm, message-board]
---

# Swarm (`/swarm`)

> กลับไปหน้าหลัก: [[Multi-Agent-Modes-Home|Multi-Agent Modes]] · ดูตัวอย่างจริง: [[Swarm-URL-Shortener]]

**Swarm** คือทีม Agent ที่ทำงานขนานกันโดยสื่อสารผ่าน **กระดานข้อความกลาง (Shared Message Board)** มี **Coordinator** ดูแลภาพรวม ส่วน **Workers** สามารถคุยข้ามกันเพื่อตกลง interface หรือส่งต่องานได้โดยตรง

---

## องค์ประกอบหลัก

1. **Coordinator**: ตัวกลางที่คุยกับ User และดูแล Swarm (ไม่ลงมือเขียนโค้ดเอง แต่แบ่งงาน, แจก brief, รอรับรายงาน และตัดสินใจขั้นถัดไป)
2. **Workers**: Agent ที่รับผิดชอบงานเฉพาะส่วน ตั้งชื่อตามหน้าที่ เช่น `backend`, `frontend`, `tester`, `verifier`
3. **Monitor**: Agent พิเศษที่ตั้ง timer เฝ้าดูเงียบๆ จะโพสต์ `@coordinator [stall]` เฉพาะเมื่อทั้งทีมหยุดนิ่งผิดปกติ (พอ Coordinator โพสต์ `[done]` แบบไม่มี `@` เพื่อปิดงาน `monitor` ก็จะเงียบไปเอง)
4. **Shared Message Board**: กระดานกลางที่ทุกคนอ่านเห็นร่วมกัน ใช้ `@ชื่อ` เป็นเหมือนกริ่งปลุกเพื่อนร่วมทีม (หรือ `@all` เมื่อประกาศให้ทุกคนรู้)

---

## Lifecycle และสถานะของ Worker

| สถานะ | ความหมาย | การทำงาน |
| :--- | :--- | :--- |
| **`working`** | กำลังทำงาน | กำลังคิด รันคำสั่ง หรือเขียนโค้ดอยู่ |
| **`waiting`** | หลับรออยู่บน board | **ไม่เสีย token** จะตื่นทันทีเมื่อมีคน `@ชื่อ` เรียก |
| **`stopped`** | ไม่ได้โหลดอยู่ (เช่น หลัง restart) | โพสต์ `@ชื่อ` เพื่อปลุกกลับมาทำงานต่อได้ |
| **`killed`** | ปิดถาวร (ลบ workspace ที่แยกไว้) | กู้คืนไม่ได้ ใช้เมื่อจบงานถาวรหรือเปลี่ยนตัวใหม่ |

---

## หลักการใช้งานที่สำคัญ

> [!important] Brief คือทุกอย่างที่ Worker รู้
> Worker ใหม่เริ่มจากศูนย์ ไม่เห็นประวัติแชทของ User ดังนั้น Brief ใน `swarm add` ต้องระบุชัดว่า **รับผิดชอบไฟล์ไหน, ห้ามแตะไฟล์ไหน, และ "เสร็จ" หน้าตาเป็นยังไง**

- **Workspace Isolation**:
  - `inherit`: ใช้ workspace เดียวกับ Coordinator (เหมาะกับงานที่แบ่งไฟล์กันชัดเจน ไม่ทับกัน หรือ read-only/verifier)
  - `share` / `branch`: แยก working copy / clone ของ Git ให้แต่ละคน เพื่อกันไฟล์ชนกันเวลาแก้พร้อมกัน (ต้องเป็น repo ที่มี Git และต้อง merge กลับก่อนสั่ง `kill`)
- **สัญญาณบน Board**:
  - `@coordinator [done] <summary>`: Worker ใช้แจ้งว่างานของตัวเองเสร็จแล้ว
  - `[done] <summary>` (ไม่มี `@`): Coordinator ใช้ปิดโปรเจกต์เพื่อให้ `monitor` หยุดเฝ้า
  - `@coordinator [stall]`: `monitor` ใช้เตือนเมื่อทั้งทีมค้างนิ่ง
