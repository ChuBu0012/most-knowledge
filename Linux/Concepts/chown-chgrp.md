---
title: chown chgrp
topic: linux
type: concept
status: published
updated: 2026-12-18
aliases:
  - Linux File Ownership
  - chown
  - chgrp
  - เปลี่ยนเจ้าของไฟล์ linux
tags: [linux, permissions, ownership, chown, chgrp, cli, security]
---

# Linux File Ownership: `chown` & `chgrp`

ในระบบปฏิบัติการ Linux ทุกไฟล์และ Directory จะมี **เจ้าของ (Ownership)** กำกับอยู่เสมอ ซึ่งทำงานควบคู่กับ **[[Linux-chmod-Permissions]]** เพื่อควบคุมว่าใครสามารถอ่าน เขียน หรือรันไฟล์นั้นได้

---

## 1. Ownership Fundamentals

### User Owner และ Group Owner
Linux แบ่งความเป็นเจ้าของของไฟล์และ Directory ออกเป็น 2 ระดับ:
1. **User Owner (เจ้าของระดับผู้ใช้):** ผู้ใช้ที่เป็นเจ้าของไฟล์โดยตรง โดยปกติคือผู้ที่สร้างไฟล์นั้นขึ้นมา
2. **Group Owner (เจ้าของระดับกลุ่ม):** กลุ่มผู้ใช้ที่เป็นเจ้าของไฟล์ ทำให้ผู้ใช้หลายคนที่เป็นสมาชิกของกลุ่มเดียวกันสามารถใช้สิทธิ์ระดับ Group ร่วมกันได้

### ความสัมพันธ์ระหว่าง User, Group และ Primary Group
- **User:** บัญชีผู้ใช้ในระบบ (เช่น `alice`, `bob`, `www-data`)
- **Primary Group:** กลุ่มหลักประจำตัวของผู้ใช้ เมื่อผู้ใช้สร้างไฟล์ใหม่ ระบบจะกำหนดให้ **User Owner** เป็นผู้ใช้นั้น และ **Group Owner** เป็น **Primary Group** ของผู้ใช้นั้นโดยอัตโนมัติ
- **Supplementary (Secondary) Groups:** กลุ่มเสริมที่ผู้ใช้สามารถเป็นสมาชิกเพิ่มเติมได้ เพื่อใช้เข้าถึงไฟล์หรือ Directory ที่แชร์ร่วมกันในทีม

### วิธีตรวจสอบ Ownership
สามารถตรวจสอบเจ้าของไฟล์และ Directory ได้ด้วยคำสั่ง `ls -l` และ `stat`

#### 1) ใช้ `ls -l`
```bash
ls -l report.txt
```
**Expected Output (ตัวอย่าง):**
```text
-rw-r--r-- 1 alice developers 1024 Dec 16 09:00 report.txt
```
**คำอธิบาย:**
- คอลัมน์ที่ 3 (`alice`) คือ **User Owner**
- คอลัมน์ที่ 4 (`developers`) คือ **Group Owner**

#### 2) ใช้ `stat`
```bash
stat report.txt
```
**Expected Output (ตัวอย่าง):**
```text
  File: report.txt
  Size: 1024      	Blocks: 8          IO Block: 4096   regular file
Device: 8,1	Inode: 123456      Links: 1
Access: (0644/-rw-r--r--)  Uid: ( 1000/   alice)   Gid: ( 1001/developers)
...
```
**คำอธิบาย:**
- `Uid: ( 1000/   alice)` แสดง User ID และชื่อ User Owner
- `Gid: ( 1001/developers)` แสดง Group ID และชื่อ Group Owner

---

## 2. `chown` (Change Owner)

`chown` ย่อมาจาก **Change Owner** ใช้สำหรับเปลี่ยน **User Owner** และ/หรือ **Group Owner** ของไฟล์และ Directory

### Syntax
```bash
chown [OPTIONS] [USER][:GROUP] FILE...
```

### กรณีการใช้งานหลัก

> [!NOTE] เงื่อนไขเบื้องต้น
> ในตัวอย่างต่อไปนี้ สมมติว่ามี User (`alice`, `bob`) และ Group (`developers`, `marketing`) อยู่ในระบบจริง (สามารถตรวจสอบได้ด้วยคำสั่ง `id <username>` หรือ `getent group <groupname>`)

#### 1) เปลี่ยนเฉพาะ User Owner
```bash
sudo chown bob report.txt
```
- **ผลลัพธ์:** เปลี่ยน User Owner ของ `report.txt` เป็น `bob` โดย Group Owner ยังคงเป็นค่าเดิม

#### 2) เปลี่ยน User Owner และ Group Owner พร้อมกัน (`user:group`)
```bash
sudo chown bob:developers report.txt
```
- **ผลลัพธ์:** เปลี่ยน User Owner เป็น `bob` และเปลี่ยน Group Owner เป็น `developers` ในคำสั่งเดียว

