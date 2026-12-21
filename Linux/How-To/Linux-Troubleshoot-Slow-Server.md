---
title: ไล่หาสาเหตุ Server ทำงานช้า และจัดการ Zombie Process
topic: linux
type: how-to
status: published
updated: 2026-12-19
aliases:
  - server slow troubleshoot
  - load average
  - high cpu ram swap
  - zombie process defunct
  - vmstat iowait
  - เซิร์ฟเวอร์ช้า
tags: [linux, how-to, troubleshooting, performance, cpu, memory, swap, zombie]
---

# ไล่หาสาเหตุ Server ทำงานช้า และจัดการ Zombie Process

## ใช้เมื่อไร / คืออะไร

ใช้เมื่อ **SSH เข้า Ubuntu Server ได้แต่ตอบสนองช้าผิดปกติ** — ไล่ตรวจทีละชั้น (Load Average → CPU → RAM/Swap → I/O) แทนการเดาสุ่มหรือรีบ `kill -9` รวมถึงวิธีตรวจและจัดการ **Zombie Process (`Z` / `<defunct>`)**

---

## วิธีใช้ & ตัวอย่างจริง (🖥️ Server)

### 1. ตรวจภาพรวม 3 อย่างแรก

```bash
uptime          # ดู Load Average (1, 5, 15 นาที)
nproc           # ดูจำนวน Logical CPU เพื่อเทียบกับ Load Average
free -h         # ดู RAM (available) และ Swap (used)
top             # ดูภาพรวมสด (กด P เรียงตาม CPU, กด M เรียงตาม RAM, กด q ออก)
```

### 2. เจาะลึกตามอาการที่พบ

- **ถ้าสงสัย CPU หนัก** (`%id` ต่ำ, `%us` หรือ `%sy` สูง):

```bash
ps aux --sort=-%cpu | head -n 10
```

- **ถ้าสงสัย RAM เต็ม / Swap หนัก** (`available` ต่ำ, `Swap used` สูง):

```bash
# ดูว่ามีการย้ายข้อมูลเข้า-ออก Swap (si / so) ต่อเนื่องหรือไม่ (ทุก 1 วิ, 5 ครั้ง)
vmstat 1 5

# หา Process ที่ใช้ RAM (RSS) สูงสุด
ps aux --sort=-%mem | head -n 10
ps -p 3010 -o pid,ppid,user,stat,%cpu,%mem,vsz,rss,etime,cmd
```

- **ถ้า CPU ไม่สูง แต่เครื่องหน่วง (I/O Bottleneck)** (`%wa` สูง, `vmstat` มีค่า `b` สูง):

```bash
# หา Process ที่ติดสถานะ D (Uninterruptible Sleep — รอ Disk/I/O)
ps -eo pid,ppid,stat,wchan:20,cmd | awk '$3 ~ /^D/'
```

### 3. ตรวจและจัดการ Zombie Process (`Z`)

```bash
# ค้นหา Process สถานะ Z (<defunct>)
ps aux | awk '$8 ~ /Z/ {print}'
# หรือ
ps -eo pid,ppid,stat,cmd | grep ' Z'

# ดู Parent Process (PPID) ของ Zombie ตัวนั้น
ps -p 2400 -o pid,ppid,stat,cmd
```

---

## ตรวจว่าสำเร็จ

- ระบุคอขวดได้ชัดเจนว่าเป็น **CPU Pressure**, **Memory Pressure (Swap)** หรือ **I/O Bottleneck (`D` state)** ก่อนตัดสินใจ Restart หรือหยุด Process
- กรณี Zombie: หลังแก้หรือ Restart Parent Process แล้ว รัน `ps aux | awk '$8 ~ /Z/ {print}'` ต้องไม่พบรายการ Zombie เดิม

---

## ข้อควรระวัง / ถ้าไม่ได้

- **Load Average สูงไม่ได้แปลว่า CPU เต็มเสมอไป:** บน Linux ค่า Load นับรวมงานที่รอ I/O แบบ Uninterruptible (`D`) ด้วย ต้องดู `nproc` และ `%wa` ประกอบ
- **Process สถานะ `D` มักไม่ตอบสนองต่อ `kill -9`:** เพราะกำลังรอ Kernel I/O อยู่ ต้องแก้ที่ต้นเหตุของ Storage/I/O
- **ห้ามใช้ `kill -9` ใส่ Zombie Process โดยตรง:** Zombie จบการทำงานไปแล้ว แค่รอ Parent เรียก `wait()` — ต้องตรวจและจัดการที่ **Parent Process (`PPID`)** แทน

---

## ลึกกว่านี้

- [[Linux-Process-Memory-and-Signals]]: ความหมายของ `R/S/D/T/Z`, `VSZ` vs `RSS`, Swap/Page Fault และวงจรชีวิต Zombie Process
- [[Linux-Manage-Processes-and-Signals]]: คำสั่งจัดการ Process และส่ง Signal อย่างปลอดภัย
