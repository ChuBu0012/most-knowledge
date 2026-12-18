---
title: 04 Privilege Management
topic: linux
type: concept
status: published
updated: 2026-12-18
aliases:
  - Privilege Management
  - sudo
  - sudoers
  - visudo
tags: [linux, sysadmin, sudo, privilege, security, ubuntu]
---

# 04. Linux Privilege และ Sudo

## Table of Contents
- [[#1. Concept]]
- [[#2. How It Works]]
- [[#3. Important Terms]]
- [[#4. Commands]]
- [[#5. Examples]]
- [[#6. Configuration Files]]
- [[#7. Common Mistakes]]
- [[#8. Knowledge Check]]

---

## 1. Concept

Linux ใช้ **UID** เป็นตัวระบุผู้ใช้ในการตรวจสอบสิทธิ์เป็นหลัก ไม่ได้อาศัยชื่อ Username โดยตรง

**ตัวอย่างระดับสิทธิ์:**

| User | ความสามารถ |
| :--- | :--- |
| **Regular User** (เช่น `most`) | ทำงานภายใต้สิทธิ์ปกติของตัวเอง |
| **User ในกลุ่ม `sudo`** | มีสิทธิ์เรียกใช้คำสั่งผ่าน `sudo` ตาม Configuration (ยังคงเป็น User เดิม ไม่ใช่ `root`) |
| **`root`** | Superuser มี **UID 0** และมีสิทธิ์ระดับผู้ดูแลระบบสูงสุด |

> [!NOTE] อย่าสับสนระหว่างกลุ่ม `sudo` กับ `root`
> การเป็นสมาชิกกลุ่ม `sudo` ไม่ได้แปลว่าเป็น `root` ผู้ใช้ยังคงเป็น User เดิม เพียงแต่สามารถขอสิทธิ์เพิ่มเฉพาะคำสั่งผ่าน `sudo` ได้เท่านั้น

---

## 2. How It Works

### `su` (Switch User) vs `sudo` (Superuser Do)
- **`su [options] [username]`:** ใช้เปลี่ยนตัวตนของ Shell ไปเป็น User อื่นจนกว่าจะ `exit` (ถามรหัสผ่านของ **User ปลายทาง**)
  - **`su alice`**: เปลี่ยน User แต่ยังรักษา Environment บางส่วนจาก Shell เดิม
  - **`su - alice`**: เปลี่ยน User พร้อมเริ่ม **Login Shell** ใหม่ โหลด Environment ของเป้าหมาย (`HOME`, `PATH`, Shell configuration, Working directory)
  - **`su -`**: เปลี่ยนเป็น `root` พร้อม Login Environment (ถามรหัสผ่านของ `root`)
  - **`exit`**: ออกจาก Shell ที่เปลี่ยน User กลับมาเป็น Shell เดิม
- **`sudo <command>`:** ยกระดับสิทธิ์ **เฉพาะคำสั่งที่เรียก** โดยไม่เปลี่ยนตัวตนของ Shell ปัจจุบัน (ค่าเริ่มต้นมักเป็น `root` และถามรหัสผ่านของ **User ปัจจุบัน**)

### Authentication vs Authorization
เมื่อคุณรันคำสั่ง `sudo <command>` ระบบจะตรวจสอบ 2 ขั้นตอนที่ต้องแยกให้ออก:
1. **Authentication (การยืนยันตัวตน):** คุณเป็นผู้ใช้ที่อ้างตัวจริงหรือไม่ -> ตรวจ **Password ของผู้เรียก `sudo`**
2. **Authorization (การอนุญาตสิทธิ์):** ผู้ใช้นี้ได้รับอนุญาตให้รันคำสั่งนี้หรือไม่ -> ตรวจสอบจากนโยบายใน `/etc/sudoers` และ `/etc/sudoers.d/`

### กรณี `sudo` ปฏิเสธรหัสผ่าน และ `insults`
- หากพิมพ์รหัสผ่านผิด `sudo` จะแจ้ง `Sorry, try again.` (ถ้าเปิด `Defaults insults` ใน `sudoers` อาจแสดงข้อความกวนๆ แทน)
- **แยกให้ออก:**
  - `Sorry, try again.` -> **Authentication ไม่ผ่าน** (พิมพ์รหัสผิด)
  - `<user> is not in the sudoers file.` -> **Authorization ไม่ผ่าน** (ไม่มีสิทธิ์ใช้ `sudo`)

---

## 3. Important Terms

- **Authentication:** การพิสูจน์ตัวตน (เช่น การกรอกรหัสผ่าน)
- **Authorization:** การตรวจสอบสิทธิ์ว่าได้รับอนุญาตให้ทำคำสั่งนั้นหรือไม่
- **Privilege Escalation:** การยกระดับสิทธิ์ชั่วคราวเพื่อทำงานระดับผู้ดูแลระบบ
- **Least Privilege:** หลักการให้สิทธิ์เท่าที่จำเป็นต้องใช้เท่านั้น

---

## 4. Commands

| คำสั่ง | ประเภท | ต้องใช้ `sudo`? | หน้าที่ |
| :--- | :--- | :--- | :--- |
| `whoami` | Read-only | ไม่ต้อง | แสดงชื่อ User ปัจจุบันของ Shell |
| `id` | Read-only | ไม่ต้อง | แสดง UID, GID และ Group membership ของ User ปัจจุบัน |
| `getent group sudo` | Read-only | ไม่ต้อง | ตรวจสอบรายชื่อสมาชิกในกลุ่ม `sudo` |
| `sudo -l` | Read-only | ใช้รหัสตัวเอง | ตรวจสอบว่า User ปัจจุบันมีสิทธิ์รันคำสั่งอะไรผ่าน `sudo` ได้บ้าง |
| `sudo visudo` | Mutating | **ต้องใช้** | เปิดแก้ไข `/etc/sudoers` พร้อม **ตรวจ Syntax อัตโนมัติ** ก่อนบันทึก |
| `sudo -v` | Read-only | ใช้รหัสตัวเอง | ต่ออายุ sudo timestamp (ไม่ต้องพิมพ์รหัสใหม่ชั่วคราว) |
| `su -` / `su - <user>` | Mutating (Session) | ไม่ต้อง (ใช้รหัสปลายทาง) | สลับเข้าสู่ Login Shell ของ `root` หรือ User อื่น |

---

## 5. Examples

### ตรวจสอบสิทธิ์ `sudo` ของตัวเอง (Read-only)
```bash
sudo -l
```
**Expected Output (ตัวอย่าง User ในกลุ่ม `sudo` บน Ubuntu):**
```text
User alice may run the following commands on ubuntu-server:
    (ALL : ALL) ALL
```

### แก้ไขไฟล์ Sudoers อย่างปลอดภัย (Mutating)
```bash
sudo visudo
```
*หากพิมพ์ Syntax ผิด `visudo` จะเตือนและไม่ยอมให้บันทึก เพื่อป้องกันไม่ให้ระบบ `sudo` พังทั้งเครื่อง*

---

## 6. Configuration Files

- **`/etc/sudoers`**: ไฟล์หลักกำหนดสิทธิ์ `sudo` (ห้ามแก้ด้วย `nano`/`vim` ตรงๆ ให้ใช้ `visudo`)
- **`/etc/sudoers.d/`**: โฟลเดอร์สำหรับวางไฟล์ Config ย่อย (แนะนำให้สร้างไฟล์ใหม่ที่นี่แทนการแก้ `/etc/sudoers` โดยตรง)

---

## 7. Common Mistakes

1. **แก้ `/etc/sudoers` ด้วย `nano` โดยตรง:**
   - หากพิมพ์ผิดแม้แต่ตัวเดียว `sudo` จะใช้งานไม่ได้ทั้งระบบ และถ้า `root` ถูกล็อกไว้จะแก้กลับยากมาก
2. **สับสนระหว่างรหัสผ่านของตัวเองกับรหัส `root`:**
   - `sudo` ถามรหัสผ่านของ **User ที่กำลังรันคำสั่ง** ไม่ใช่รหัสของ `root`

---

## 8. Knowledge Check

1. ข้อความ `<user> is not in the sudoers file` เกิดจากปัญหาในขั้นตอน Authentication หรือ Authorization?
2. ทำไมจึงต้องใช้ `sudo visudo` แทน `sudo nano /etc/sudoers`?

<details>
<summary>คลิกเพื่อดูเฉลย</summary>

1. **Authorization** (ยืนยันตัวตนได้ แต่ไม่มีสิทธิ์ใช้ `sudo` ใน `/etc/sudoers`)
2. เพราะ `visudo` จะตรวจสอบ Syntax ก่อนบันทึก ป้องกันไม่ให้ไฟล์ `/etc/sudoers` พังจนใช้ `sudo` ไม่ได้ทั้งระบบ

</details>
