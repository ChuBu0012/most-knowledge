---
title: Linux Hard Link vs Soft Link (Symbolic Link)
topic: linux
type: concept
status: published
updated: 2026-12-18
aliases:
  - ln -s
  - symlink
  - hard link vs soft link
tags: [linux, filesystem, hard-link, soft-link, symlink, inode]
---

# Hard Link vs Soft Link (Symbolic Link)

## 1. อะไรประหยัดพื้นที่มากกว่ากัน?

**Hard Link ประหยัดพื้นที่มากกว่าเล็กน้อย** เมื่อเทียบเฉพาะพื้นที่ที่ใช้สร้าง Link เพิ่ม เพราะ Hard Link ไม่ต้องสร้าง Inode ใหม่สำหรับไฟล์นั้น ส่วน Soft Link ต้องสร้าง Inode ใหม่และเก็บ Path ของไฟล์ปลายทางไว้

### เปรียบเทียบการใช้พื้นที่ (สมมติไฟล์ต้นฉบับ 100 MB)

- **Hard Link:** `notes.txt` และ `backup.txt` อ้างถึง Inode เดียวกันและข้อมูลจริงชุดเดียว (100 MB)
- **Soft Link:** `shortcut.txt` มี Inode ใหม่ของตัวเอง และเก็บ Path เช่น `notes.txt` (ใช้พื้นที่เพิ่มเล็กน้อยสำหรับ Inode + Path)

| รายการ | Hard Link | Soft Link |
| :--- | :--- | :--- |
| ข้อมูลไฟล์ 100 MB | ไม่เพิ่ม | ไม่เพิ่ม |
| Inode เพิ่ม | ไม่เพิ่ม | เพิ่ม 1 |
| พื้นที่เก็บ Path | ไม่ต้องเก็บ | ต้องเก็บ |
| พื้นที่ที่เพิ่ม | เล็กน้อยสำหรับ Directory Entry | เล็กน้อยสำหรับ Inode และ Path |

> [!TIP]
> ทั้ง Hard Link และ Soft Link ต่างก็ประหยัดพื้นที่เมื่อเทียบกับการ `cp` (Copy) ไฟล์ เช่น ไฟล์ 10 GB ถ้าสร้าง Hard Link 100 ชื่อ จะไม่ใช้พื้นที่ข้อมูลเพิ่ม 1,000 GB เพราะทุกชื่ออ้างถึงข้อมูลชุดเดียวกัน

---

## 2. วิธีตรวจว่าเป็น Link แบบไหน

ตรวจได้จาก **ชนิดไฟล์ (File Type)**, **Inode** และคำสั่ง `ls -li` หรือ `stat`:

```bash
cd ~/filesystem-lab
echo "Hello Linux" > original.txt

ln original.txt hardlink.txt
ln -s original.txt symlink.txt

ls -li
```

ตัวอย่างผลลัพธ์:

```text
12345 -rw-r--r-- 2 most most 12 Dec 16 original.txt
12345 -rw-r--r-- 2 most most 12 Dec 16 hardlink.txt
12346 lrwxrwxrwx 1 most most 12 Dec 16 symlink.txt -> original.txt
```

### จุดสังเกต 3 ข้อ

- **Hard Link:**
  1. Inode เหมือนกับไฟล์ต้นทาง (`12345`)
  2. ไม่มีเครื่องหมาย `l` นำหน้า Permission
  3. Link count เพิ่มขึ้น (ในตัวอย่างเป็น `2`)
- **Symbolic Link (Soft Link):**
  1. Inode ต่างจากไฟล์ต้นทาง (`12346`)
  2. Permission ขึ้นต้นด้วย `l` เช่น `lrwxrwxrwx`
  3. `ls -l` แสดง `->` ตามด้วย Path ปลายทาง

หรือใช้ `stat` เพื่อดู Inode โดยตรง:

```bash
stat original.txt
stat hardlink.txt
stat symlink.txt
```

---

## 3. เปลี่ยนปลายทางของ Link ได้ไหม?

### Hard Link: เปลี่ยนปลายทางโดยตรงไม่ได้
เพราะ Hard Link ไม่ได้เก็บชื่อไฟล์ปลายทางไว้ แต่เป็นชื่ออีกชื่อหนึ่งที่อ้างถึง Inode เดียวกัน หากต้องการให้ชื่อนั้นไปอ้างถึงไฟล์อื่น ต้องลบชื่อเดิมแล้วสร้าง Hard Link ใหม่:

```bash
rm hardlink.txt
ln another.txt hardlink.txt
```

### Symbolic Link: เปลี่ยนปลายทางได้
ใช้ `ln -sfn` เพื่อสร้าง Symlink ใหม่ทับตัวเดิม:

```bash
ln -sfn another.txt symlink.txt
ls -l symlink.txt
# symlink.txt -> another.txt
```

### ผลเมื่อลบไฟล์ต้นทาง
- **Hard Link:** ยังอ่านข้อมูลได้ตามปกติ ตราบใดที่ยังมี Link ชื่ออื่นอ้างถึง Inode นั้นอยู่
- **Symbolic Link:** จะกลายเป็น **Broken Symlink** เพราะ Path ปลายทางที่อ้างถึงไม่มีอยู่แล้ว
