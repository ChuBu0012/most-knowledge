---
title: Skills, Tools, MCP, Planning และ Verification (Groups 5–7)
topic: ai-agent-engineering
type: concept
status: published
updated: 2026-12-18
aliases:
  - Skill vs Tool
  - Progressive Disclosure MCP
  - ReAct Plan-and-Execute LATS
  - PRM Reflexion Verification
tags: [ai-agent-engineering, ai, agent-engineering, concept, tools, mcp, planning, verification]
---

# Skills, Tools, MCP, Planning และ Verification (Groups 5–7)

ส่วนที่ทำให้ AI Agent ลงมือทำงานจริง จัดลำดับงานหลายขั้นตอน และตรวจสอบความถูกต้องระหว่างทางได้ → กลับไปที่ [[AI-Agent-Engineering-Home|AI Agent Engineering Overview]]

---

## Group 5 · Skills, Tools & MCP

การแยกคำว่า Skill, Tool และ RAG ออกจากกันช่วยลดความสับสนเวลาออกแบบ Agent อย่างมาก

- **Skill** คือระเบียบวิธีและขั้นตอนการทำงาน (Procedural Knowledge) อย่างวิธีวิเคราะห์งบการเงินหรือขั้นตอน Debug ไม่ใช่ฟังก์ชันภายนอก และไม่ใช่ Prompt ลอย ๆ ที่ใส่ปนไปทั้งหมดตั้งแต่ต้น
- **Tool** คือความสามารถภายนอกที่ Agent เรียกใช้งานจริงผ่าน Schema อย่าง Query Database, ส่ง HTTP Request หรือรันคำสั่ง โดยต้องมี Error Handling และ Security คุมขอบเขตเสมอ
- **MCP (Model Context Protocol)** มาตรฐานกลางที่ช่วยให้ Agent เชื่อมต่อกับแหล่งข้อมูลและ Tool ภายนอกด้วยรูปแบบเดียวกันโดยไม่ต้องเขียนตัวเชื่อมใหม่ทุกครั้ง
- **Dynamic Skill Loading & Progressive Disclosure** หากโหลด Tool Schema และ Skill ทั้งหมดเข้า Context ตั้งแต่แรก โมเดลจะสับสนและเปลือง Token ระบบจึงควรแสดงเฉพาะรายการชื่อและคำอธิบายสั้น ๆ ก่อน แล้วค่อยโหลดรายละเอียดเต็มเมื่อจำเป็นต้องใช้จริง

---

## Group 6 · Planning

Planning คือการกำหนดลำดับขั้นตอนการทำงานเมื่อโจทย์ซับซ้อนเกินกว่าจะตอบจบในครั้งเดียว

| กลยุทธ์ | ทำงานอย่างไร | เหมาะกับงานแบบไหน | ข้อจำกัด |
|---|---|---|---|
| **Workflow / State Machine** | เดินตามโค้ดหรือเงื่อนไขที่กำหนดล่วงหน้า | งานที่ขั้นตอนแน่นอนและต้องการความเสถียร | ปรับตัวเมื่อเจอเคสนอกแผนไม่ได้ |
| **ReAct** | คิด ลงมือเรียก Tool และสังเกตผลสลับกันทีละขั้น | งานที่ต้องปรับตัวตามข้อมูลใหม่ระหว่างทาง | เปลืองรอบเรียกโมเดลและหลงทางได้ถ้ายาว |
| **Plan-and-Execute / ReWOO** | วางแผนภาพรวมให้ครบก่อน แล้วค่อยทยอยทำตามแผน | งานที่แยกขั้นตอนล่วงหน้าได้ชัด ช่วยลดจำนวนรอบคิด | ถ้าข้อมูลเปลี่ยนกลางทางต้อง Re-plan |
| **Tree of Thoughts (ToT)** | แตกกิ่งทางเลือกความคิดหลายสายแล้วประเมินเทียบกัน | งานที่ต้องลองหลายแนวทางก่อนตัดสินใจ | ใช้ Token และเวลาสูง |
| **LATS** | ผสาน Tree Search กับ External Feedback และ Backtracking | งานหลายทางเลือกที่ต้องลองรันจริงเพื่อวัดผลแล้วย้อนกลับได้ | Latency และ Cost สูง ไม่เหมาะกับงานเรียบง่าย |

---

## Group 7 · Reasoning, Reflection & Verification

เมื่อ Agent ทำงานหลายขั้นได้แล้ว ต้องมีระบบตรวจคุณภาพเพื่อลดโอกาสหลุดจากเป้าหมาย

- **Outcome Evaluation vs Process Reward Model (PRM)**
  - Outcome Evaluation ตรวจเฉพาะคำตอบสุดท้ายว่าถูกหรือผิด
  - PRM ตรวจให้คะแนนทีละขั้นระหว่างทาง ช่วยจับความผิดพลาดตั้งแต่เนิ่น ๆ ก่อนปัญหาลุกลาม
- **Reflection และ Reflexion** รูปแบบ **Generate → Critique → Revise** ช่วยให้ Agent ทบทวนและแก้งานตัวเองได้ แต่ถ้า Reflection โดยไม่มีหลักฐานภายนอกมาเทียบ อาจเกิด **Hallucinated Reflection** คือแก้จากผิดเป็นผิดกว่าเดิมด้วยความมั่นใจ
- **External Feedback & Verification Boundaries** การตรวจเทียบกับหลักฐานจริงอย่าง Unit Test, Schema Validator หรือผลจาก Tool ช่วยเพิ่มโอกาสจับข้อผิดพลาดได้มากกว่าการให้โมเดลตรวจตัวเองล้วน ๆ ถึงอย่างนั้น Verifier ก็ยังมีขอบเขตและไม่รับประกันความถูกต้อง 100%

---

## นำไปใช้งานจริง

- [[Agent-Choose-Planning-and-MultiAgent|How-To: เลือก Planning Strategy และตัดสินใจใช้ Single vs Multi-Agent]]
