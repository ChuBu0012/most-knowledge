---
title: 02 User Management
topic: linux
type: concept
status: published
updated: 2026-12-18
aliases:
  - User Management
  - useradd
  - usermod
  - userdel
tags: [linux, sysadmin, user-management, passwd, shadow, ubuntu]
---

# 02. User Management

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

Linux เป็นระบบ **Multi-user** ที่แยกตัวตนของผู้ใช้และ Process ออกจากกันอย่างเด็ดขาด เพื่อควบคุมว่าใครสามารถเข้าถึงไฟล์ รันโปรแกรม หรือจัดการระบบได้บ้าง

---

## 2. How It Works

### UID และ GID
เบื้องหลังการทำงาน Kernel ไม่ได้รู้จักชื่อ User (`alice`) หรือชื่อ Group (`developers`) แต่รู้จักเป็นตัวเลข:
- **UID (User ID):** ตัวเลขระบุตัวตนของ User
  - `0`: `root` (Superuser มีสิทธิ์สูงสุดในระบบ)
  - `1 - 999`: **System Users** (ใช้สำหรับรัน Service/Daemon เช่น `www-data`, `systemd-network` มักไม่มีสิทธิ์ Login)
  - `1000+`: **Regular Users** (ผู้ใช้ทั่วไปบน Ubuntu Server)
- **GID (Group ID):** ตัวเลขระบุตัวตนของ Primary Group

### Password Hash และ Salt
- Linux ไม่เก็บรหัสผ่านเป็น Plaintext แต่เก็บเป็น **Cryptographic Hash** (เช่น `$y$` คือ yescrypt บน Ubuntu สมัยใหม่ หรือ `$6$` คือ SHA-512)
- **Salt:** ค่าสุ่มที่นำมาผสมกับรหัสผ่านก่อน Hash เพื่อป้องกัน Rainbow Table Attack และทำให้รหัสผ่านที่เหมือนกันของ 2 User มีค่า Hash ต่างกัน

---

## 3. Important Terms

- **Regular User:** ผู้ใช้ทั่วไปที่มีสิทธิ์จำกัด (UID >= 1000 บน Ubuntu)
- **System User:** บัญชีสำหรับ Service/Daemon ที่ไม่ใช้ Login แบบ Interactive
- **Home Directory:** โฟลเดอร์ส่วนตัวของผู้ใช้ (เช่น `/home/alice`)
- **Mail Spool:** ไฟล์รับจดหมายภายในระบบของผู้ใช้ (เช่น `/var/mail/alice`)
- **Login Shell:** โปรแกรม Shell ที่เปิดให้ User หลัง Login (เช่น `/bin/bash`, `/usr/sbin/nologin`)

---

## 4. Commands

| คำสั่ง | ประเภท | ต้องใช้ `sudo`? | หน้าที่และ Options สำคัญ |
| :--- | :--- | :--- | :--- |
| `id <user>` | Read-only | ไม่ต้อง | แสดง UID, GID และ Groups ของ User |
| `getent passwd <user>` | Read-only | ไม่ต้อง | ดึงข้อมูล User จาก `/etc/passwd` (หรือระบบ Directory อื่น) |
| `sudo useradd -m -s /bin/bash <user>` | Mutating | **ต้องใช้** | สร้าง User ใหม่ (`-m` สร้าง Home Directory, `-s` กำหนด Shell) |
| `sudo passwd <user>` | Mutating | **ต้องใช้** (ถ้าแก้ของคนอื่น) | ตั้งหรือเปลี่ยนรหัสผ่านให้ User |
| `sudo usermod -d /new/home -m <user>` | Mutating | **ต้องใช้** | เปลี่ยน Path ของ Home Directory (`-d`) และย้ายไฟล์เดิมตามไปด้วย (`-m`) |
| `sudo userdel -r <user>` | Mutating | **ต้องใช้** | ลบ User (`-r` ลบ Home Directory และ Mail Spool ด้วย) |

> [!WARNING] ข้อควรระวังของ `useradd` vs `adduser`
> บน Ubuntu คำสั่ง `useradd` เป็น Low-level binary หากไม่ใส่ `-m` จะ **ไม่สร้าง Home Directory** และอาจได้ Shell เป็น `/bin/sh` (ต่างจาก `adduser` ที่เป็น Interactive script)

---

## 5. Examples

### สร้าง User ใหม่พร้อม Home Directory และตั้งรหัสผ่าน (Mutating)
```bash
sudo useradd -m -s /bin/bash devuser
sudo passwd devuser
```
**Expected Output:**
```text
New password: 
Retype new password: 
passwd: password updated successfully
```

