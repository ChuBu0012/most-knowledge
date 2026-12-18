---
title: Model, Context, RAG และ Memory (Groups 1–4)
topic: ai-agent-engineering
type: concept
status: published
updated: 2026-12-18
aliases:
  - Inference-Time Compute
  - Lost in the Middle
  - Agentic RAG
  - Memory Paging
tags: [ai-agent-engineering, ai, agent-engineering, concept, context, rag, memory]
---

# Model, Context, RAG และ Memory (Groups 1–4)

ภาพรวมของชั้นฐานรากที่กำหนดว่าโมเดลจะใช้ความสามารถคิดมากแค่ไหน และจะเห็นข้อมูลอะไรในแต่ละรอบการทำงาน → กลับไปที่ [[AI-Agent-Engineering-Home|AI Agent Engineering Overview]]

---

## Group 1 · Model Intelligence & Inference-Time Compute

ความเก่งของ Agent ไม่ได้มาจากการขยายขนาด Model ตอนเทรนเพียงอย่างเดียว แต่เพิ่มได้ตอนรันจริงผ่าน **Inference-Time Compute** หรือ Test-Time Scaling

- **กลไกหลัก** แทนที่จะสุ่มคำตอบครั้งเดียวแล้วจบ ระบบสามารถสร้างหลายทางเลือกอย่าง Multiple Trajectories ทำ Search และใช้ **Verifier** คัดเลือกเส้นทางที่ดีที่สุด โดยแลกกับ Latency และค่าใช้จ่ายที่สูงขึ้น
- **Model Routing** งานง่ายที่คำตอบตรงไปตรงมาควรส่งให้โมเดลเล็กที่เร็วและถูก แล้วสงวนโมเดลใหญ่หรือ Compute สูงไว้เฉพาะงานที่ต้องให้เหตุผลซับซ้อน
- **ข้อจำกัด** การเพิ่ม Compute ช่วยเรื่องการให้เหตุผล แต่ไม่ได้ช่วยแก้ปัญหาเมื่อระบบขาดข้อเท็จจริงจากภายนอก

---

## Group 2 · Context Engineering

**Context Engineering** คือการคัดเลือก บีบอัด และเรียงลำดับข้อมูลทั้งหมดที่จะใส่ลงใน **Context Window** เพื่อให้โมเดลให้ความสนใจกับจุดที่สำคัญที่สุด

- **Lost in the Middle** ในบริบทยาว ๆ โมเดลมักเก็บข้อมูลที่อยู่ช่วงต้นหรือช่วงท้ายของ Context ได้ดีกว่าข้อมูลที่วางอยู่ตรงกลาง
- **Context Distraction** การยัดข้อมูลที่ไม่เกี่ยวข้องหรือ Log เก่า ๆ เข้าไปมากเกินไปจะรบกวน Attention และทำให้คำตอบเพี้ยน
- **เครื่องมือจัดการ**
  - **Construction & Compression** คัดเฉพาะส่วนที่จำเป็นและสรุปบริบทเก่าก่อนส่งเข้า Prompt
  - **Reranking vs Context Ordering** การ Rerank ช่วยเรียงลำดับชิ้นข้อมูลตามความเกี่ยวข้อง แต่ต้องวางตำแหน่งใน Prompt ให้เหมาะด้วย Reranking อย่างเดียวไม่ได้แก้ปัญหา Lost in the Middle โดยอัตโนมัติ

---

## Group 3 · Knowledge & RAG

**RAG** หรือ Retrieval-Augmented Generation ทำหน้าที่ดึงข้อเท็จจริงเฉพาะกิจจากภายนอกเข้ามาเสริมใน Context Window เพื่อให้คำตอบยึดโยงกับหลักฐานจริงที่เรียกว่า **Groundedness**

- **Traditional RAG vs Agentic RAG**
  - Traditional RAG ค้นหาแบบตายตัวครั้งเดียวตาม Query แล้วส่งเข้าโมเดลทันที
  - Agentic RAG ให้ Agent ตัดสินใจเองว่างานนี้ต้องค้นหาหรือไม่ ข้อมูลที่ได้มาเพียงพอหรือยัง และควรปรับคำค้นเพื่อค้นหาใหม่หรือไม่
- **Failure Modes ที่พบบ่อย**
  - **Retrieval Failure** ดึงเอกสารไม่เจอหรือได้ข้อมูลไม่ตรงคำถาม
  - **Model Ignores Context** ดึงเอกสารมาถูกแล้ว แต่โมเดลไม่อ่านหรือเผลอตอบจากความจำเดิมแทน
  - **Retrieval Thrash** Agent วนค้นหาซ้ำไม่หยุดเมื่อเอกสารต้นทางไม่มีคำตอบอยู่จริง

---

## Group 4 · Memory Architecture

Memory แยกออกเป็นคนละหน้าที่กับ RAG โดยโฟกัสที่ข้อมูลจากอดีตและสถานะต่อเนื่องของงาน ไม่ใช่ฐานความรู้ทั่วไป

| ประเภท Memory | เก็บอะไร | ตัวอย่างการใช้งาน |
|---|---|---|
| **Short-term / Conversation** | บทสนทนาล่าสุดใน Session ปัจจุบัน | รู้บริบทที่ผู้ใช้เพิ่งถามก่อนหน้า |
| **Working Memory** | สถานะงานเฉพาะหน้าที่กำลังทำอยู่ | เป้าหมายปัจจุบัน ผล Tool ล่าสุด และรายการงานที่เหลือ |
| **Episodic Memory** | ประสบการณ์และ Trajectory ในอดีต | จำได้ว่าเคยแก้ Error แบบนี้ด้วยวิธีไหนแล้วผ่าน |
| **Semantic Memory** | ข้อเท็จจริงหรือความชอบที่สกัดมาใช้ซ้ำได้ | รู้ว่าทีมนี้ใช้ภาษา Python และ Deploy ผ่าน Vercel |

- **OS-Inspired Memory (Page In / Page Out)** เนื่องจาก Context Window มีจำกัด ระบบจึงต้องดึงเฉพาะ Memory ที่เกี่ยวกับงานปัจจุบันเข้ามา (Page In) และย้ายข้อมูลที่ยังไม่ต้องใช้ออกไปเก็บข้างนอก (Page Out) เพื่อกัน **Context Pollution**
- **Memory Consolidation** แนวคิดรุ่นใหม่ยังใช้ช่วงเวลาว่างทบทวน Log เก่าเพื่อสกัดบทเรียนและแก้ข้อมูลผิดพลาดให้พร้อมสำหรับ Session ถัดไป

---

## นำไปใช้งานจริง

- [[Agent-Design-Context-RAG-Memory|How-To: จัด Context Window, ตั้งค่า Agentic RAG และออกแบบ Memory]]
