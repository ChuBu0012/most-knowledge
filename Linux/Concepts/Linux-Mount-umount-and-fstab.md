---
title: Linux Mount, umount และ /etc/fstab
topic: linux
type: concept
status: published
updated: 2026-12-18
aliases:
  - mount
  - umount
  - fstab
tags: [linux, filesystem, mount, umount, fstab, storage]
---

# Linux Mount, `umount` และ `/etc/fstab`

## 1. การ Unmount Filesystem (`umount`)

ใช้คำสั่ง `umount` (สังเกตว่าไม่มีตัว `n` หลัง `u`):

```bash
sudo umount /mnt/lab-storage
```

ตรวจสอบสถานะหลัง Unmount:

```bash
findmnt /mnt/lab-storage
```

ถ้าไม่มีผลลัพธ์ แปลว่า Mount Point นี้ไม่ได้ Mount อยู่แล้ว

### ทำไมบางครั้ง Unmount ไม่ได้? (`target is busy`)

ตัวอย่าง Error:

```text
umount: /mnt/lab-storage: target is busy.
```

หมายความว่ามี Process กำลังใช้งาน Mount Point นี้อยู่ เช่น:
- Shell กำลังทำงานอยู่ภายใน Directory นั้น (`cd` ค้างอยู่)
- มีโปรแกรมเปิดไฟล์อยู่
- มี Process กำลังอ่านหรือเขียนข้อมูล

**วิธีตรวจสอบ Process ที่ใช้งานอยู่:**

```bash
sudo fuser -vm /mnt/lab-storage
# หรือ
sudo lsof +f -- /mnt/lab-storage
```

**วิธีแก้ไข:** ออกจาก Directory นั้น หรือปิดโปรแกรมที่กำลังใช้งาน แล้วลอง `umount` ใหม่

> [!WARNING]
> อย่าใช้ Force Unmount โดยไม่เข้าใจว่า Process ใดกำลังใช้งานอยู่ เพราะอาจกระทบโปรแกรมและข้อมูลที่กำลังทำงาน

---

## 2. `/etc/fstab` (Filesystem Table)

### ทำไมต้องมี `/etc/fstab`?

หากมี Disk สำหรับเก็บข้อมูลแยกต่างหาก การรัน `sudo mount /dev/sdb1 /mnt/data` ทุกครั้งหลัง Server Restart จะไม่สะดวก Linux จึงมีไฟล์ `/etc/fstab` สำหรับกำหนดว่า Filesystem ใดควรถูก Mount ที่ตำแหน่งไหน และใช้ Option อะไรโดยอัตโนมัติ

ดูเนื้อหาไฟล์:

```bash
cat /etc/fstab
```

ตัวอย่างรูปแบบ:

```text
# <file system>  <mount point>  <type>  <options>  <dump>  <pass>
UUID=xxxx-xxxx   /data          ext4    defaults   0       2
```

### 6 Fields ของ `/etc/fstab`

| Field | ตัวอย่าง | ความหมาย |
| :--- | :--- | :--- |
| 1. Device | `UUID=xxxx` | อุปกรณ์หรือ Filesystem ที่ต้องการ Mount |
| 2. Mount Point | `/data` | ตำแหน่งที่จะ Mount |
| 3. Filesystem | `ext4` | ประเภท Filesystem |
| 4. Options | `defaults` | ตัวเลือกการ Mount |
| 5. Dump | `0` | ใช้กับระบบสำรองข้อมูลแบบ `dump` |
| 6. Pass | `2` | ลำดับการตรวจสอบ Filesystem ด้วย `fsck` ตอน Boot |

#### Field 1: Device
ระบุได้หลายรูปแบบ เช่น `/dev/sdb1`, `UUID=xxxx-xxxx`, `LABEL=DATA`
- **แนะนำให้ใช้ `UUID`** มากกว่า `/dev/sdb1` สำหรับการตั้งค่าถาวร เพราะชื่ออุปกรณ์ `/dev/sdX` อาจเปลี่ยนลำดับได้ตามสภาพแวดล้อม
- ตรวจสอบ UUID ด้วยคำสั่ง:

```bash
sudo blkid
# ตัวอย่างผลลัพธ์: /dev/sdb1: UUID="1234-abcd" TYPE="ext4"
```

#### Field 2: Mount Point
ตำแหน่งที่ต้องการเชื่อม Filesystem เข้ากับ Directory Tree (เช่น `/data`, `/mnt/storage`, `/home`) โดย Mount Point ควรเป็น Directory ที่มีอยู่แล้วก่อน Mount

> [!NOTE]
> หาก Mount ทับ Directory ที่มีไฟล์อยู่ ไฟล์เดิมจะถูกซ่อนชั่วคราวระหว่างที่ Mount อยู่ ไม่ได้ถูกลบ แต่จะมองไม่เห็นผ่านตำแหน่งนั้นจนกว่าจะ Unmount

#### Field 3: Filesystem Type
ชนิดของ Filesystem เช่น `ext4`, `xfs`, `btrfs`, `vfat`, `ntfs`, `tmpfs`

#### Field 4: Mount Options

| Option | ความหมาย |
| :--- | :--- |
| `defaults` | ใช้ค่าเริ่มต้นของระบบ |
| `ro` | Read Only |
| `rw` | Read and Write |
| `noexec` | ไม่อนุญาตให้ Execute ไฟล์บน Filesystem นี้ |
| `nosuid` | ไม่ให้ SUID/SGID มีผลตามปกติบน Filesystem นี้ |
| `nodev` | ไม่ให้ Device Files บน Filesystem นี้ถูกใช้เป็น Device |
| `nofail` | ไม่ให้การไม่มีอุปกรณ์นั้นทำให้ Boot ล้มเหลวในหลายกรณี |
| `noauto` | ไม่ Mount อัตโนมัติเมื่อประมวลผล `fstab` ตอน Boot |

