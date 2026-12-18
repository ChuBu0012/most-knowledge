---
title: Agentic Security และ Prompt Optimization (Groups 13–14 Extension)
topic: ai-agent-engineering
type: concept
status: published
updated: 2026-12-18
aliases:
  - OWASP Agentic Top 10
  - Indirect Prompt Injection
  - DSPy Signatures SIMBA GEPA
tags: [ai-agent-engineering, ai, agent-engineering, concept, security, dspy, extension]
---

# Agentic Security และ Prompt Optimization (Groups 13–14)

เนื้อหาส่วนเสริม (Extension Track) ที่ต่อยอดจากหลักสูตรหลัก 12 บท เพื่อปิดช่องโหว่ด้านความปลอดภัยใน Production และเปลี่ยนการปรับ Prompt ให้วัดผลได้เชิงโปรแกรม → กลับไปที่ [[AI-Agent-Engineering-Home|AI Agent Engineering Overview]]

---

## Group 13 · Agentic Security & Guardrails (OWASP Agentic Top 10)

Chatbot ทั่วไปเสี่ยงแค่ข้อความตอบกลับผิดพลาด แต่ AI Agent ถือ Credentials, Memory และสิทธิ์รัน Tool ได้เอง ความเสี่ยงจึงยกระดับเป็น **Systemic Execution Risks** ตามกรอบ OWASP Top 10 for Agentic Applications (ASI01–ASI10)

- **ASI01 Agent Goal Hijack** ผู้โจมตีซ่อนคำสั่งในเอกสาร RAG, หน้าเว็บ หรือไฟล์ที่ผู้ใช้ส่งเข้ามา (Indirect Prompt Injection) เพื่อเบี่ยงเป้าหมายของ Agent
- **ASI02 & ASI03 Tool Misuse และ Privilege Abuse** Agent เรียก Tool เกินขอบเขตที่ควรทำได้ หรือเอาสิทธิ์ Token ของ User ไปใช้ในคำสั่งที่ไม่ได้รับอนุญาต
- **ASI04 & ASI05 Supply Chain และ Unexpected Code Execution** ช่องโหว่จาก MCP Server หรือ Skill ภายนอกที่ไม่ได้ตรวจสอบ รวมถึงการให้ Agent รันโค้ดบนเครื่องจริงโดยไม่มี Sandbox
- **ASI06 Memory & Context Poisoning** การป้อนข้อมูลเท็จลง Vector Store หรือ Long-term Memory เพื่อให้ Agent จำผิดและตัดสินใจพลาดข้าม Session
- **ASI07 & ASI08 Insecure Inter-Agent Communication และ Cascading Failures** การปลอมข้อความระหว่าง Agent หรือความผิดพลาดจุดเดียวที่ลุกลามทั้งสายงาน
- **ASI09 & ASI10 Human Trust Exploitation และ Rogue Drift** มนุษย์กดอนุมัติตามคำแนะนำ Agent โดยไม่ตรวจซ้ำ หรือ Agent หลุดกรอบพฤติกรรมเมื่อวนลูปยาว

### หลักป้องกันระดับระบบ (System Controls)

การสั่งใน System Prompt ว่าห้ามทำตามคำสั่งจากเอกสารเป็นเพียง Soft Guardrail ที่หลบเลี่ยงได้ ระบบจริงจึงต้องคุมด้วย Hard Controls:
1. แยก Untrusted Data ออกจาก Instruction และบังคับ **HITL Approval** ก่อน Action เปลี่ยนแปลงข้อมูลสำคัญ
2. ใช้ **Least Privilege Tool Scopes** แยกสิทธิ์ Read-only ออกจาก Write หรือ Delete
3. รันโค้ดใน **Ephemeral Sandbox** ที่ตัด Network Egress และไม่ Mount Secrets ของระบบหลัก
4. Pin เวอร์ชันและตรวจ Schema ของ MCP Server หรือ Skill ภายนอกก่อนเปิดใช้

---

## Group 14 · Programmatic Prompt Optimization & DSPy

การนั่งแก้ Prompt String ด้วยมือมักพังเมื่อเปลี่ยน Model หรือเพิ่ม Tool ใหม่ แนวคิดของ **DSPy** คือการเขียน Agent เป็นโปรแกรมที่ปรับจูนด้วย Metric อัตโนมัติ

- **Signatures over Strings** ประกาศสเปก Input และ Output อย่างชัดเจน เช่น `question, trajectory, tools -> next_tool, args` แทนการเขียนย่อหน้าสั่งงานตายตัว
- **Modular Agent Pipelines** แยกโมดูลเลือก Tool ออกจากโมดูลสรุปคำตอบ เพื่อให้ Optimizer แก้เฉพาะส่วนที่เป็นคอขวด
- **Trajectory & Constraint Metrics** ตัววัดผลสำหรับ Agent ต้องตรวจทั้งลำดับการเรียก Tool, กฎรูปแบบข้อมูลอย่าง format วันที่ และความสำเร็จของงานปลายทาง ไม่ใช่ดูแค่ Exact Match ของคำตอบสุดท้าย
- **Agent Optimizers** อัลกอริทึมอย่าง `SIMBA` (ปรับจาก mini-batch trajectories) หรือ `GEPA` (reflective prompt evolution) จะช่วยปรับทั้ง Instruction และ Few-shot Examples ให้ทำคะแนนบน Eval Set ได้ดีขึ้น
- **ป้องกัน Overfitting** ต้องแยกชุดข้อมูล **Untouched Test Set** ออกจาก Trainset เสมอ และเปิดอ่าน **Compiled Artifacts** ก่อนปล่อยขึ้น Production เพื่อตรวจว่าไม่มีคำสั่งหรือตัวอย่างที่ขัดกับ Policy

---

## นำไปใช้งานจริง

- [[Agent-Harden-Security-and-HITL|How-To: วาง Guardrails, Least Privilege และระบบ HITL Escalation]]
- [[Agent-Evaluate-and-Optimize-Loop|How-To: วางระบบ Eval, คุม GCA Loop Budget และ Optimize ด้วย DSPy]]