#### 3) เปลี่ยนเฉพาะ Group Owner ด้วย `:group`
```bash
sudo chown :marketing report.txt
```
- **ผลลัพธ์:** เปลี่ยนเฉพาะ Group Owner เป็น `marketing` โดยไม่แตะต้อง User Owner (สังเกตเครื่องหมาย `:` นำหน้าชื่อ Group)

### การใช้ `sudo` และเหตุผลด้าน Permission
- **ต้องใช้ `sudo` เมื่อเปลี่ยน User Owner:** ผู้ใช้ทั่วไป (Regular User) **ไม่สามารถ** โอนความเป็นเจ้าของไฟล์ของตนเองไปให้ User อื่นได้ (เช่น `chown bob file.txt` จะติด `Operation not permitted`)
- **เหตุผลด้าน Security:** เพื่อป้องกันไม่ให้ผู้ใช้ทั่วไปนำไฟล์อันตรายหรือไฟล์ที่ตั้งค่าสิทธิ์พิเศษ (เช่น SUID) ไปโอนให้ User อื่นหรือ `root` รวมถึงป้องกันการหลีกเลี่ยงระบบ Disk Quota ของผู้ใช้

---

## 3. `chgrp` (Change Group)

`chgrp` ย่อมาจาก **Change Group** ใช้สำหรับเปลี่ยน **Group Owner** ของไฟล์และ Directory โดยเฉพาะ

### Syntax
```bash
chgrp [OPTIONS] GROUP FILE...
```

### เปลี่ยน Group Owner
```bash
chgrp developers report.txt
```
- **ผลลัพธ์:** เปลี่ยน Group Owner ของ `report.txt` เป็น `developers`

### เงื่อนไขที่ User ทั่วไปสามารถใช้ได้โดยไม่ต้อง `sudo`
ผู้ใช้ทั่วไปสามารถรัน `chgrp` ได้ **โดยไม่ต้องใช้ `sudo`** เมื่อเข้าเงื่อนไขครบทั้ง 2 ข้อ:
1. ผู้ใช้นั้นเป็น **User Owner** ของไฟล์หรือ Directory นั้น
2. ผู้ใช้นั้นเป็น **สมาชิก (Member)** ของ Group ปลายทางที่ต้องการเปลี่ยนไป

หากขาดข้อใดข้อหนึ่ง ระบบจะปฏิเสธด้วยข้อความ `Operation not permitted` และจำเป็นต้องใช้ `sudo chgrp` แทน

---

## 4. Recursive Ownership (`-R`)

เมื่อทำงานกับ Directory ที่มีไฟล์และ Directory ย่อยอยู่ภายใน การใช้ Option `-R` (`--recursive`) จะทำให้คำสั่งมีผลครอบคลุมทั้งโครงสร้าง

### ความแตกต่างระหว่างเปลี่ยนเฉพาะ Directory กับเปลี่ยนเนื้อหาทั้งหมด
- **ไม่ใส่ `-R`:** เปลี่ยน Ownership เฉพาะตัว Directory นั้นเท่านั้น ไฟล์และโฟลเดอร์ย่อยข้างในยังคงเป็นเจ้าของเดิม
- **ใส่ `-R`:** เปลี่ยน Ownership ของตัว Directory รวมถึงไฟล์และ Directory ย่อยทั้งหมดที่อยู่ภายใน

```bash
sudo chown -R bob:developers /var/www/project
```

> [!WARNING] ข้อควรระวังเมื่อใช้ Recursive (`-R`)
> 1. **ห้ามรันกับ Path ระดับระบบโดยไม่ระวัง:** การรัน `sudo chown -R user:group /` หรือ `/etc` หรือ `/usr` อาจทำให้ระบบปฏิบัติการพังทันที เพราะไฟล์ระบบต้องการเจ้าของเป็น `root` หรือ Service User เฉพาะ
> 2. **ระวัง Symlink (Symbolic Links):** โดยค่าเริ่มต้น `chown -R` จะไม่ตามเข้าไปเปลี่ยนเป้าหมายของ Symlink แต่ควรตรวจสอบโครงสร้างด้วย `ls -la` ก่อนเสมอ
> 3. **ตรวจสอบ Path ให้ชัวร์:** หลีกเลี่ยงการใช้ Wildcard ที่อาจขยายความหมายผิดพลาด เช่น `.*` (ซึ่งรวมถึง `..` ที่หมายถึง Directory แม่)

---

## 5. Practical Examples

> [!INFO] ข้อกำหนดของตัวอย่าง
> ตัวอย่างด้านล่างอ้างอิงสถานการณ์จำลองที่มี User `alice`, `bob` และ Group `developers` อยู่ในระบบแล้ว

### ตัวอย่างที่ 1: เปลี่ยน Ownership และตรวจสอบผลด้วย `ls -l` และ `stat`

**สถานะเริ่มต้น:**
```bash
ls -l app.py
```
**Expected Output:**
```text
-rw-r--r-- 1 alice alice 512 Dec 16 09:10 app.py
```

