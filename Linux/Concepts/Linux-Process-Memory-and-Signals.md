---
title: Process, Memory, Swap, I/O Redirection และ Signals เชิงลึก
topic: linux
type: concept
status: published
updated: 2026-12-19
aliases:
  - process vs thread
  - process states R S D T Z
  - vsz rss mem
  - swap page fault thrashing
  - zombie process lifecycle
  - sighup stdin stdout stderr
tags: [linux, concept, process, memory, swap, signal, zombie, systemd]
---

# Process, Memory, Swap, I/O Redirection และ Signals เชิงลึก

## 1. Process, Thread และ Process States

- **Program vs Process:** Program คือไฟล์คำสั่งบน Disk (เช่น `/usr/bin/sleep`) ส่วน Process คือ Instance ของโปรแกรมที่ถูกโหลดขึ้นมาทำงาน (มี `PID`, `PPID`, `UID`, `GID`, Memory, State และ File Descriptors ของตัวเอง ข้อมูลดูได้ใน `/proc/<PID>/status`)
- **Process vs Thread:** Process มี Address Space แยกจากกัน ส่วน **Thread** เป็นหน่วยการทำงานย่อยภายใน Process เดียวกัน ที่แชร์ Memory Address Space และ Open Files ร่วมกัน (ดูจำนวน Thread ได้ด้วย `ps -p <PID> -o pid,comm,nlwp` หรือ `top -H -p <PID>`)

| State | ความหมาย |
|---|---|
| `R` | **Running / Runnable** — กำลังทำงานหรือพร้อมใช้ CPU |
| `S` | **Interruptible Sleep** — รอเหตุการณ์ เช่น เวลา (`sleep`) หรือ I/O ปกติ |
| `D` | **Uninterruptible Sleep** — รอ I/O ระดับ Kernel (มักไม่ตอบสนองต่อ Signal จนกว่าจะพ้นการรอ) |
| `T` | **Stopped** — ถูกหยุดชั่วคราว (เช่น `SIGSTOP` หรือ `Ctrl + Z`) |
| `Z` | **Zombie** — ทำงานเสร็จแล้ว แต่ Parent ยังไม่เรียก `wait()` เพื่อเก็บ Exit Status |

*(ตัวอักษรเสริมเช่น `s`, `+`, `l` เป็นคุณสมบัติเพิ่มเติมของ Process ไม่ใช่ State หลัก)*

---

## 2. VSZ, RSS, `%MEM` และ Swap

- **VSZ (Virtual Memory Size):** ขนาด Virtual Address Space ทั้งหมดที่ Process จอง/Map ไว้ (รวมพื้นที่ที่ยังไม่ได้ใช้จริงใน RAM)
- **RSS (Resident Set Size):** ขนาด Memory ที่อยู่ใน Physical RAM จริง ณ ขณะนั้น
- **`%MEM`:** สัดส่วนของ `RSS` เทียบกับ Physical RAM ทั้งระบบ
- **RAM vs Swap:** Linux แบ่ง Memory เป็นหน่วยย่อยเรียกว่า **Page** (ฐาน 4 KB บน x86-64) เมื่อ RAM มีแรงกดดัน (Memory Pressure) ระบบสามารถย้าย Page ที่ไม่ค่อยได้ใช้ไปเก็บใน **Swap** บน Disk และเมื่อ Process เรียกใช้ Page นั้นอีกจะเกิด **Page Fault** เพื่ออ่านกลับเข้า RAM (หากอ่าน-เขียน Swap หนักต่อเนื่องจะเกิดภาวะ **Thrashing** ทำให้ระบบช้ามาก)

---

## 3. Standard Streams, `2>&1` และ `SIGHUP`

| เลข FD | ชื่อ | ความหมาย | ค่าเริ่มต้น |
|---|---|---|---|
| `0` | `stdin` | Standard Input | Keyboard |
| `1` | `stdout` | Standard Output | Terminal |
| `2` | `stderr` | Standard Error | Terminal |

- **`> file 2>&1`:** Shell ประมวลผล Redirection จาก **ซ้ายไปขวา** — เปลี่ยน `stdout (1)` ไปที่ `file` ก่อน แล้วจึงให้ `stderr (2)` ชี้ไปยังปลายทางเดียวกับ FD `1` (`&1`)
- **`SIGHUP` (Signal 1):** แจ้ง Process ว่า Terminal/Session ต้นทางสิ้นสุดลง (เช่น ปิด SSH) ทำให้ Background Job ที่ยังผูกกับ Session อาจหยุดทำงาน — `nohup` ใช้สั่งให้ Process เพิกเฉยต่อ `SIGHUP`

---

## 4. Signals สำคัญ และ Zombie Process

| Signal | เลข | ความหมาย | Process จัดการเองได้ไหม |
|---|---|---|---|
| `SIGTERM` | `15` | ขอให้หยุดทำงานอย่างเรียบร้อย (Cleanup ได้) | ได้ |
| `SIGKILL` | `9` | บังคับหยุดทันทีโดย Kernel | ไม่ได้ |
| `SIGINT` | `2` | Interrupt จาก `Ctrl + C` | ได้ |
| `SIGSTOP` | `19*` | หยุดทำงานชั่วคราว | ไม่ได้ |
| `SIGCONT` | `18*` | กลับมาทำงานต่อ | ได้ |

*\*เลขของ `SIGSTOP` / `SIGCONT` อาจต่างกันตามสถาปัตยกรรม ควรอ้างอิงด้วยชื่อ*

- **Zombie Process (`<defunct>`):** ไม่ได้ใช้ CPU และไม่มี Memory Address Space ของงานที่รันแล้ว แต่ยังค้าง **Process Table Entry และ PID** จนกว่า Parent Process จะเรียก `wait()` หรือ Parent จบลง (ซึ่ง PID 1 / Subreaper จะรับช่วง Reap ต่อ)

---

## 5. เกร็ด `systemd`: `preset` vs `enable`

- **`preset: enabled`:** เป็น **นโยบายค่าเริ่มต้น** ของระบบ (ไม่ใช่สถานะปัจจุบัน) ว่า Service นี้ควรถูก Enable หรือ Disable
- **`systemctl enable <service>`:** สร้าง **Symlink** ใน `/etc/systemd/system/multi-user.target.wants/` ชี้ไปยัง Unit File จริง (เช่น `/usr/lib/systemd/system/cron.service`) เพื่อตั้งค่าให้เริ่มตอน Boot โดยไม่ได้เริ่ม Process ทันที (`is-enabled` ต่างจาก `is-active`)

---

## เชื่อมโยง

- [[Linux-Manage-Processes-and-Signals]]: คู่มือคำสั่งจัดการ Process, Jobs และ Signals
- [[Linux-Troubleshoot-Slow-Server]]: วิธีไล่เช็กเมื่อ Server ช้า
