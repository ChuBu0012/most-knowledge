---
title: Case Study - Teamwork URL Shortener
topic: multi-agent-modes
type: practice
status: published
updated: 2026-12-18
aliases:
  - teamwork url shortener
  - Case Study - Teamwork URL Shortener
tags: [multi-agent-modes, ai, multi-agent, teamwork, case-study, challenger, nodejs, practice]
---

# Case Study: URL Shortener + Click Analytics (`/teamwork`)

> กลับไปหน้าหลัก: [[Multi-Agent-Modes-Home|Multi-Agent Modes]] · อ่านแนวคิด: [[Teamwork]]

ตัวอย่างการทำงานจริงของ **`/teamwork`** ในการสร้างเว็บแอป **URL Shortener + Click Analytics** (Zero-dependency, in-memory) ใน `/Users/most-too/Desktop/swarm-test` ตั้งแต่ขั้นสัมภาษณ์จนผ่าน Gate 1 และ Gate 2

---

## สิ่งที่เกิดขึ้นในแต่ละเฟส

1. **Interview & Approval**: ตอบคำถาม 5 ข้อ (กำหนดโหมด demo, in-memory, ห้าม copy/รัน external script, ใช้ `node:test`) และอนุมัติ Draft Prompt
2. **Spec Phase**: `teamwork_spec_miner` สร้าง `SPEC.md` (310 บรรทัด) และ `teamwork_spec_reviewer` ตรวจทานก่อนเขียนโค้ด
3. **Implementation & Testing**:
   - **Backend**: `src/store.js`, `src/validation.js`, `src/static.js`, `src/app.js`, `src/server.js` (รองรับ `POST /api/shorten`, `GET`/`HEAD /:code`, `GET /api/urls`, `GET /api/stats/:code`, `GET /api/events` SSE)
   - **Frontend**: `public/index.html`, `public/styles.css`, `public/app.js` (ไม่มี inline scripts/styles หรือ `innerHTML`)
   - **Tests**: `test/api.test.js`, `test/security.test.js`
4. **Gate 2 (Challenger พบปัญหาและตีกลับ)**:
   - `teamwork_challenger` ทดสอบเชิงรุกแล้วพบว่า **URL แบบ non-ASCII ความยาว 2048 ตัวอักษร** เมื่อ encode แล้วขยายเกิน HTTP header limit
   - Orchestrator ส่งทีมแก้โค้ดและเพิ่ม regression test ใน `test/challenger.test.js` จากนั้นรัน Gate 1 & Gate 2 ซ้ำจนผ่าน (`18/18` tests, `PASS`)

---

## Sequence Diagram การทำงานจริง

```mermaid
sequenceDiagram
    actor User
    participant Coord as Main Agent (Coordinator)
    participant Int as teamwork_interviewer
    participant Orch as teamwork_orchestrator
    participant Team as Spec / Dev / Test Team
    participant Gate as Reviewer & Challenger

    %% 1. Interview & Approval
    User->>Coord: สั่ง /teamwork สร้าง URL Shortener
    Coord->>Orch: invoke_subagent (teamwork)
    Orch->>Int: เตรียมคำถามสัมภาษณ์
    Int-->>Coord: ส่ง 5 คำถาม
    Coord->>User: ถามคำถาม 5 ข้อ (ask_question)
    User-->>Coord: ตอบคำถาม (demo, in-memory, ห้าม copy/external)
    Coord->>Int: ส่งคำตอบกลับ
    Int-->>Coord: ส่ง Draft Prompt
    Coord->>User: แสดงไฟล์ Draft Prompt ให้ตรวจสอบ
    User-->>Coord: "yes" (อนุมัติ)
    Coord->>Orch: ส่ง Approved task prompt

    %% 2. Spec Phase + User Status Check
    Orch->>Team: Spec Phase (spec_miner -> spec_reviewer)
    User->>Coord: "ถึงไหนละ"
    Coord->>Orch: ขออัปเดตสถานะ
    Orch-->>Coord: กำลังตรวจ SPEC.md (read-only audit)
    Coord-->>User: รายงานสถานะ Spec Phase

    %% 3. Implementation & Testing
    Team-->>Orch: SPEC.md ผ่าน review
    par Parallel Implementation
        Orch->>Team: Backend (src/*) & Frontend (public/*)
    and
        Orch->>Team: test_writer เขียน api.test.js & security.test.js
    end
    Orch-->>Coord: Cron 1: Dev เสร็จแล้ว, Test Writer กำลังเขียนเทสต์
    Coord-->>User: อัปเดตความคืบหน้า

    %% 4. Gate 1 & Gate 2 (Challenger Issue)
    Orch->>Gate: Gate 1: node --check & node --test
    Gate-->>Orch: ผ่าน (PASS)
    Orch->>Gate: Gate 2: teamwork_reviewer & teamwork_challenger
    Gate-->>Orch: challenger พบปัญหา! (URL non-ASCII 2048 ตัวอักษรเกิน HTTP header limit)
    Orch->>Team: แก้โค้ด + เพิ่ม regression test (test/challenger.test.js)
    Team-->>Orch: แก้ไขเสร็จ
    Orch->>Gate: รัน Gate 1 & Gate 2 ซ้ำ (18/18 tests)
    Gate-->>Orch: reviewer (PASS) & challenger (PASS)

    %% 5. Final Delivery
    Orch-->>Coord: ส่ง Summary ฉบับสมบูรณ์
    Coord-->>User: สรุปผลงานและผลตรวจทั้งหมด (18/18 pass)
```
