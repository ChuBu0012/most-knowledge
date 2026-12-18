---
title: AI Agent Engineering Overview
topic: ai-agent-engineering
type: hub
status: published
updated: 2026-12-18
aliases:
  - AI Agent Architecture
  - Agent Engineering Roadmap
  - General Cognitive Architecture
  - ai agent engineering home
  - agent engineering overview
tags: [ai-agent-engineering, ai, agent-engineering, concept, hub]
---

# AI Agent Engineering

คลังความรู้นี้สรุปหลักการออกแบบ **AI Agent** จากระดับโมเดลไปจนถึงระบบ Production โดยแยกความรับผิดชอบของแต่ละองค์ประกอบออกจากกันอย่างชัดเจน เพื่อไม่ให้สับสนระหว่างความสามารถของ LLM กับความสามารถของระบบรอบตัว

---

## แยกหน้าที่ของแต่ละองค์ประกอบ (Separation of Concerns)

ระบบ AI Agent ไม่ได้เกิดจากการใช้โมเดลขนาดใหญ่เพียงอย่างเดียว แต่เกิดจากการประกอบหลาย Layer เข้าด้วยกัน

| หน้าที่ | องค์ประกอบ | รับผิดชอบอะไร | สิ่งที่ไม่ใช่ |
|---|---|---|---|
| **Model Intelligence** | LLM | การคิดให้เหตุผล เข้าใจภาษา และสร้างคำตอบ | ไม่ใช่ระบบจำระยะยาวหรือฐานข้อมูลสด |
| **Knowledge** | RAG | ดึงข้อเท็จจริงจากภายนอกเข้า Context Window | ไม่ใช่ตัวให้เหตุผลโดยตรง |
| **Past Information** | Memory | เก็บและเรียกคืนข้อมูลจากอดีตผ่าน Page In / Out | ไม่ใช่ Context ขนาดไม่จำกัด |
| **Way of Working** | Skills | ระเบียบวิธีและขั้นตอนทำงานอย่างเป็นระบบ | ไม่ใช่ Action API ภายนอก |
| **External Action** | Tools / MCP | ฟังก์ชันหรือ API ที่โต้ตอบกับโลกภายนอก | ไม่ใช่ตัวตัดสินใจลำดับขั้นตอน |
| **Order of Work** | Planning | จัดลำดับงานและเลือกกลยุทธ์อย่าง ReAct หรือ LATS | ไม่ใช่ตัวตรวจความถูกต้อง |
| **Check Result** | Verification | ตรวจผลระหว่างทางและผลลัพธ์สุดท้าย | ไม่ได้รับประกันความถูกต้อง 100% |

---

## กฎความจริง 4 ข้อที่ต้องจำ (Non-Guarantee Invariants)

1. **Retrieved ถูก ≠ Answer ถูก** ต่อให้ดึงเอกสารที่ตรงประเด็นเข้ามาใน Prompt โมเดลก็ยังมองข้ามหรือตีความผิดได้
2. **Compute เพิ่ม ≠ Factual Accuracy เพิ่มเสมอ** การเพิ่ม Inference-Time Compute ช่วยขยายพื้นที่คิด แต่ทดแทนข้อมูลภายนอกที่ขาดอยู่ไม่ได้
3. **Multi-Agent ≠ ดีกว่าเสมอ** การเพิ่ม Agent ทำให้ Communication Overhead, Latency, Cost และโอกาสเกิด Error Propagation สูงขึ้น
4. **Verification ไม่ได้การันตีความถูกต้องสมบูรณ์** ตัวตรวจทานหรือ Verifier เองก็อาจ Hallucinate หรือเกิด False Positive และ False Negative ได้

---

## แผนที่ความรู้ทั้ง 14 บท

### Core Curriculum · Groups 1–12
- [[Agent-Foundation-Context-RAG-Memory|Groups 1–4 · Model, Context, RAG และ Memory]]
  - Group 1 Model Intelligence & Inference-Time Compute
  - Group 2 Context Engineering
  - Group 3 Knowledge & RAG
  - Group 4 Memory Architecture
- [[Agent-Execution-Planning-Verification|Groups 5–7 · Skills, Tools, MCP, Planning และ Verification]]
  - Group 5 Skills, Tools & MCP
  - Group 6 Planning
  - Group 7 Reasoning, Reflection & Verification
- [[Agent-Production-HITL-Eval-GCA|Groups 8–12 · Multi-Agent, HITL, Eval, Production และ GCA]]
  - Group 8 Single-Agent vs Multi-Agent
  - Group 9 HITL & Observability
  - Group 10 Evaluation & Feedback Loop
  - Group 11 Production AI Agent Architecture
  - Group 12 General Cognitive Architecture

### Extension Track · Groups 13–14
- [[Agent-Security-and-Optimization|Groups 13–14 · Agentic Security และ Prompt Optimization]]
  - Group 13 Agentic Security & Guardrails ตามกรอบ OWASP Agentic Top 10
  - Group 14 Programmatic Prompt Optimization & DSPy

---

## คู่มือลงมือทำ (How-To)

- [[Agent-Design-Context-RAG-Memory|จัด Context Window, ตั้งค่า Agentic RAG และออกแบบ Memory]]
- [[Agent-Choose-Planning-and-MultiAgent|เลือก Planning Strategy และตัดสินใจใช้ Single vs Multi-Agent]]
- [[Agent-Harden-Security-and-HITL|วาง Guardrails, Least Privilege และระบบ HITL Escalation]]
- [[Agent-Evaluate-and-Optimize-Loop|วางระบบ Eval, คุม GCA Loop Budget และ Optimize ด้วย DSPy]]
