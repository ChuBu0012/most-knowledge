---
title: 03 Group Management
topic: linux
type: concept
status: published
updated: 2026-12-18
aliases:
  - Group Management
  - groupadd
  - newgrp
tags: [linux, sysadmin, group-management, permissions, ubuntu]
---

# 03. Group Management

## Table of Contents
- [[#1. Concept]]
- [[#2. How It Works]]
- [[#3. Important Terms]]
- [[#4. Commands]]
- [[#5. Examples]]
- [[#6. Configuration Files]]
- [[#7. Common Mistakes]]
- [[#8. Hands-on Lab]]
- [[#9. Knowledge Check]]

---

## 1. Concept

**Group** คือกลไกการจัดกลุ่ม User เพื่อให้ง่ายต่อการกำหนดสิทธิ์เข้าถึงไฟล์, Directory และทรัพยากรร่วมกัน แทนที่จะต้องกำหนดสิทธิ์ให้ User ทีละคน

---

## 2. How It Works

### Primary Group vs Supplementary Groups
- **Primary Group:** กลุ่มหลักของ User (ระบุใน `/etc/passwd` ช่องที่ 4) ใช้เป็น Group Owner เริ่มต้นเมื่อ User สร้างไฟล์ใหม่
- **Supplementary (Secondary) Groups:** กลุ่มเสริมที่ User เป็นสมาชิกเพิ่มเติม (ระบุใน `/etc/group`) ใช้เพื่อรับสิทธิ์เข้าถึงไฟล์ของกลุ่มอื่น

### Group Membership vs Process Credentials
> [!IMPORTANT] จุดสำคัญที่คนมักสับสน
> การแก้ไข `/etc/group` (เช่น ด้วย `usermod -aG`) **ไม่ได้อัปเดตสิทธิ์ของ Shell ที่เปิดอยู่ทันที!**

- เมื่อ User Login ระบบจะอ่าน Group Membership มาสร้างเป็น **Process Credentials** (PID/UID/GID list) ของ Shell นั้น
- Process ลูกที่เกิดจาก Shell นั้นจะสืบทอด Credentials เดิมไปเรื่อยๆ
- **วิธีรับ Group Membership ใหม่:**
  1. **Logout แล้ว Login ใหม่** (วิธีมาตรฐานและสมบูรณ์ที่สุด)
  2. ใช้คำสั่ง `newgrp <group>` เพื่อเปิด Subshell ใหม่ที่มีสิทธิ์ของ Group นั้นชั่วคราว

---

## 3. Important Terms

- **Primary Group:** กลุ่มหลักประจำตัว User
- **Supplementary Group:** กลุ่มเสริมที่ User เข้าร่วมเพิ่มเติม
- **Process Credentials:** ข้อมูล UID/GID ที่ Kernel ผูกไว้กับ Process ที่กำลังรันอยู่
- **Shared Directory:** โฟลเดอร์ที่ตั้งค่าให้สมาชิกใน Group เดียวกันทำงานร่วมกันได้

---

## 4. Commands

| คำสั่ง | ประเภท | ต้องใช้ `sudo`? | หน้าที่ |
| :--- | :--- | :--- | :--- |
| `groups [user]` | Read-only | ไม่ต้อง | แสดงรายชื่อ Group ที่ User เป็นสมาชิก |
| `id [user]` | Read-only | ไม่ต้อง | แสดง UID, Primary GID และ Supplementary GIDs |
| `getent group <group>` | Read-only | ไม่ต้อง | ตรวจสอบข้อมูลของ Group จาก `/etc/group` |
| `sudo groupadd <group>` | Mutating | **ต้องใช้** | สร้าง Group ใหม่ |
| `sudo groupdel <group>` | Mutating | **ต้องใช้** | ลบ Group (ต้องไม่ใช่ Primary Group ของ User ที่ยังมีอยู่) |
| `sudo usermod -aG <group> <user>` | Mutating | **ต้องใช้** | เพิ่ม User เข้า Supplementary Group (`-a` = Append, `-G` = Supplementary) |
| `sudo gpasswd -d <user> <group>` | Mutating | **ต้องใช้** | ลบ User ออกจาก Group |
| `newgrp <group>` | Mutating (Session) | ไม่ต้อง (ถ้าเป็นสมาชิก) | เปิด Subshell ใหม่โดยเปลี่ยน Primary Group ชั่วคราว |

---

## 5. Examples

### สร้าง Group และเพิ่มสมาชิก (Mutating)
```bash
sudo groupadd devteam
sudo usermod -aG devteam alice
```

### ตรวจสอบสมาชิกใน Group (Read-only)
```bash
getent group devteam
```
**Expected Output (ตัวอย่าง):**
```text
devteam:x:1005:alice
```

### จัดการ Shared Directory สำหรับทีม
```bash
sudo mkdir -p /srv/devteam
sudo chown root:devteam /srv/devteam
sudo chmod 770 /srv/devteam
```
- **ผลลัพธ์:** เฉพาะ `root` และสมาชิกใน `devteam` เท่านั้นที่เข้าถึงและเขียนไฟล์ใน `/srv/devteam` ได้

---

## 6. Configuration Files

### `/etc/group`
เก็บข้อมูล Group 4 ช่อง คั่นด้วย `:`
```text
devteam:x:1005:alice,bob
```
1. Group Name (`devteam`)
2. Password placeholder (`x`)
3. GID (`1005`)
4. Member list (`alice,bob` — รายชื่อ Supplementary members)

---

## 7. Common Mistakes

1. **ใช้ `usermod -G` โดยลืม `-a` (Append):**
   - `sudo usermod -G devteam alice` จะ **เขียนทับ (Overwrite)** Supplementary Groups เดิมทั้งหมดของ `alice` ทิ้ง! (เช่น อาจหลุดจากกลุ่ม `sudo` จนใช้ `sudo` ไม่ได้อีก)
   - **ที่ถูกต้อง:** ต้องใช้ `-aG` เสมอ (`sudo usermod -aG devteam alice`)
2. **เพิ่ม User เข้า Group แล้วทดสอบทันทีโดยไม่ Login ใหม่:**
   - รัน `id` ใน Shell เดิมจะยังไม่เห็น Group ใหม่ ต้อง Logout/Login ใหม่ หรือใช้ `newgrp devteam`

---

## 8. Hands-on Lab

👉 ทำแบบฝึกหัดปฏิบัติจริงได้ที่ [[Lab-Group-Management]]

---

## 9. Knowledge Check

1. ความแตกต่างระหว่าง `usermod -G dev alice` กับ `usermod -aG dev alice` คืออะไร?
2. ทำไมหลังรัน `sudo usermod -aG docker alice` แล้ว `alice` ยังรัน `docker` ไม่ได้ทันทีใน Terminal เดิม?

<details>
<summary>คลิกเพื่อดูเฉลย</summary>

1. `-G` อย่างเดียวจะ **ลบ** Supplementary Groups เดิมทั้งหมดแล้วแทนที่ด้วย `dev` ส่วน `-aG` จะ **เพิ่ม** `dev` เข้าไปโดยรักษา Group เดิมไว้
2. เพราะ Process Credentials ของ Shell ปัจจุบันถูกโหลดไว้ตั้งแต่ตอน Login แล้ว ต้อง Logout/Login ใหม่ หรือใช้ `newgrp docker`

</details>
