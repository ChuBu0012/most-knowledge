---
title: "How-To: เลือก Planning Strategy และตัดสินใจใช้ Single vs Multi-Agent"
topic: ai-agent-engineering
type: how-to
status: published
updated: 2026-12-18
aliases:
  - เลือก ReAct หรือ Plan-and-Execute
  - เมื่อไรใช้ Multi-Agent
  - Progressive Disclosure Skills MCP
  - Handoff Failure
tags: [ai-agent-engineering, ai, agent-engineering, planning, multi-agent, tools, how-to]
---

# เลือก Planning Strategy และตัดสินใจใช้ Single vs Multi-Agent

**ใช้เมื่อ:** ต้องออกแบบว่า Agent ควรวางแผนงานหลายขั้นแบบไหน และควรใช้ Agent เดียวหรือแยกหลาย Agent

## ขั้นตอน (ตัดสินใจก่อนเขียนโค้ด)

### 1. เลือก Planning Strategy ตามความแน่นอนของงาน

| ลักษณะงาน | Strategy ที่ควรใช้ | เหตุผล |
|---|---|---|
| ขั้นตอนตายตัว ไม่เปลี่ยนตามข้อมูล | **Workflow / State Machine** | Latency นิ่ง ค่าใช้จ่ายต่ำ และคาดเดาผลได้ง่าย |
| ต้องดูผล Tool ทีละขั้นแล้วปรับแผน | **ReAct** | ยืดหยุ่นตามผลสังเกตระหว่างทาง |
| แยก Step ล่วงหน้าได้หลายขั้น | **Plan-and-Execute / ReWOO** | ลดรอบเรียกโมเดลซ้ำและแยกงานวางแผนออกจากงานรัน |
| มีหลายทางเลือก ต้องลองรันจริงแล้วย้อนกลับได้ | **Tree of Thoughts / LATS** | ใช้ Backtracking เมื่อทางหนึ่งพัง แต่ Latency และ Cost สูง |

### 2. โหลด Skills และ Tools แบบ Progressive Disclosure

- ใส่เฉพาะชื่อและคำอธิบายสั้น ๆ ของ Skills หรือ MCP Tools ใน Context เริ่มต้น
- โหลดคู่มือเต็มของ Skill และ Tool Schema เฉพาะตัวที่ Agent เลือกใช้งานในรอบนั้น

### 3. ตัดสินใจ Single-Agent vs Multi-Agent

- **เริ่มจาก Single-Agent เสมอ** หากงานยังรันบน Context เดียวได้และแยกความรับผิดชอบผ่าน Skills กับ Tools ได้ชัดเจน
- **แยกเป็น Multi-Agent เฉพาะเมื่อจำเป็น** เช่น บริบทของงานย่อยตีกันจริง ๆ ต้องแยกสิทธิ์ Credential ขาดจากกัน หรือต้องการ Parallel Specialization ผ่าน Supervisor

## ตรวจว่าสำเร็จ

- งานเรียบง่ายจบใน Workflow หรือ Single-Agent ได้โดยไม่เสีย Token กับการส่งต่อข้อมูลข้าม Agent
- Agent ไม่สับสนเลือก Tool ผิดเพราะ Context เริ่มต้นมีเฉพาะ Metadata ที่จำเป็น
- มีกลไก **External Verification** (อย่าง Unit Test หรือ Schema Check) ตรวจผลหลังจบรอบแทนการเชื่อ Reflection ของโมเดลล้วน ๆ

## ถ้าไม่ได้

- **Multi-Agent ส่งต่องานแล้วข้อมูลหาย** → บังคับใช้ Structured Handoff Schema และตรวจ Output ก่อนส่งต่อ Sub-Agent ถัดไปเพื่อลด Error Propagation
- **LATS หรือ ReAct ช้าและแพงเกินไป** → ลดมาใช้ Plan-and-Execute หรือเปลี่ยนขั้นตอนที่แน่นอนให้เป็น Predefined Workflow

## ลึกกว่านี้

- [[Agent-Execution-Planning-Verification|Skills, Tools, MCP, Planning และ Verification (Groups 5–7)]]
- [[Agent-Production-HITL-Eval-GCA|Multi-Agent, HITL, Eval, Production และ GCA (Groups 8–12)]]
