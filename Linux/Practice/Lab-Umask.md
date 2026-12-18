---
title: Lab Umask
topic: linux
type: practice
status: published
updated: 2026-12-18
aliases:
  - lab umask
tags: [linux, lab, umask, ubuntu, practice]
---

# Lab: Umask

อ้างอิงเนื้อหาหลัก: [[01-Umask]]

## 🎯 วัตถุประสงค์
1. ทดสอบผลลัพธ์ของ `umask` ค่า `022`, `027`, `077` ต่อไฟล์และ Directory ใหม่
2. พิสูจน์ว่า `umask` ไม่มีผลย้อนหลังต่อไฟล์ที่สร้างไว้แล้ว

## 🧪 ขั้นตอนการทดลอง

### 1. เตรียมพื้นที่ทดลองและดูค่าเริ่มต้น
```bash
mkdir -p ~/lab-umask && cd ~/lab-umask
umask
umask -S
```

### 2. ทดสอบ `umask 022`
```bash
umask 022
touch file_022.txt
mkdir dir_022
ls -ld file_022.txt dir_022
```
**Expected Output:** `file_022.txt` ได้ `644` (`-rw-r--r--`), `dir_022` ได้ `755` (`drwxr-xr-x`)

### 3. ทดสอบ `umask 077` และตรวจไฟล์เดิม
```bash
umask 077
touch file_077.txt
mkdir dir_077
ls -ld file_022.txt file_077.txt dir_077
```
**สังเกต:** `file_022.txt` ยังคงเป็น `644` เหมือนเดิม ไม่เปลี่ยนตาม `umask 077`

### 4. คืนค่า `umask` และลบไฟล์ทดลอง
```bash
umask 022
cd ~ && rm -rf ~/lab-umask
```