### ตรวจสอบข้อมูล User (Read-only)
```bash
id devuser
```
**Expected Output (ตัวอย่าง):**
```text
uid=1001(devuser) gid=1001(devuser) groups=1001(devuser)
```

### ย้าย Home Directory ของ User (Mutating)
```bash
sudo usermod -d /srv/homes/devuser -m devuser
```
- **ผลกระทบ:** อัปเดต Path ใน `/etc/passwd` และย้ายไฟล์ทั้งหมดจาก `/home/devuser` ไปยัง `/srv/homes/devuser`

### ลบ User พร้อม Home Directory และ Mail Spool (Mutating)
```bash
sudo userdel -r devuser
```
> [!CAUTION] อันตรายของ `userdel -r`
> คำสั่งนี้ลบข้อมูลใน Home Directory และ Mail Spool ถาวร ควรสำรองข้อมูลสำคัญก่อนรันทุกครั้ง

---

## 6. Configuration Files

### 1) `/etc/passwd` (Read-only สำหรับผู้ใช้ทั่วไป)
เก็บข้อมูลพื้นฐานของ User 7 ช่อง คั่นด้วย `:`
```text
devuser:x:1001:1001:Developer User:/home/devuser:/bin/bash
```
1. Username (`devuser`)
2. Password placeholder (`x` หมายถึงรหัสผ่านถูกย้ายไปเก็บใน `/etc/shadow`)
3. UID (`1001`)
4. Primary GID (`1001`)
5. GECOS / Comment (`Developer User`)
6. Home Directory (`/home/devuser`)
7. Login Shell (`/bin/bash`)

### 2) `/etc/shadow` (อ่านได้เฉพาะ `root` / `shadow` group)
เก็บรหัสผ่านที่ Hash แล้วและนโยบายรหัสผ่าน
```text
devuser:$y$j9T$...:19700:0:99999:7:::
```
- ช่องที่ 2 คือ Password Hash (หากเป็น `!` หรือ `*` หมายถึงบัญชีถูกล็อกหรือไม่มีรหัสผ่าน)

---

## 7. Common Mistakes

1. **ลืมใส่ `-m` ตอนใช้ `useradd`:**
   - User ถูกสร้างจริง แต่ไม่มี `/home/<user>` ทำให้ Login แล้วไม่มีโฟลเดอร์ส่วนตัว
2. **ใช้ `usermod -d` โดยลืมใส่ `-m`:**
   - ระบบเปลี่ยน Path ใน `/etc/passwd` แต่ **ไม่ได้ย้ายไฟล์** จาก Home เก่าไป Home ใหม่ ทำให้ User เข้าไปเจอโฟลเดอร์ว่างหรือ Error
3. **พยายามดู `/etc/shadow` โดยไม่ใช้ `sudo`:**
   - จะเจอ `Permission denied` ซึ่งเป็นพฤติกรรมปกติเพื่อป้องกันไม่ให้ User ทั่วไปนำ Hash ไป Crack

---

## 8. Hands-on Lab

👉 ทำแบบฝึกหัดปฏิบัติจริงได้ที่ [[Lab-User-Management]]

---

## 9. Knowledge Check

1. ทำไมรหัสผ่านจึงไม่ถูกเก็บไว้ใน `/etc/passwd` แต่ย้ายไปเก็บใน `/etc/shadow`?
2. หากต้องการย้าย Home Directory ของ `alice` ไปที่ `/data/alice` พร้อมย้ายไฟล์เดิมไปด้วย ต้องใช้ Option ใดของ `usermod`?
3. ความแตกต่างระหว่าง `userdel alice` และ `userdel -r alice` คืออะไร?

<details>
<summary>คลิกเพื่อดูเฉลย</summary>

1. เพราะ `/etc/passwd` ต้องเปิดให้ User ทุกคนอ่านได้ (World-readable) เพื่อให้โปรแกรมต่างๆ แปลง UID เป็นชื่อได้ จึงต้องแยกรหัสผ่าน Hash ไปเก็บใน `/etc/shadow` ที่อ่านได้เฉพาะ `root`
2. ต้องใช้ `sudo usermod -d /data/alice -m alice` (ต้องมีทั้ง `-d` และ `-m`)
3. `userdel alice` ลบเฉพาะบัญชี User แต่ทิ้ง Home Directory และ Mail Spool ไว้ ส่วน `userdel -r alice` จะลบทั้งบัญชี, Home Directory และ Mail Spool

</details>
