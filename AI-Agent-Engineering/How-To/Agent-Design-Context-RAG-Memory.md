---
title: "How-To: จัด Context Window, ตั้งค่า Agentic RAG และออกแบบ Memory"
topic: ai-agent-engineering
type: how-to
status: published
updated: 2026-12-18
aliases:
  - Lost in the Middle แก้ยังไง
  - Context Pollution
  - Agentic RAG vs Traditional RAG
  - Memory Page In Page Out
tags: [ai-agent-engineering, ai, agent-engineering, context, rag, memory, how-to]
---

# จัด Context Window, ตั้งค่า Agentic RAG และออกแบบ Memory

**ใช้เมื่อ:** Agent ตอบเพี้ยนเพราะบริบทยาวเกินไป ลืมข้อมูลกลาง Prompt หรือค้นเอกสารซ้ำไม่หยุด

## ขั้นตอน (ออกแบบสถาปัตยกรรม Context & Retrieval)

### 1. แยกหน้าที่ของข้อมูลก่อนยัดเข้า Prompt

- **RAG** ใช้ดึงข้อเท็จจริงเฉพาะกิจจากฐานความรู้ภายนอก (เช่น คู่มือบริษัท นโยบายล่าสุด)
- **Memory** ใช้เก็บสถานะงานและประวัติอดีตของ User หรือ Session ไม่เอาความรู้ทั่วไปมาปนกับ Memory

### 2. จัดเรียง Context Window เพื่อลด Lost in the Middle

เรียงลำดับ Prompt จากบนลงล่างตามความสำคัญ:
```text
1. System Instruction & Active Skill (บนสุด — คุมพฤติกรรม)
2. Retrieved Knowledge ที่ Rerank แล้ว + Working Memory (วางช่วงต้นและท้าย)
3. Conversation History เก่า (สรุปให้สั้นหรือ Page Out ออกไปก่อน)
```

### 3. ตั้งเงื่อนไขให้ Agentic RAG หยุดค้นหาเมื่อเจอทางตัน

กำหนดเพดานการ Re-retrieve สูงสุด เช่น `maxRetrievals: 3` และสั่งให้ Agent แจ้งว่าไม่พบข้อมูลเมื่อครบเพดาน แทนการวนค้นหาซ้ำไม่รู้จบ

### 4. แยก Memory ตามอายุการใช้งาน

- เก็บเฉพาะเป้าหมายปัจจุบันและผล Tool ล่าสุดไว้ใน **Working Memory**
- ย้ายประวัติเก่าไปเก็บเป็น **Episodic / Semantic Memory** นอก Prompt แล้วค่อย Page In กลับมาเฉพาะส่วนที่เกี่ยวกับโจทย์รอบนั้น

## ตรวจว่าสำเร็จ

- ขนาด Prompt ไม่บวมขึ้นเรื่อย ๆ ตามความยาวบทสนทนา (ไม่เกิด Context Snowballing)
- เอกสารที่ดึงมาจาก RAG ตรงประเด็นและโมเดลอ้างอิงข้อมูลได้ถูกโดยไม่หลุดไปตอบจากความจำเดิม
- เมื่อฐานข้อมูลไม่มีคำตอบ Agent หยุดค้นหาภายในจำนวนรอบที่กำหนด (ไม่เกิด Retrieval Thrash)

## ถ้าไม่ได้

- **ยังตอบไม่ตรงเอกสารทั้งที่ดึงถูกแล้ว** → ตรวจตำแหน่งวางเอกสารใน Context ว่าตกไปอยู่ตรงกลางของข้อความยาว ๆ หรือไม่ และเพิ่มขั้นตอน Verify Groundedness
- **Memory เก่าตีกับงานใหม่** → ลดความถี่การ Page In และแยก Scope ของ Memory ตาม Project หรือ User ให้ชัด

## ลึกกว่านี้

- [[Agent-Foundation-Context-RAG-Memory|Model, Context, RAG และ Memory (Groups 1–4)]]
- [[AI-Agent-Engineering-Home|AI Agent Engineering Overview]]
