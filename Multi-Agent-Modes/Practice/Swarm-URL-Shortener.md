---
title: Case Study - Swarm URL Shortener
topic: multi-agent-modes
type: practice
status: published
updated: 2026-12-18
aliases:
  - swarm url shortener
  - Case Study - Swarm URL Shortener
tags: [multi-agent-modes, ai, multi-agent, swarm, case-study, nodejs, practice]
---

# Case Study: URL Shortener + Click Analytics (`swarm-test`)

> กลับไปหน้าหลัก: [[Multi-Agent-Modes-Home|Multi-Agent Modes]] · อ่านแนวคิด: [[Swarm]]

ตัวอย่างการทำงานจริงของ `/swarm` ในการสร้างเว็บแอปพลิเคชัน **URL Shortener + Click Analytics** ด้วย Node.js (Zero-dependency) โดยแบ่งงานแบบ **Parallel Build**

---

## การแบ่งหน้าที่ในทีม

เนื่องจากโฟลเดอร์โปรเจกต์ยังไม่ได้ `git init` จึงใช้ `workspace: "inherit"` ร่วมกัน แต่ **ออกแบบการแบ่งไฟล์ไม่ให้ชนกันเลย (Zero-overlap ownership)**:

| Member | หน้าที่ & ไฟล์ที่รับผิดชอบ | สิ่งที่ทำ |
| :--- | :--- | :--- |
| **`backend`** | `server.js`, `store.js` | เสนอ API Contract บน board, สร้าง HTTP server, store (`data.json`), static serving |
| **`frontend`** | `public/index.html` | รออ่าน API Contract แล้วสร้าง Dashboard ย่อลิงก์ + คัดลอก + live polling สถิติ |
| **`tester`** | `test/api.test.js` | รออ่าน API Contract แล้วเขียน integration test ด้วย `node:test` (7 cases) |
| **`monitor`** | *(เฝ้าดูระบบ)* | รอตรวจจับ stall หากทั้งทีมเงียบผิดปกติ |

---

## API Contract ที่ตกลงกันบน Board (`#5`)

`backend` โพสต์ข้อตกลงกลางให้ `@frontend` และ `@tester` เห็นพร้อมกันก่อนลงมือเขียนโค้ด:
1. `POST /api/shorten`: รับ `{ url, slug? }` คืน `201` (หรือ `400` invalid URL, `409` duplicate slug)
2. `GET /:code`: `302` redirect ไปยังปลายทาง พร้อมบันทึก `{ timestamp, userAgent, referer }` (หรือ `404`)
3. `GET /api/urls`: คืนรายการ URL ทั้งหมดพร้อมยอดคลิก
4. `GET /api/stats/:code`: คืนสถิติและประวัติการคลิกของ `:code`
5. Static: `GET /` เสิร์ฟ `public/index.html` และ export `createServer(store)` / `createStore(null)` เพื่อใช้เทสต์แบบ in-memory

---

## Sequence Diagram การทำงานจริง

```mermaid
sequenceDiagram
    actor User
    participant Coord as Coordinator
    participant Board as Message Board
    participant BE as backend
    participant FE as frontend
    participant Test as tester
    participant Mon as monitor

    User->>Coord: สั่ง /swarm สร้าง URL Shortener
    Coord->>Board: swarm add (สร้างทีม + แจก brief #1-#4)
    Board-->>Mon: ปลุก #1 (เฝ้าดู stall)
    Board-->>BE: ปลุก #2 (รับ brief)
    Board-->>FE: ปลุก #3 (รับ brief)
    Board-->>Test: ปลุก #4 (รับ brief)

    Note over BE,Test: 1. ตกลง API Contract กันก่อน
    BE->>Board: โพสต์ #5 เสนอ API contract (@frontend @tester)
    Board-->>FE: ปลุกให้เห็น #5
    Board-->>Test: ปลุกให้เห็น #5

    Note over BE,Test: 2. แยกกันเขียนโค้ดพร้อมกัน (คนละไฟล์ ไม่ชนกัน)
    BE->>BE: เขียน server.js, store.js
    FE->>FE: เขียน public/index.html
    Test->>Test: เขียน test/api.test.js

    Note over BE,Test: 3. ทยอยส่งงานกลับ Coordinator
    BE->>Board: #6 @coordinator [done]
    Board-->>Coord: ปลุก Coordinator (เห็น #6)
    Coord->>Board: swarm_wait (รอที่เหลือ)

    Test->>Board: #7 @coordinator [done] (7/7 pass)
    Board-->>Coord: ปลุก Coordinator (เห็น #7)
    Coord->>Board: swarm_wait (รอ frontend)

    FE->>Board: #8 @coordinator [done]
    Board-->>Coord: ปลุก Coordinator (เห็น #8)

    Coord->>Coord: รัน node --test ยืนยัน (7/7 pass)
    Coord->>Board: #9 [done] (บอก monitor ว่าจบงานแล้ว)
    Coord->>User: สรุปผลการทำงาน

    Note over User,FE: 4. ตัวอย่างการปลุก Worker เดิมมาทำงานต่อ
    User->>Coord: ขอปรับ UI ให้ modern ขึ้น
    Coord->>Board: #10 @frontend ปรับปรุง public/index.html
    Board-->>FE: ปลุก frontend จากสถานะ waiting
    FE->>FE: อัปเกรด UI (glassmorphic, micro-interactions)
    FE->>Board: #11 @coordinator [done]
    Coord->>Board: #12 [done]
    Coord->>User: แจ้งอัปเดต UI เสร็จสมบูรณ์
```
