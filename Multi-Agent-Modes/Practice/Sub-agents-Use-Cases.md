---
title: Case Study - Sub-agents Use Cases
topic: multi-agent-modes
type: practice
status: published
updated: 2026-12-18
aliases:
  - sub agents use cases
  - Case Study - Sub-agents Use Cases
tags: [multi-agent-modes, ai, multi-agent, sub-agents, case-study, practice]
---

# Case Study: ตัวอย่างการใช้งาน Sub-agents

> กลับไปหน้าหลัก: [[Multi-Agent-Modes-Home|Multi-Agent Modes]] · อ่านแนวคิด: [[Sub-agents]]

**Sub-agents** เหมาะกับงานที่ต้องการ **"ผู้เชี่ยวชาญเฉพาะทาง"** ไปจัดการงานย่อยใน context แยก แล้วส่งเฉพาะสรุปกลับมาให้ Parent โดยไม่ทำให้แชทหลักรก

---

## Use Case 1: ค้นหาสาเหตุบั๊ก + ตรวจความปลอดภัยก่อน Merge

สมมติว่าเรากำลังแก้บั๊กในโปรเจกต์ขนาดใหญ่ที่มีไฟล์หลายร้อยไฟล์:
1. Parent สั่ง **`research`** (read-only) ไปไล่หาจุดที่เรียกใช้ Auth Token ทั้งหมดใน repo แล้วสรุปกลับมา
2. Parent นำจุดที่พบมาแก้ไขโค้ดเอง
3. Parent สั่ง **`code-review-security`** ไปตรวจ diff ของเราแบบ adversarial เพื่อหาช่องโหว่หรือ edge case
4. Parent สั่ง **`test-verifier`** เขียน regression test เพิ่มและรันยืนยัน

```mermaid
sequenceDiagram
    actor User
    participant Parent as Parent Agent
    participant Res as research
    participant Sec as code-review-security
    participant Test as test-verifier

    User->>Parent: ช่วยแก้บั๊ก Token หมดอายุแล้วไม่ refresh
    Parent->>Res: invoke_subagent (ค้นหา flow refresh token ทั้ง repo)
    Res-->>Parent: สรุปไฟล์และจุดเรียกใช้ทั้งหมด
    Parent->>Parent: แก้ไขโค้ดตามจุดที่พบ
    par ตรวจงานและเขียนเทสต์ขนานกัน
        Parent->>Sec: invoke_subagent (ตรวจ security & edge cases)
        Parent->>Test: invoke_subagent (เขียน test & รัน verify)
    end
    Sec-->>Parent: รายงานผล (ผ่าน / มีจุดเสี่ยงตรงไหน)
    Test-->>Parent: ผลรัน test ผ่านทั้งหมด
    Parent->>User: สรุปการแก้ไขและผลตรวจ
```

---

## Use Case 2: ทดสอบ UI จริงบน Browser (`browser`)

เมื่อทำหน้าเว็บเสร็จ (เช่น Dashboard ใน [[Swarm-URL-Shortener]]):
- แทนที่ Parent จะใช้ `curl` เช็กแค่ API, Parent สามารถเรียก **`browser`** sub-agent ให้เปิดหน้าเว็บจริง, กรอกฟอร์ม, กดปุ่ม Copy, เช็ก Console Error และตรวจว่าหน้าจอแสดงผลถูกต้อง
- หากเกิดหน้า Login หรือติดขั้นตอนที่ต้องถาม User ตัว `browser` sub-agent จะหยุดรอและแจ้ง Parent ให้ถาม User จากนั้น Parent ใช้ `send_message` ปลุก tab เดิมขึ้นมาทำต่อได้ทันที

---

## สรุปจุดเด่นที่ได้จาก Use Case เหล่านี้
- **Context หลักสะอาด**: การอ่านไฟล์ 30 ถึง 50 ไฟล์ของ `research` ไม่มาเปลือง context ของ Parent
- **แยกบทบาทชัด**: คนเขียนโค้ด (Parent) กับคนตรวจ (`code-review-security`, `test-verifier`) แยกขาดจากกัน ลด bias
- **ต่อบทสนทนาเดิมได้**: ใช้ `send_message` คุยต่อกับ sub-agent ตัวเดิมได้เมื่อมีงานต่อเนื่อง
