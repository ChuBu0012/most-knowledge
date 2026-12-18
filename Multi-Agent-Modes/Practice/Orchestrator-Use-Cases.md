---
title: Case Study - Orchestrator Use Cases
topic: multi-agent-modes
type: practice
status: published
updated: 2026-12-18
aliases:
  - orchestrator use cases
  - Case Study - Orchestrator Use Cases
tags: [multi-agent-modes, ai, multi-agent, orchestrator, workflow, case-study, practice]
---

# Case Study: ตัวอย่างการใช้งาน Orchestrator

> กลับไปหน้าหลัก: [[Multi-Agent-Modes-Home|Multi-Agent Modes]] · อ่านแนวคิด: [[Orchestrator]]

**Orchestrator** เหมาะกับงานที่มี **โครงสร้างซ้ำๆ จำนวนมาก** หรือมี **ขั้นตอนเป็น Pipeline ชัดเจน** โดยใช้โค้ด (เช่น Python workflow script) เป็นตัวคุมจังหวะทั้งหมด

---

## Use Case 1: Fan-out ตรวจสอบหรือ Refactor ไฟล์ 50 โมดูลพร้อมกัน

สมมติว่าต้องการ Migration API หรือตรวจมาตรฐานโค้ดในโฟลเดอร์ `src/modules/` ที่มีอยู่ 50 ไฟล์:
- แทนที่จะให้ Agent ตัวเดียวไล่เปิดอ่านทีละไฟล์จน context เต็ม
- สคริปต์ Orchestrator จะสแกนรายชื่อไฟล์ทั้ง 50 ไฟล์ แล้วสั่ง **`parallel()`** ยิง Agent ย่อย 50 ตัว (ตัวละ 1 ไฟล์) พร้อมกัน
- จากนั้นนำผลลัพธ์ของทั้ง 50 ตัวมา **Aggregate** เป็นรายงานสรุปหรือตารางเดียว

```mermaid
flowchart LR
    Script["Orchestrator Script<br/>(สแกนได้ 50 ไฟล์)"] -->|"parallel()"| M1["Agent: module-01"]
    Script -->|"parallel()"| M2["Agent: module-02"]
    Script -->|"parallel()"| M50["Agent: module-50"]
    M1 --> Agg["Aggregate Script<br/>รวมผลเป็น Markdown Report"]
    M2 --> Agg
    M50 --> Agg
```

---

## Use Case 2: Staged Pipeline สำหรับตรวจ PR ขนาดใหญ่

เมื่อมี PR ที่แก้หลายส่วน สคริปต์ Orchestrator สามารถจัดลำดับเป็น **Stage (`pipeline`)** ที่ผลจากขั้นก่อนส่งต่อให้ขั้นถัดไป:
1. **Stage 1 (Parallel Analysis)**: แยก Agent 3 ตัวตรวจคนละมุมพร้อมกัน (Logic/Bugs, Security, Performance)
2. **Stage 2 (Filter & Deduplicate)**: โค้ด/Agent ตัวกลางคัดเฉพาะประเด็นสำคัญและตัดตัวที่ซ้ำออก
3. **Stage 3 (Report / Fix)**: สรุปเป็น PR Review หรือส่งรายการที่คัดแล้วให้ Agent แก้ไข

```mermaid
flowchart LR
    Diff["PR Diff"] --> S1A["Stage 1: Bug Check"]
    Diff --> S1B["Stage 1: Security"]
    Diff --> S1C["Stage 1: Performance"]
    S1A --> S2["Stage 2: Filter & Deduplicate"]
    S1B --> S2
    S1C --> S2
    S2 --> S3["Stage 3: Final PR Summary"]
```

---

## สรุปจุดเด่นที่ได้จาก Use Case เหล่านี้
- **Scale ได้สูง**: จัดการงาน 20 ถึง 100+ ชิ้นพร้อมกันได้ด้วยลูปในโค้ด
- **Deterministic**: ลำดับขั้นและการรวมผลเป็นไปตามที่สคริปต์กำหนด ไม่หลุดกรอบ
- **ไม่ต้องคุยข้าม Agent**: แต่ละงานย่อยจบในตัวเอง แล้วส่งผลคืนสคริปต์ทันที
