---
title: Orchestrator
topic: multi-agent-modes
type: concept
status: published
updated: 2026-12-18
aliases:
  - orchestrator
tags: [multi-agent-modes, ai, multi-agent, orchestrator, workflow]
---

# Orchestrator

> กลับไปหน้าหลัก: [[Multi-Agent-Modes-Home|Multi-Agent Modes]]

**Orchestrator** คือรูปแบบ Multi-Agent ที่เรากำหนดลำดับการทำงาน (Control Flow) ด้วยโค้ดหรือสคริปต์อย่างชัดเจน แล้วสั่งเรียก Agent ย่อยหลายตัวในรูปแบบ **Fan-out / Parallel** หรือ **Staged Pipeline**

---

## ลักษณะการทำงาน

1. **Fan-out**: สคริปต์หลักแตกงานออกเป็นรายการย่อย (เช่น รายชื่อไฟล์ 50 ไฟล์ หรือรายการ bug 10 ตัว) แล้วสั่งรัน Agent พร้อมกัน (`parallel`)
2. **Pipeline**: นำผลลัพธ์จาก Stage แรกส่งต่อให้ Agent ใน Stage ถัดไปตามลำดับที่เขียนไว้
3. **Aggregate**: โค้ดหลักรวบรวมผลลัพธ์ทั้งหมดมากรอง สรุป หรือบันทึกเป็นรายงานเดียว

```mermaid
flowchart LR
    S["Orchestrator Script"] --> A1["Agent 1 (File A)"]
    S --> A2["Agent 2 (File B)"]
    S --> A3["Agent 3 (File C)"]
    A1 --> Agg["Aggregate / Next Stage"]
    A2 --> Agg
    A3 --> Agg
```

---

## จุดเด่นและข้อจำกัด

- **จุดเด่น**:
  - ควบคุม flow ได้แม่นยำ ทำซ้ำได้เหมือนเดิม (Deterministic)
  - ประมวลผลงานจำนวนมากพร้อมกันได้เร็ว โดยไม่ปนเปื้อน context หลัก
- **ข้อจำกัด**:
  - Agent ย่อยแต่ละตัวไม่สามารถคุยตกลงหรือปรับแผนร่วมกันระหว่างทางได้ ต้องผ่าน logic ของสคริปต์เท่านั้น

> [!note] เทียบกับโหมดอื่น
> ถ้าต้องการแค่งานย่อย 1 ถึง 2 ชิ้นโดยไม่ต้องเขียนสคริปต์คุม flow ให้ใช้ [[Sub-agents]] แต่ถ้างานต้องให้ Agent คุยตกลงกันเองระหว่างทาง ให้ใช้ [[Swarm]]
