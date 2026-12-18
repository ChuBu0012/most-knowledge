---
title: 01 Umask
topic: linux
type: concept
status: published
updated: 2026-12-18
aliases:
  - Umask
  - Default Permissions
tags: [linux, sysadmin, umask, permissions, ubuntu]
---

# 01. Umask (User File-Creation Mask)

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

**`umask`** (User File-Creation Mask) คือค่าหน้ากาก (Mask) ที่ใช้ **ตัดสิทธิ์ (Permissions)** ออกจากค่าเริ่มต้นสูงสุด (Base Permissions) เมื่อมีการสร้างไฟล์หรือ Directory ใหม่ในระบบ Linux

- **ปัญหาที่แก้ไข:** หากไม่มี `umask` ไฟล์ใหม่ที่สร้างขึ้นอาจมีสิทธิ์เปิดกว้างเกินไป (เช่น ทุกคนเขียนทับได้) `umask` จึงทำหน้าที่กำหนดค่าเริ่มต้นที่ปลอดภัยโดยอัตโนมัติทันทีที่สร้างไฟล์

---

## 2. How It Works

Linux กำหนด **Base Permissions** สูงสุดไว้ดังนี้:
- **File (ไฟล์ทั่วไป):** `666` (`rw-rw-rw-`) — *ระบบไม่อนุญาตให้มีสิทธิ์ Execute (`x`) ตั้งแต่แรกเพื่อความปลอดภัย*
- **Directory (โฟลเดอร์):** `777` (`rwxrwxrwx`) — *ต้องมีสิทธิ์ `x` เพื่อให้เข้าไป (`cd`) ในโฟลเดอร์ได้*

เมื่อสร้างไฟล์หรือ Directory ใหม่ Kernel จะนำ **Base Permissions** มาหักลบ (ในระดับ Bitwise AND NOT: `Base & ~Umask`) กับค่า `umask`:

| ค่า `umask` | File Permission (`666 - umask`) | Directory Permission (`777 - umask`) | ความหมายและการใช้งาน |
| :--- | :--- | :--- | :--- |
| **`022`** | `644` (`rw-r--r--`) | `755` (`rwxr-xr-x`) | ค่ามาตรฐาน: เจ้าของเขียนได้ คนอื่นอ่านได้อย่างเดียว |
| **`002`** | `664` (`rw-rw-r--`) | `775` (`rwxrwxr-x`) | เหมาะกับทีม: เจ้าของและ Group เขียนได้ คนอื่นอ่านอย่างเดียว |
| **`027`** | `640` (`rw-r-----`) | `750` (`rwxr-x---`) | ปลอดภัยสูงขึ้น: คนอื่น (Others) ไม่มีสิทธิ์เข้าถึงเลย |
| **`077`** | `600` (`rw-------`) | `700` (`rwx------`) | ส่วนตัวสูงสุด: เฉพาะเจ้าของเท่านั้นที่เข้าถึงได้ |

> [!IMPORTANT] ข้อควรจำระดับ Bitwise
> การคำนวณจริงใช้ Bitwise (`Base & ~Umask`) ไม่ใช่การลบเลขฐานสิบตรงๆ เช่น ถ้าไฟล์มี Base `666` และ `umask` เป็น `027` ผลลัพธ์สำหรับ Others คือ `6 & ~7 = 0` (ไม่ได้ติดลบ) จึงได้ `640`

---

## 3. Important Terms

- **Base Permissions:** สิทธิ์ตั้งต้นสูงสุดก่อนถูก `umask` ตัดทอน (`666` สำหรับไฟล์, `777` สำหรับ Directory)
- **Octal Notation:** การเขียนสิทธิ์และ `umask` ด้วยเลขฐานแปด 3-4 หลัก (เช่น `022`, `0022`)
- **Symbolic Notation:** การเขียนสิทธิ์ด้วยตัวอักษร `r`, `w`, `x` (เช่น `u=rwx,g=rx,o=rx`)
- **Shell Built-in:** คำสั่งที่ฝังอยู่ในตัว Shell เอง (เช่น `umask`) ไม่ใช่โปรแกรมแยกใน `/usr/bin`

---

## 4. Commands

| คำสั่ง | ประเภท | หน้าที่ |
| :--- | :--- | :--- |
| `umask` | Read-only | แสดงค่า `umask` ปัจจุบันในรูปแบบตัวเลข (Octal) |
| `umask -S` | Read-only | แสดงสิทธิ์ที่จะ **ได้รับ** (Symbolic) สำหรับ Directory ใหม่ |
| `umask <mode>` | Mutating (Session) | เปลี่ยนค่า `umask` ชั่วคราวเฉพาะ Shell Session ปัจจุบัน |

