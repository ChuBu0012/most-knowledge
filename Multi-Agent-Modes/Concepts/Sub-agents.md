---
title: Sub-agents
topic: multi-agent-modes
type: concept
status: published
updated: 2026-12-18
aliases:
  - sub agents
  - Sub-agents
tags: [multi-agent-modes, ai, multi-agent, sub-agents, delegation]
---

# Sub-agents

> กลับไปหน้าหลัก: [[Multi-Agent-Modes-Home|Multi-Agent Modes]]

**Sub-agents** คือรูปแบบ **Parent/Child Delegation** ที่ Agent หลัก (Parent) เรียก Agent เฉพาะทางขึ้นมาช่วยทำงานย่อยใน conversation แยก เพื่อไม่ให้ context หลักรกหรือเต็มเร็ว

---

## ลักษณะการทำงาน

- Parent เรียก `invoke_subagent` พร้อมกำหนด **Role** และ **Prompt** ของงานที่ต้องการ
- Sub-agent ทำงานใน context แยกของตัวเอง (สามารถเลือก workspace mode ได้ เช่น `inherit`, `share`, `branch`)
- เมื่อทำงานเสร็จ Sub-agent จะส่งผลลัพธ์กลับมาที่ Parent
- หากมีงานต่อเนื่องในเรื่องเดิม Parent สามารถส่งข้อความกลับไปหา Sub-agent ตัวเดิมได้ (`send_message`) โดยไม่ต้องเริ่มใหม่

```mermaid
flowchart TD
    P["Parent Agent"] -->|"invoke_subagent (Research)"| R["research"]
    P -->|"invoke_subagent (Review)"| Rev["code-review-security"]
    P -->|"invoke_subagent (UI Test)"| B["browser"]
    R -->|"สรุปผลกลับ"| P
    Rev -->|"รายงานผลกลับ"| P
    B -->|"ผลทดสอบกลับ"| P
```

---

## จุดเด่นและข้อจำกัด

- **จุดเด่น**:
  - **Context Isolation**: งานค้นคว้าหรือดีบักที่ต้องอ่านไฟล์จำนวนมากจะไม่กินพื้นที่ context ของแชทหลัก
  - **เฉพาะทาง**: เลือกใช้ sub-agent ตามความถนัดได้ทันที (เช่น `research`, `investigator`, `test-verifier`, `browser`)
- **ข้อจำกัด**:
  - Sub-agent สื่อสารกับ Sub-agent ตัวอื่นโดยตรงไม่ได้ ทุกอย่างต้องวิ่งผ่าน Parent ทำให้ Parent อาจเป็นคอขวดหากงานซับซ้อน

> [!note] เทียบกับโหมดอื่น
> ถ้างานมีหลายส่วนที่ต้องคุยประสานกันเอง (เช่น Backend กับ Frontend ตกลง API contract) ให้ขยับไปใช้ [[Swarm]]
