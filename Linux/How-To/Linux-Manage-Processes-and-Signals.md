---
title: จัดการ Process, Background Jobs และส่ง Signals (ps, jobs, kill, nohup)
topic: linux
type: how-to
status: published
updated: 2026-12-19
aliases:
  - manage process linux
  - ps aux
  - kill pkill killall
  - background job nohup
  - 2>&1 redirect
  - หยุด process linux
tags: [linux, how-to, process, signal, jobs, ps, kill, nohup]
---

# จัดการ Process, Background Jobs และส่ง Signals

## ใช้เมื่อไร / คืออะไร

ใช้เมื่อต้องการ **ดู Process ที่กำลังทำงาน** บนเครื่อง, **รันงานเบื้องหลัง** ไม่ให้ค้าง Terminal (หรือกันหลุดเมื่อปิด SSH), **Redirect Output** ลงไฟล์, และ **ส่ง Signal เพื่อหยุดหรือพัก Process** (เช่น `SIGTERM`, `SIGKILL`, `SIGSTOP`)

---

## วิธีใช้ & ตัวอย่างจริง

### 1. ดู Process ด้วย `ps` (🖥️ Server / 💻 เครื่องเรา)

```bash
# ดูเฉพาะ Process ใน Terminal ปัจจุบัน
ps

# ดู Process ทั้งระบบ (นิยมใช้สุด)
ps aux

# ค้นหา Process ตามชื่อคำสั่ง
ps -C sleep -o pid,ppid,user,stat,%cpu,%mem,cmd

# เรียงตามการใช้ CPU หรือ RAM จากมากไปน้อย
ps aux --sort=-%cpu | head -n 10
ps aux --sort=-%mem | head -n 10

# ดู Process Tree (ความสัมพันธ์ Parent-Child)
pstree -p
```

### 2. จัดการ Background Jobs ใน Shell (🖥️ Server / 💻 เครื่องเรา)

```bash
# รันคำสั่งใน Background ทันทีด้วย &
sleep 300 &

# ดูรายการ Job พร้อม PID
jobs -l

# นำ Job หมายเลข 1 กลับมา Foreground
fg %1

# พัก Job ที่กำลังรันอยู่บน Foreground: กด Ctrl + Z (ส่ง SIGTSTP)
# จากนั้นสั่งให้ทำงานต่อใน Background:
bg %1

# หยุด Job หมายเลข 1
kill %1
```

### 3. Redirect Output และกันหลุดเมื่อปิด SSH (`2>&1` & `nohup`) (🖥️ Server)

```bash
# ส่งทั้ง stdout (1) และ stderr (2) ลงไฟล์เดียวกัน และรันเบื้องหลัง
ping -c 5 127.0.0.1 > ping.log 2>&1 &

# ดู Log แบบเรียลไทม์ (กด Ctrl + C เพื่อออกจากการดู Log เท่านั้น ไม่ได้หยุด Process)
tail -f ping.log

# รันงานระยะยาวผ่าน SSH ให้เพิกเฉยต่อ SIGHUP เมื่อปิด Terminal
nohup python3 app.py > app.log 2>&1 < /dev/null &
```

### 4. ส่ง Signal หยุด/พัก Process (`kill`, `pkill`, `killall`) (🖥️ Server / 💻 เครื่องเรา)

ลำดับที่ควรใช้เสมอคือ **ขอให้หยุดอย่างเรียบร้อย (`SIGTERM`) ก่อน** แล้วค่อยบังคับหยุด (`SIGKILL`) หากไม่ยอมหยุด:

```bash
# 1. ส่ง SIGTERM (15) — ค่าเริ่มต้นของ kill (ให้โปรแกรม Cleanup ก่อนออก)
kill 2456
# หรือระบุชื่อชัดเจน:
kill -TERM 2456

# 2. ถ้ายังไม่หยุด ค่อยบังคับหยุดด้วย SIGKILL (9)
kill -KILL 2456

# หยุดชั่วคราว (SIGSTOP) และให้ทำงานต่อ (SIGCONT)
kill -STOP 2456
kill -CONT 2456

# เลือกด้วย Pattern / ชื่อ / User (เช็กด้วย pgrep -a ก่อนเสมอ)
pgrep -a sleep
pkill -u chubu sleep
pkill -f "python3 worker.py"

# ส่ง Signal ไปยังทุก Process ที่ชื่อตรงกัน
killall -TERM sleep
```

---

## ตรวจว่าสำเร็จ

```bash
# ตรวจว่า Process ยังอยู่หรือไม่ (ถ้าจบแล้วจะไม่พบ PID นั้น)
ps -p 2456 -o pid,ppid,stat,cmd

# ตรวจ Job ที่เหลือใน Shell ปัจจุบัน
jobs -l
```

---

## ข้อควรระวัง / ถ้าไม่ได้

- **ลำดับของ `2>&1` สำคัญมาก:** ต้องเขียน `> app.log 2>&1` เสมอ (ห้ามสลับเป็น `2>&1 > app.log` เพราะ Shell อ่านจากซ้ายไปขวา ถ้าสลับ stderr จะยังออก Terminal)
- **อย่าเริ่มด้วย `kill -9` (`SIGKILL`) ทันที:** โปรแกรมจะไม่มีโอกาสบันทึกข้อมูลหรือปิดไฟล์/Connection อย่างเรียบร้อย
- **ระวัง `pkill` Pattern กว้างเกินไป:** ใช้ `pgrep -a <pattern>` ดูก่อนว่าตรงกับ Process ไหนบ้าง
- **`nohup` ไม่ใช่ Service Manager:** ไม่ช่วยรันใหม่เมื่อ Server Reboot หรือโปรแกรม Crash — งาน Production ระยะยาวควรใช้ `systemd` (และรู้ว่า `sudo systemctl enable <service>` จะสร้าง Symlink ใน `/etc/systemd/system/multi-user.target.wants/` ตามนโยบาย `preset`)

---

## ลึกกว่านี้

- [[Linux-Process-Memory-and-Signals]]: เข้าใจ Process States (`R/S/D/T/Z`), VSZ vs RSS, Threads, I/O Redirection และ `SIGHUP`
- [[Linux-Troubleshoot-Slow-Server]]: วิธีไล่หาสาเหตุเมื่อ Server ช้าและจัดการ Zombie Process