---

## 5. Examples

### ตรวจสอบค่า `umask` ปัจจุบัน (Read-only)
```bash
umask
```
**Expected Output (ตัวอย่างบน Ubuntu):**
```text
0022
```

```bash
umask -S
```
**Expected Output:**
```text
u=rwx,g=rx,o=rx
```

### เปลี่ยน `umask` ชั่วคราวและทดสอบสร้างไฟล์ (Mutating)
```bash
umask 077
touch secret.txt
mkdir secret_dir
ls -ld secret.txt secret_dir
```
**Expected Output:**
```text
drwx------ 2 user user 4096 Dec 16 00:40 secret_dir
-rw------- 1 user user    0 Dec 16 00:40 secret.txt
```
*หมายเหตุ: เมื่อปิด Terminal หรือเปิด Shell ใหม่ ค่า `umask` จะกลับไปเป็นค่าเริ่มต้นจากไฟล์ Config*

---

## 6. Configuration Files

- **`~/.bashrc`**: ไฟล์ตั้งค่าของ Interactive Non-login Shell (เช่น เปิด Terminal ใหม่) หากต้องการเปลี่ยน `umask` ถาวรสำหรับ User คนนั้น ให้เพิ่ม `umask 027` ที่ท้ายไฟล์นี้
- **`/etc/profile` หรือ `/etc/login.defs`**: ค่า `umask` เริ่มต้นระดับระบบ (System-wide)
- **Systemd Service Unit (`/etc/systemd/system/<service>.service`)**:
  - Service ที่รันผ่าน `systemd` ไม่ได้อ่าน `~/.bashrc`
  - หากต้องการกำหนด `umask` ให้ Service ต้องใส่ `UMask=0027` ภายใต้ส่วน `[Service]` แล้วรัน `sudo systemctl daemon-reload`

---

## 7. Common Mistakes

1. **เข้าใจผิดว่า `umask` เปลี่ยนสิทธิ์ไฟล์ที่มีอยู่แล้ว:**
   - `umask` มีผล **เฉพาะไฟล์และ Directory ที่สร้างขึ้นใหม่ในอนาคต** เท่านั้น ไม่ย้อนหลังไปแก้ไฟล์เก่า (ต้องใช้ `chmod` แทน)
2. **ตั้ง `umask` ใน `.bashrc` แต่ Service (systemd) ไม่เปลี่ยนตาม:**
   - Process ที่รันเป็น Daemon ผ่าน `systemd` ใช้ค่า `UMask=` ใน Unit File ของตัวเอง ไม่ได้ใช้ค่าจาก Shell ของ User
3. **ใช้เลข `umask` เป็น `755` แทนที่จะเป็น `022`:**
   - `umask` คือค่าที่ **หักออก** ไม่ใช่ค่าที่ **ต้องการให้เป็น** (ถ้าตั้ง `umask 755` ไฟล์ใหม่จะถูกตัดสิทธิ์เจ้าของจนเหลือ `022` คือ `----w--w-`!)

---

## 8. Hands-on Lab

👉 ทำแบบฝึกหัดปฏิบัติจริงได้ที่ [[Lab-Umask]]

---

## 9. Knowledge Check

1. หาก `umask` คือ `027` ไฟล์ใหม่และ Directory ใหม่ที่สร้างขึ้นจะมีสิทธิ์เป็นเท่าใด?
2. ทำไมไฟล์ที่สร้างใหม่ด้วย `touch` จึงไม่มีสิทธิ์ `x` แม้ `umask` จะเป็น `000`?
3. ถ้าต้องการให้ Web Service ที่รันด้วย `systemd` สร้างไฟล์โดยมี `umask` เป็น `0027` ต้องแก้ที่ไฟล์ใด?

<details>
<summary>คลิกเพื่อดูเฉลย</summary>

1. ไฟล์ใหม่จะได้ `640` (`rw-r-----`) และ Directory ใหม่จะได้ `750` (`rwxr-x---`)
2. เพราะ Base Permission ของไฟล์คือ `666` (`rw-rw-rw-`) ระบบไม่ได้ให้สิทธิ์ `x` ตั้งแต่ต้น
3. ต้องกำหนด `UMask=0027` ในส่วน `[Service]` ของไฟล์ `.service` ของ Service นั้นๆ (ไม่ใช่ `.bashrc`)

</details>
