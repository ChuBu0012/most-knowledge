---
title: Multi-Agent, HITL, Eval, Production และ GCA (Groups 8–12)
topic: ai-agent-engineering
type: concept
status: published
updated: 2026-12-18
aliases:
  - Single vs Multi-Agent
  - HITL Escalation Contract
  - LLM-as-a-Judge Trajectory Eval
  - General Cognitive Architecture
tags: [ai-agent-engineering, ai, agent-engineering, concept, multi-agent, hitl, evaluation, production, gca]
---

# Multi-Agent, HITL, Eval, Production และ GCA (Groups 8–12)

การขยายระบบจาก Agent ตัวเดียวไปสู่สถาปัตยกรรม Production และการรวมทุกองค์ประกอบเป็น Loop เดียว → กลับไปที่ [[AI-Agent-Engineering-Home|AI Agent Engineering Overview]]

---

## Group 8 · Single-Agent vs Multi-Agent

การใช้หลาย Agent ไม่ได้เก่งกว่า Agent เดียวเสมอไป เพราะทุกครั้งที่แยก Agent จะมีต้นทุนแฝงตามมาทันที

- **เมื่อไรควรคง Single-Agent** งานส่วนใหญ่ที่ใช้ Tools และ Skills ชัดเจนทำงานบน Single-Agent ได้เสถียรกว่า เร็วกว่า และไล่หา Bug ง่ายกว่า
- **เมื่อไรควรแยก Multi-Agent** เมื่อขอบเขตงานใหญ่จนบริบทตีกัน ต้องแยกสิทธิ์การเข้าถึงอย่างเด็ดขาด หรือแยก Specialization ชัดเจน เช่น Supervisor จ่ายงานให้ Sub-Agent เฉพาะทาง
- **ความเสี่ยงหลัก**
  - **Communication Overhead & Cost** ส่งบริบทไปมาหลายต่อทำให้ Token และ Latency พุ่งสูง
  - **Handoff Failures** Agent ตัวหนึ่งส่งข้อมูลไม่ครบ ทำให้อีกตัวตีความเป้าหมายผิด
  - **Error Propagation** ความผิดพลาดของ Sub-Agent ตัวแรกไหลต่อไปพังทั้งสายงาน

---

## Group 9 · HITL & Observability

ระบบอัตโนมัติในงานจริงต้องมองเห็นได้ทุกจังหวะและหยุดขอความเห็นจากมนุษย์เป็น

- **Human-in-the-Loop (HITL)** ใช้กับการกระทำที่มีผลกระทบสูงหรือย้อนกลับไม่ได้อย่างการโอนเงิน ลบข้อมูล หรือส่งออกภายนอก
- **Escalation Contracts & Context Packets** เวลาหยุดงานส่งให้มนุษย์ตัดสินใจ Agent ต้องไม่โยนแค่ Error ดิบ ๆ แต่ต้องส่ง **Context Packet** ที่สรุปเป้าหมาย สถานะปัจจุบัน หลักฐาน และทางเลือกที่แนะนำเพื่อให้คนตัดสินใจได้ในไม่กี่วินาที
- **Observability & Tracing** ต้องเก็บ **Trajectory** ครบทุกขั้นตั้งแต่ Input, Context ที่ดึงมา, Tool Calls และผลตรวจของ Verifier เพื่อย้อนดูได้เสมอว่าพลาดตรงขั้นตอนไหน

---

## Group 10 · Evaluation & Feedback Loop

จะรู้ได้อย่างไรว่าการแก้ Prompt, เปลี่ยน Model หรือปรับ Tool ทำให้ระบบดีขึ้นจริงโดยไม่ทำของเดิมพัง

- **มิติที่ต้องวัด** อย่าวัดแค่คำตอบสุดท้าย (Outcome) แต่ต้องทำ **Trajectory Evaluation** เพื่อดูว่า Agent เรียก Tool ถูกตัว ถูกลำดับ และใช้จำนวนรอบเหมาะสมหรือไม่
- **เครื่องมือประเมิน** ผสมระหว่าง **Deterministic Checks** อย่าง Unit Test / Schema Check, **LLM-as-a-Judge** สำหรับเกณฑ์เชิงคุณภาพ, **Human Evaluation** สำหรับเคสกำกวม และ **Regression Tests** ทุกครั้งก่อนปล่อยเวอร์ชันใหม่
- **Feedback Loop** นำเคสที่พลาดจาก Production Trace กลับมาเติมใน Eval Set เพื่อกันไม่ให้เกิดปัญหาซ้ำ

---

## Group 11 · Production AI Agent Architecture

ระบบ Production แยกความรับผิดชอบออกเป็น Layer ที่ดูแลและเปลี่ยนไส้ในได้อิสระ

1. **Orchestration & Routing** รับคำขอและเลือกโมเดลหรือเส้นทางทำงาน
2. **Context & Memory Layer** คัดกรอง RAG, Memory และจัด Context Window
3. **Planning & Reasoning Layer** วางแผนและปรับแผนตามผลสังเกต
4. **Skill & Tool Execution Layer** รัน Tool ผ่าน Schema พร้อม Timeout และ Fallback
5. **Verification & Guardrails** ตรวจคำตอบและบังคับ Policy ก่อนตอบหรือลงมือ
6. **HITL & Escalation** ดัก Action เสี่ยงสูงให้มนุษย์อนุมัติ
7. **Observability & Evaluation** เก็บ Trace ไปวัดผลและปรับปรุงต่อเนื่อง

---

## Group 12 · General Cognitive Architecture (GCA)

**GCA** คือการนำ Groups 1–11 มาประกอบเข้าเป็น **Unified Iterative Loop** เดียวกัน

- **Workflow vs Agent** ถ้างานมีขั้นตอนตายตัว ให้ใช้ Predefined Workflow เพื่อคุม Latency และความแน่นอน แต่ถ้างานต้องปรับเส้นทางตามสภาพแวดล้อม ค่อยใช้ Cognitive Loop แบบวนซ้ำ: **Understand → Construct Context → Plan → Select Skill/Tool → Execute → Verify/Reflect → HITL Gate / Final Answer → Log & Evaluate**
- **Guardrails คุม Loop ที่ขาดไม่ได้**
  - **Max Iterations & Token Budget** ป้องกัน Infinite Loop และค่าใช้จ่ายบานเมื่อ Tool ภายนอกล่มซ้ำ
  - **State Compression Between Turns** บีบอัดผลรอบเก่าเหลือเฉพาะ Working State ที่จำเป็น กันอาการ Context Snowballing

---

## นำไปใช้งานจริง

- [[Agent-Choose-Planning-and-MultiAgent|How-To: เลือก Planning Strategy และตัดสินใจใช้ Single vs Multi-Agent]]
- [[Agent-Harden-Security-and-HITL|How-To: วาง Guardrails, Least Privilege และระบบ HITL Escalation]]
- [[Agent-Evaluate-and-Optimize-Loop|How-To: วางระบบ Eval, คุม GCA Loop Budget และ Optimize ด้วย DSPy]]
