---
title: Lab User Management
topic: linux
type: practice
status: published
updated: 2026-12-18
aliases:
  - lab user management
tags: [linux, lab, user-management, ubuntu, practice]
---

# Lab: User Management

อ้างอิงเนื้อหาหลัก: [[02-User-Management]]

## 🎯 วัตถุประสงค์
1. สร้าง User ด้วย `useradd` พร้อม Home Directory
2. ตรวจสอบข้อมูลใน `/etc/passwd` และ `/etc/shadow`
3. ย้าย Home Directory ด้วย `usermod -d -m` และลบ User ด้วย `userdel -r`

## 🧪 ขั้นตอนการทดลอง

> [!CAUTION] คำเตือน
> Lab นี้ใช้คำสั่ง `sudo` ที่สร้างและลบ User จริงบนระบบ ให้ใช้ชื่อ User ทดลอง (`labuser`) เท่านั้น

### 1. สร้าง User ทดลองและตั้งรหัสผ่าน (Mutating)
```bash
sudo useradd -m -s /bin/bash labuser
sudo passwd labuser
```

### 2. ตรวจสอบข้อมูล User (Read-only)
```bash
id labuser
getent passwd labuser
sudo grep '^labuser:' /etc/shadow
```

### 3. ย้าย Home Directory (Mutating)
```bash
sudo mkdir -p /srv/labhomes
sudo usermod -d /srv/labhomes/labuser -m labuser
getent passwd labuser
ls -ld /srv/labhomes/labuser
```

### 4. ทำความสะอาดหลังจบ Lab (Mutating)
```bash
sudo userdel -r labuser
sudo rmdir /srv/labhomes
```