**เปลี่ยน User Owner เป็น `bob` และ Group Owner เป็น `developers` (ต้องใช้ `sudo`):**
```bash
sudo chown bob:developers app.py
```

**ตรวจสอบผลลัพธ์หลังเปลี่ยน:**
```bash
ls -l app.py
```
**Expected Output:**
```text
-rw-r--r-- 1 bob developers 512 Dec 16 09:10 app.py
```

```bash
stat app.py
```
**Expected Output:**
```text
  File: app.py
  Size: 512       	Blocks: 8          IO Block: 4096   regular file
Device: 8,1	Inode: 234567      Links: 1
Access: (0644/-rw-r--r--)  Uid: ( 1002/     bob)   Gid: ( 1001/developers)
...
```
**คำอธิบาย:** `Uid` เปลี่ยนเป็น `bob` และ `Gid` เปลี่ยนเป็น `developers` เรียบร้อยแล้ว

---

### ตัวอย่างที่ 2: การจัดการ Shared Directory สำหรับทีม Developer

ต้องการสร้างโฟลเดอร์ `/srv/shared-code` ให้ทีม `developers` ใช้งานร่วมกัน

1. สร้าง Directory และตั้ง Group Owner เป็น `developers` แบบ Recursive:
```bash
sudo mkdir -p /srv/shared-code
sudo chgrp -R developers /srv/shared-code
```
2. กำหนดสิทธิ์ให้ Group อ่าน/เขียน/เข้าถึงได้ (ใช้ `chmod` ร่วมด้วย):
```bash
sudo chmod 775 /srv/shared-code
```
3. ตรวจสอบผล:
```bash
ls -ld /srv/shared-code
```
**Expected Output:**
```text
drwxrwxr-x 2 root developers 4096 Dec 16 09:15 /srv/shared-code
```
**คำอธิบาย:** ใช้ `ls -ld` เพื่อดูข้อมูลของตัว Directory เอง (ไม่ดูข้างใน) จะเห็นว่า Group Owner เป็น `developers` และสมาชิกในกลุ่มสามารถเขียนไฟล์ลงใน Directory นี้ได้

---

### ตัวอย่างที่ 3: การคืนค่า Ownership หลังการทดลอง

เมื่อทดลองเปลี่ยนเจ้าของไฟล์ `app.py` เสร็จแล้ว ต้องการคืนค่ากลับให้ `alice:alice`:
```bash
sudo chown alice:alice app.py
ls -l app.py
```
**Expected Output:**
```text
-rw-r--r-- 1 alice alice 512 Dec 16 09:10 app.py
```

---

## 6. Relationship with `[[Linux-chmod-Permissions|chmod]]`

### เปรียบเทียบหน้าที่ของ `chown`, `chgrp`, `chmod`

| คำสั่ง | หน้าที่หลัก | สิ่งที่เปลี่ยนแปลง |
| :--- | :--- | :--- |
| **`chown`** | เปลี่ยนเจ้าของไฟล์ | User Owner และ/หรือ Group Owner |
| **`chgrp`** | เปลี่ยนกลุ่มเจ้าของไฟล์ | Group Owner เท่านั้น |
| **`[[Linux-chmod-Permissions|chmod]]`** | เปลี่ยนสิทธิ์การเข้าถึง | Read (`r`), Write (`w`), Execute (`x`) |

### Ownership และ Permission เป็นคนละส่วนกัน
- **Ownership** ตอบคำถามว่า **"ใครเป็นเจ้าของ"** (Who owns the file?)
- **[[Linux-chmod-Permissions|Permission]]** ตอบคำถามว่า **"เจ้าของ, กลุ่ม และคนอื่น ทำอะไรกับไฟล์ได้บ้าง"** (What can they do?)

### ตัวอย่าง: เปลี่ยน Owner แล้ว Permission ไม่เปลี่ยนตามโดยอัตโนมัติ

**ก่อนเปลี่ยน Owner:**
```bash
ls -l secret.key
```
**Expected Output:**
```text
-rw------- 1 alice alice 256 Dec 16 09:20 secret.key
```
ไฟล์ `secret.key` มี Permission `-rw-------` (`600`) คือ User Owner อ่าน/เขียนได้เท่านั้น

**เปลี่ยน User Owner เป็น `bob`:**
```bash
sudo chown bob secret.key
ls -l secret.key
```
**Expected Output:**
```text
-rw------- 1 bob alice 256 Dec 16 09:20 secret.key
```
**คำอธิบาย:**
- Permission ยังคงเป็น `-rw-------` (`600`) เหมือนเดิม ไม่ได้เปลี่ยนตาม User
- แต่ผลกระทบคือ ตอนนี้ `bob` (User Owner คนใหม่) จะเป็นคนเดียวที่อ่านและเขียนไฟล์นี้ได้ ส่วน `alice` จะถูกปฏิเสธการเข้าถึงทันที

---

## Related Topics
- [[Linux-chmod-Permissions|chmod]]
- [[Linux-chmod-Permissions]]
