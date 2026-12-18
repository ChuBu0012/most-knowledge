---
title: Lab Group Management
topic: linux
type: practice
status: published
updated: 2026-12-18
aliases:
  - lab group management
tags: [linux, lab, group-management, ubuntu, practice]
---

# Lab: Group Management

อ้างอิงเนื้อหาหลัก: [[03-Group-Management]]

## 🎯 วัตถุประสงค์
1. สร้าง Group และเพิ่มสมาชิกด้วย `usermod -aG`
2. สังเกตพฤติกรรม Process Credentials และการใช้ `newgrp`
3. ตั้งค่า Shared Directory สำหรับทีม

## 🧪 ขั้นตอนการทดลอง

### 1. สร้าง Group และเพิ่ม User ปัจจุบันเข้า Group (Mutating)
```bash
sudo groupadd labteam
sudo usermod -aG labteam $USER
```

### 2. ตรวจสอบความต่างระหว่าง `/etc/group` กับ Shell ปัจจุบัน (Read-only)
```bash
getent group labteam
id
```
**สังเกต:** `getent group` เห็น `$USER` แล้ว แต่ `id` ใน Shell เดิมยังไม่เห็น `labteam`

### 3. รับสิทธิ์ Group ด้วย `newgrp`
```bash
newgrp labteam
id
```
**สังเกต:** ตอนนี้ `id` จะแสดง `labteam` เป็น Primary Group ชั่วคราวของ Subshell นี้ (พิมพ์ `exit` เพื่อออกจาก Subshell)

### 4. ทดลอง Shared Directory และทำความสะอาด (Mutating)
```bash
sudo mkdir -p /srv/labshared
sudo chown root:labteam /srv/labshared
sudo chmod 770 /srv/labshared
ls -ld /srv/labshared

# ทำความสะอาด
sudo rm -rf /srv/labshared
sudo gpasswd -d $USER labteam
sudo groupdel labteam
```
