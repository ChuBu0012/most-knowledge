---
title: Linux Common Issues
topic: linux
type: how-to
status: published
updated: 2026-12-21
aliases:
  - Linux Common Issues
  - linux troubleshooting
  - แก้ปัญหา linux
  - linux error
tags: [linux, troubleshooting, sysadmin, ubuntu, how-to]
---

# Linux Common Issues & Troubleshooting

> [!summary] ใช้เมื่อไร / คืออะไร
> ใช้เป็นคู่มือไล่เช็กอาการยอดฮิตบน Linux/macOS (Permission denied, Command not found, Disk เต็ม, Port ชนกัน) เพื่อแก้ปัญหาหน้างานได้เร็ว

คู่มือวิเคราะห์และแก้ไขปัญหาที่พบบ่อยในการบริหารจัดการ Linux Server

---

## 1. เพิ่ม User เข้า Group แล้ว แต่ยังใช้งานสิทธิ์ของ Group นั้นไม่ได้

- **อาการ:** รัน `sudo usermod -aG docker alice` สำเร็จ และ `getent group docker` มีชื่อ `alice` แล้ว แต่เมื่อ `alice` รัน `id` หรือเข้าถึงไฟล์ของกลุ่ม `docker` ยังติด `Permission denied`
- **สาเหตุ:** Process Credentials ของ Shell ปัจจุบันถูกโหลดไว้ตั้งแต่ตอน Login แล้ว การแก้ `/etc/group` ไม่ได้อัปเดต Shell ที่เปิดอยู่
- **วิธีแก้:**
  - ให้ User **Logout แล้ว Login ใหม่**
  - หรือใช้คำสั่ง `newgrp docker` เพื่อเปิด Subshell ใหม่ที่มีสิทธิ์ของกลุ่มนั้นทันที
- **อ้างอิง:** [[03-Group-Management]]

---

## 2. ใช้ `usermod -G` แล้วสิทธิ์ `sudo` หรือ Group อื่นหายหมด

- **อาการ:** หลังรัน `sudo usermod -G developers alice` เพื่อเพิ่มกลุ่ม `developers` ปรากฏว่า `alice` หลุดออกจากกลุ่ม `sudo` และกลุ่มอื่นๆ ทั้งหมด
- **สาเหตุ:** Option `-G` โดยไม่มี `-a` (Append) จะ **เขียนทับ** Supplementary Groups เดิมทั้งหมด
- **วิธีแก้:**
  - ใช้ User ที่มีสิทธิ์ `sudo` อื่น (หรือ `root`) รันคำสั่งคืนสิทธิ์:
    ```bash
    sudo usermod -aG sudo alice
    ```
  - **ข้อควรจำ:** ใช้ `-aG` เสมอเมื่อต้องการเพิ่ม Group
- **อ้างอิง:** [[03-Group-Management]]

---

## 3. `sudo` ปฏิเสธการใช้งาน: Authentication vs Authorization

| ข้อความ Error | ขั้นตอนที่ล้มเหลว | สาเหตุ | วิธีแก้ |
| :--- | :--- | :--- | :--- |
| `Sorry, try again.` (หรือข้อความ `insults`) | **Authentication** | พิมพ์รหัสผ่านของ **User ปัจจุบัน** ผิด | ตรวจสอบรหัสผ่านของตัวเอง (ไม่ใช่รหัส `root`) |
| `<user> is not in the sudoers file.` | **Authorization** | User ไม่มีสิทธิ์ใช้ `sudo` ใน `/etc/sudoers` | ให้ Admin เพิ่ม User เข้ากลุ่ม `sudo` (`sudo usermod -aG sudo <user>`) |

- **อ้างอิง:** [[04-Privilege-Management]]

---

## 4. ตั้งค่า `umask` ใน `~/.bashrc` แล้ว แต่ Service (`systemd`) ไม่เปลี่ยนตาม

- **อาการ:** เพิ่ม `umask 027` ใน `~/.bashrc` แล้ว แต่ไฟล์ที่ Service (เช่น Nginx หรือ Custom App) สร้างขึ้นมายังได้ Permission เดิม (`644`)
- **สาเหตุ:** `systemd` ไม่ได้รัน Service ผ่าน Interactive Shell จึงไม่อ่าน `~/.bashrc`
- **วิธีแก้:** กำหนด `UMask=0027` ในส่วน `[Service]` ของไฟล์ Unit File (`.service`) แล้วรัน `sudo systemctl daemon-reload && sudo systemctl restart <service>`
- **อ้างอิง:** [[01-Umask]]

---

## 5. สร้าง User ด้วย `useradd` แล้วไม่มี Home Directory

- **อาการ:** รัน `sudo useradd alice` แล้ว Login ไม่ได้หรือไม่มี `/home/alice`
- **สาเหตุ:** `useradd` บน Ubuntu เป็น Low-level command ที่ไม่สร้าง Home Directory ให้โดยอัตโนมัติถ้าไม่ระบุ `-m`
- **วิธีแก้:** สร้าง Home Directory ย้อนหลังหรือใช้ `-m` ตั้งแต่แรก (`sudo useradd -m -s /bin/bash alice`)
- **อ้างอิง:** [[02-User-Management]]
