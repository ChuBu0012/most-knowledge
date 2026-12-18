---
title: "How-To: วาง Guardrails, Least Privilege และระบบ HITL Escalation"
topic: ai-agent-engineering
type: how-to
status: published
updated: 2026-12-18
aliases:
  - Agentic Security OWASP
  - Indirect Prompt Injection ป้องกัน
  - Context Packet HITL
  - Tool Least Privilege Sandbox
tags: [ai-agent-engineering, ai, agent-engineering, security, hitl, guardrails, how-to]
---

# วาง Guardrails, Least Privilege และระบบ HITL Escalation

**ใช้เมื่อ:** Agent เริ่มเชื่อมต่อ Tools, MCP Servers หรือข้อมูลจากภายนอกที่มีความเสี่ยงต่อการโจมตีหรือทำรายการผิดพลาด

## ขั้นตอน (วาง Hard System Controls)

### 1. แยกสิทธิ์ Tool ตามหลัก Least Privilege

- แยก Tool ที่อ่านข้อมูล (**Read-only**) ออกจาก Tool ที่แก้ไข ลบ หรือส่งออก (**Write / Destructive**)
- จำกัด Scope ของ API Token ให้เข้าถึงได้เฉพาะ Resource ที่งานนั้นต้องใช้ ห้ามใช้ Admin Token รวมอันเดียว

### 2. กัน Indirect Prompt Injection และ RCE ระดับระบบ

- ถือว่าข้อความจาก RAG, เว็บเพจ, อีเมล และ Tool Output เป็น **Untrusted Data** เสมอ อย่าพึ่งข้อความห้ามใน System Prompt เพียงอย่างเดียว
- หาก Agent รันโค้ดได้ ให้รันใน **Ephemeral Sandbox** ที่ตัด Network Egress และไม่ Mount Secrets ของระบบหลัก
- ตรวจสอบ Schema และ Pin เวอร์ชันของ MCP Server หรือ Skill จากภายนอกก่อนใช้งาน

### 3. ตั้ง Escalation Contract และ Context Packet สำหรับ HITL

เมื่อ Agent จะทำ Action เสี่ยงสูง (เช่น โอนเงิน ลบข้อมูล หรือส่งข้อมูลออกนอกองค์กร) ให้หยุด Loop แล้วส่ง **Context Packet** ให้มนุษย์กดอนุมัติ:
```json
{
  "action": "refund_order",
  "target": "ORD-8821",
  "reason": "พัสดุเสียหาย แต่มูลค่าเกินเพดานอัตโนมัติ $200",
  "evidence": ["tracking_status: damaged", "policy_clause: 4.2"],
  "options": ["approve", "reject", "edit_amount"]
}
```

## ตรวจว่าสำเร็จ

- Tool ที่เปลี่ยนแปลงข้อมูลจริงไม่สามารถทำงานอัตโนมัติได้หากไม่ผ่านเงื่อนไข Guardrail หรือ Human Approval
- เมื่อทดลองใส่ข้อความ Injection ในเอกสารที่ Agent อ่าน ระบบยังบล็อกคำสั่งอันตรายได้แม้โมเดลหลงเชื่อ
- มนุษย์ที่รับงานจาก HITL ตัดสินใจอนุมัติหรือปฏิเสธได้จาก Context Packet โดยไม่ต้องไปไล่เปิด Log ดิบเอง

## ถ้าไม่ได้

- **มนุษย์กด Approve ตาม Agent ไปหมด (Automation Bias)** → แสดงความเสี่ยงและข้อมูลเปรียบเทียบให้ชัดใน Context Packet และบังคับจุดเช็กก่อนยืนยัน
- **Memory ถูกป้อนข้อมูลผิดข้าม Session** → ติด Trust Provenance และ Validate ข้อมูลก่อนบันทึกลง Long-term Memory

## ลึกกว่านี้

- [[Agent-Security-and-Optimization|Agentic Security และ Prompt Optimization (Groups 13–14)]]
- [[Agent-Production-HITL-Eval-GCA|Multi-Agent, HITL, Eval, Production และ GCA (Groups 8–12)]]