ตัวอย่าง `defaults,nofail` หมายถึงใช้ค่าเริ่มต้นพร้อมตั้งค่าไม่ให้การ Mount อุปกรณ์ที่ไม่มีอยู่กลายเป็นปัญหาร้ายแรงในขั้นตอน Boot

#### Field 5: Dump
โดยทั่วไปใช้ค่า `0` หมายถึงไม่ให้โปรแกรม `dump` พิจารณา Filesystem นี้สำหรับการ Backup

#### Field 6: Pass
กำหนดลำดับการตรวจสอบ Filesystem ด้วย `fsck` ในช่วง Boot:

| ค่า | ความหมาย |
| :--- | :--- |
| `0` | ไม่ตรวจสอบด้วยกลไกนี้ |
| `1` | ตรวจสอบ Root Filesystem (`/`) |
| `2` | ตรวจสอบ Filesystem อื่นหลัง Root |

---

## 3. Lab ทดลองทำงานกับ `/etc/fstab` โดยใช้ `tmpfs`

ทดลอง Mount อัตโนมัติโดยไม่ต้อง Format Disk จริง:

1. ตรวจสอบและ Unmount Lab เดิม (ถ้ายัง Mount อยู่):
   ```bash
   findmnt /mnt/lab-storage
   sudo umount /mnt/lab-storage
   ```
2. สำรองไฟล์ `/etc/fstab` ก่อนแก้ไขเสมอ:
   ```bash
   sudo cp /etc/fstab /etc/fstab.bak
   ```
3. เปิดไฟล์และเพิ่มบรรทัดนี้ไว้ท้ายไฟล์:
   ```bash
   sudoedit /etc/fstab
   ```
   ```text
   tmpfs /mnt/lab-storage tmpfs rw,nosuid,nodev,noexec,size=64M 0 0
   ```
   - `tmpfs`: Filesystem แบบ Memory-backed
   - `rw,nosuid,nodev,noexec`: อ่าน/เขียนได้ และลดความเสี่ยงจากการใช้งานไฟล์ในพื้นที่นี้
   - `size=64M`: จำกัดขนาดไว้ 64 MB
   - `0 0`: ไม่ใช้ `dump` และไม่ตรวจด้วย `fsck`
4. ตรวจสอบ Syntax และทดลอง Mount ทุก Entry ใน `fstab`:
   ```bash
   sudo findmnt --verify --verbose
   sudo mount -a
   findmnt /mnt/lab-storage
   ```
5. **เมื่อต้องการยกเลิก Lab:**
   - ลบบรรทัด `tmpfs` ที่เพิ่มเข้าไปใน `/etc/fstab`
   - Unmount: `sudo umount /mnt/lab-storage`
   - ตรวจสอบ Syntax อีกครั้ง: `sudo findmnt --verify --verbose`

> [!CAUTION]
> `/etc/fstab` เป็น Configuration สำคัญของระบบ หากเขียนผิดอาจทำให้เกิดปัญหาระหว่าง Boot ได้ ควรสำรองไฟล์ก่อนแก้ไข และอย่าเพิ่ม UUID ของ Disk จริงโดยไม่ตรวจสอบให้แน่ใจก่อน

---

## 4. สรุปภาพรวมการจัดเก็บไฟล์ใน Linux

```text
Disk
 └── Partition (/dev/sdb1)
      └── Filesystem (ext4 / XFS / Btrfs)
           ├── Inode และ Data Blocks (Metadata และข้อมูลไฟล์)
           └── Directory Entries (ชื่อไฟล์ → Inode)

การเชื่อมต่อเข้ากับระบบ:
Mount (เชื่อม Filesystem เข้ากับ Directory Tree) ──> /etc/fstab (กำหนดการ Mount อัตโนมัติ)
```

### คำสั่งสำคัญ

| คำสั่ง | ใช้ทำอะไร |
| :--- | :--- |
| `lsblk -f` | ดู Disk และ Filesystem |
| `df -h` / `df -hT /` | ดูพื้นที่ Disk และชนิด Filesystem |
| `df -i` | ดูจำนวน Inode |
| `stat file` | ดู Metadata และ Inode |
| `ls -i` | ดู Inode Number |
| `ln` / `ln -s` | สร้าง Hard Link / Symbolic Link |
| `findmnt` | ตรวจสอบ Mount |
| `mount` / `umount` | Mount / Unmount Filesystem |
| `mount -a` | Mount รายการจาก `/etc/fstab` ที่ยังไม่ได้ Mount |
| `blkid` | ดู UUID และ Filesystem Type |
| `getfacl` | ดู ACL |

---

## 5. Knowledge Check

1. **ถ้าชื่อไฟล์สองชื่อมี Inode Number เดียวกัน แสดงว่าเป็นอะไร?** → Hard Link
2. **ถ้าลบไฟล์ต้นทางของ Symbolic Link จะเกิดอะไรขึ้น?** → Symlink กลายเป็น Broken Link หากไม่มี Path ปลายทาง
3. **Filesystem เดียวกันสามารถ Mount ที่ตำแหน่งใด?** → Mount ได้ที่ Directory ที่เหมาะสมหลายตำแหน่ง
4. **คำสั่งใดใช้ดู UUID ของ Partition?** → `blkid`
5. **ถ้าต้องการให้ Filesystem Mount อัตโนมัติหลัง Boot ต้องตั้งค่าไฟล์ใด?** → `/etc/fstab`
