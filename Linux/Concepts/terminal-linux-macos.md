---
title: "Terminal Usage: Linux (GNU) vs macOS (BSD)"
topic: linux
type: concept
status: published
updated: 2026-12-18
aliases:
  - terminal linux macos
  - bash vs zsh
  - gnu vs bsd
  - apt vs brew
tags: [linux, macos, terminal, shell, bash, zsh, cli]
---

# Terminal Usage: Linux (GNU) vs macOS (BSD)

การใช้งาน Terminal บน **Linux** และ **macOS** มีพื้นฐานคำสั่งที่คล้ายกันมากเพราะมีรากฐานจาก Unix แต่มีจุดต่างสำคัญที่ **Shell ค่าเริ่มต้น**, **Package Manager** และ **เครื่องมือบรรทัดคำสั่ง** (Linux ใช้ **GNU coreutils** ส่วน macOS ใช้ **BSD userland**) การเข้าใจความต่างนี้ช่วยลดปัญหาคำสั่งพังเมื่อย้ายสคริปต์ข้ามระบบ

> [!NOTE] สัญลักษณ์กำกับแพลตฟอร์มในเอกสารนี้
> - `[Both]` = ใช้ได้เหมือนกันทั้ง GNU/Linux และ macOS
> - `[GNU/Linux]` = พฤติกรรมหรือคำสั่งเฉพาะฝั่ง Linux (เช่น Ubuntu/Debian)
> - `[macOS]` = พฤติกรรมหรือคำสั่งเฉพาะฝั่ง macOS (BSD userland)

---

## 1. Terminal, Shell และ Command Line คืออะไร

| คำศัพท์ | บทบาทจริง | ตัวอย่าง |
| :--- | :--- | :--- |
| **Terminal (Terminal Emulator)** | โปรแกรมหน้าต่างที่รับคีย์บอร์ดและแสดงผลตัวอักษร | Terminal.app, iTerm2 (macOS) / GNOME Terminal, Alacritty |
| **Shell** | โปรแกรมที่แปลคำสั่งจากผู้ใช้ไปสั่งระบบปฏิบัติการ (Kernel) | `bash`, `zsh`, `sh` |
| **Command Line (CLI)** | รูปแบบการโต้ตอบกับระบบผ่านการพิมพ์ข้อความใน Shell | `ls -la /tmp` |

*(ดูเจาะลึกเรื่อง TTY และความสัมพันธ์ของทั้งสามส่วนใน [[Terminal-Shell-and-TTY]])*

---

## 2. Bash vs Zsh และความแตกต่างเบื้องต้น

| หัวข้อ | Bash (`GNU Bourne-Again SHell`) | Zsh (`Z Shell`) |
| :--- | :--- | :--- |
| **ค่าเริ่มต้นบนระบบ** | ค่าเริ่มต้นของ Linux Distributions ส่วนใหญ่ (Ubuntu, Debian) | ค่าเริ่มต้นของ macOS ตั้งแต่ macOS Catalina (10.15) เป็นต้นมา |
| **ไฟล์ Startup หลัก** | `~/.bashrc`, `~/.bash_profile` | `~/.zshrc`, `~/.zprofile` |
| **จุดเด่นที่ใช้งานจริง** | มาตรฐานสากลสำหรับเขียน Shell Script (`#!/bin/bash`) | Auto-complete ฉลาดกว่า, รองรับ Theme/Plugin (เช่น Oh My Zsh) และแก้ Path/Typo ได้ดี |
| **Array Index** | เริ่มที่ **`0`** | เริ่มที่ **`1`** (ค่าเริ่มต้น) |

---

## 3. การตรวจสอบ Shell, ระบบ และ Environment

```bash
# [Both] ดู Shell ค่าเริ่มต้นของบัญชีผู้ใช้
$ echo $SHELL
/bin/zsh                    # บน macOS หรือ /bin/bash บน Ubuntu

# [Both] ดู Shell ที่กำลังรันอยู่จริงในหน้าต่างปัจจุบัน
$ echo $0
-zsh

# [Both] ดูชื่อ Kernel และสถาปัตยกรรม CPU
$ uname -a
Darwin MacBook.local 24.1.0 ... arm64      # macOS (Apple Silicon)
Linux ubuntu-srv 6.8.0-45-generic ... x86_64  # Ubuntu Linux

# [macOS] ดูเวอร์ชัน macOS แบบอ่านง่าย
$ sw_vers
ProductName:		macOS
ProductVersion:		15.1
BuildVersion:		24B83

# [GNU/Linux] ดูชื่อและเวอร์ชัน Distribution
$ cat /etc/os-release
PRETTY_NAME="Ubuntu 24.04.1 LTS"

# [Both] ตรวจสอบว่าคำสั่งที่เรียกใช้มาจากไฟล์ไหน
$ which python3
/opt/homebrew/bin/python3   # macOS (Homebrew) หรือ /usr/bin/python3 (Linux)
```

---

## 4. การจัดการไฟล์และ Directory `[Both]`

คำสั่งพื้นฐานกลุ่มนี้ใช้งานเหมือนกันทั้งสองระบบ:

| คำสั่ง | หน้าที่ | ตัวอย่างและผลลัพธ์ |
| :--- | :--- | :--- |
| `pwd` | แสดงตำแหน่ง Directory ปัจจุบัน | `$ pwd` → `/Users/most-too/projects` |
| `ls` | แสดงรายชื่อไฟล์ใน Directory | `$ ls -la` → แสดงไฟล์ทั้งหมดรวมไฟล์ซ่อน (`.`) พร้อมสิทธิ์ |
| `cd` | เปลี่ยน Directory | `$ cd ~/Downloads` (กลับ Home ใช้ `cd` เปล่าๆ) |
| `mkdir` | สร้าง Directory | `$ mkdir -p app/src/utils` (`-p` สร้างโฟลเดอร์ซ้อนทีเดียว) |
| `cp` | คัดลอกไฟล์/Directory | `$ cp -r src/ backup/` (`-r` คัดลอกทั้งโฟลเดอร์) |
| `mv` | ย้ายหรือเปลี่ยนชื่อไฟล์ | `$ mv old.txt new.txt` |
| `rm` | ลบไฟล์หรือ Directory | `$ rm -rf build/` (ลบถาวร ไม่ลงถังขยะ) |
| `cat` | แสดงเนื้อหาไฟล์ทั้งหมดรวดเดียว | `$ cat .env` |
| `less` | อ่านไฟล์ยาวแบบเลื่อนหน้าได้ | `$ less /var/log/system.log` (กด `q` เพื่อออก) |

---

## 5. การดูข้อมูลระบบและ Process

| เป้าหมาย | `[Both]` / `[GNU/Linux]` / `[macOS]` | ตัวอย่างคำสั่ง |
| :--- | :--- | :--- |
| **ดู Process ที่รันอยู่** | `[Both]` | `ps aux \| grep node` |
| **ดูทรัพยากรแบบ Real-time** | `[Both]` | `top` (หรือ `htop` หากติดตั้งเพิ่ม; บน macOS กด `q` เพื่อออก) |
| **หยุด Process** | `[Both]` | `kill <PID>` (สุภาพ) หรือ `kill -9 <PID>` (บังคับปิด) |
| **ดูพื้นที่ Disk คงเหลือ** | `[Both]` | `df -h` (`-h` = Human-readable เช่น GB/MB) |
| **ดูขนาดโฟลเดอร์** | `[Both]` | `du -sh ./node_modules` |
| **ดูการใช้ RAM** | `[GNU/Linux]` | `free -h` *(ไม่มีคำสั่ง `free` บน macOS)* |
| **ดูการใช้ RAM** | `[macOS]` | `vm_stat` หรือดูผ่าน `top -l 1 \| head -n 10` |

---

## 6. Path, Home Directory และ Environment Variables

- **Home Directory (`~` / `$HOME`):**
  - `[GNU/Linux]`: `/home/<username>`
  - `[macOS]`: `/Users/<username>`
- **`$PATH`:** รายการโฟลเดอร์ที่ Shell ใช้ค้นหาคำสั่งเมื่อเราพิมพ์ชื่อโปรแกรม (เช่น `/usr/local/bin:/usr/bin:/bin`)
- **การตั้งค่า Environment Variable:**
  ```bash
  # [Both] ตั้งค่าชั่วคราวเฉพาะ session ปัจจุบัน
  $ export NODE_ENV=production
  $ echo $NODE_ENV
  production
  ```
  หากต้องการให้ถาวรต้องเขียนลง `~/.bashrc` (Bash/Linux) หรือ `~/.zshrc` (Zsh/macOS) แล้วรัน `source ~/.zshrc` *(ดูรายละเอียดเพิ่มเติมใน [[Environment-Variables-and-PATH]] และ [[Shell-Startup-Files]])*

---

## 7. การใช้ `sudo` และสิทธิ์ผู้ดูแลระบบ

`sudo` (Superuser Do) ใช้รันคำสั่งชั่วคราวด้วยสิทธิ์ **root** (ผู้ดูแลระบบสูงสุด)

```bash
# [Both] รันคำสั่งเดียวด้วยสิทธิ์ root
$ sudo nano /etc/hosts

# [Both] รันคำสั่งก่อนหน้าซ้ำโดยเติม sudo ข้างหน้า (ใช้บ่อยเมื่อลืมใส่ sudo)
$ sudo !!

# [Both] สลับเข้าสู่ shell ของ root (ใช้เมื่อต้องทำงานระดับระบบต่อเนื่อง)
$ sudo -i
```

> [!WARNING] ข้อควรระวังของ `sudo`
> - หลีกเลี่ยง `sudo` กับคำสั่งที่ไม่จำเป็น (เช่น `npm install` หรือ `pip install` ในโปรเจกต์ทั่วไป) เพราะจะทำให้ไฟล์ที่สร้างกลายเป็นของ `root`
> - ก่อนรัน `sudo rm -rf ...` ให้ตรวจสอบ Path ทุกตัวอักษรก่อนกด Enter เสมอ

---

## 8. Package Manager: APT (Ubuntu) vs Homebrew (macOS)

| การทำงาน | `[GNU/Linux]` Ubuntu/Debian (`apt`) | `[macOS]` Homebrew (`brew`) |
| :--- | :--- | :--- |
| **อัปเดตรายชื่อแพ็กเกจ** | `sudo apt update` | `brew update` |
| **อัปเกรดโปรแกรมที่ติดตั้งไว้** | `sudo apt upgrade` | `brew upgrade` |
| **ค้นหาแพ็กเกจ** | `apt search ripgrep` | `brew search ripgrep` |
| **ติดตั้งโปรแกรม CLI** | `sudo apt install git nano` | `brew install git nano` |
| **ติดตั้งแอป GUI** | *(ใช้ `snap` / `flatpak` / `.deb`)* | `brew install --cask iterm2` |
| **ถอนการติดตั้ง** | `sudo apt remove git` | `brew uninstall git` |

> [!NOTE] ความต่างของสิทธิ์ระหว่าง `apt` กับ `brew`
> - `apt` ติดตั้งโปรแกรมลงระบบกลาง (`/usr/bin`, `/etc`) จึง **ต้องใช้ `sudo`**
> - Homebrew ติดตั้งลง `/opt/homebrew` (Apple Silicon) หรือ `/usr/local` (Intel) ซึ่งเป็นพื้นที่ของผู้ใช้ จึง **ไม่ใช้ `sudo brew`**

---

## 9. ความแตกต่างระหว่าง GNU/Linux กับ macOS (BSD Userland)

แม้ชื่อคำสั่งจะเหมือนกัน แต่ Linux ใช้เครื่องมือจาก **GNU Project** ส่วน macOS ใช้เครื่องมือจาก **BSD** ทำให้พฤติกรรมและ Flag ต่างกันในจุดสำคัญต่อไปนี้:

### 9.1 ตำแหน่งของ Option ในคำสั่ง
- `[GNU/Linux]`: ยอมรับ Option ที่อยู่ **หลัง** ชื่อไฟล์ได้ เช่น `ls /tmp -la`
- `[macOS]`: คำสั่ง BSD ส่วนใหญ่มักบังคับให้ Option อยู่ **ก่อน** ชื่อไฟล์ เช่น `ls -la /tmp` (ถ้าใส่ไว้ท้ายสุดอาจมอง `-la` เป็นชื่อไฟล์)

### 9.2 ตารางเปรียบเทียบคำสั่งที่มักพบปัญหา

| คำสั่ง | `[GNU/Linux]` (GNU) | `[macOS]` (BSD) | จุดที่ต่างกัน |
| :--- | :--- | :--- | :--- |
| **`ls`** | `ls --color=auto` | `ls -G` | Option แสดงสี (macOS ไม่มี `--color`) |
| **`cp`** | `cp -a src/ dst/` | `cp -a src/ dst/` *(รองรับใน macOS รุ่นใหม่)* หรือ `cp -pR` | การเก็บ metadata/symlink ข้ามระบบควรเช็ก `-pR` บน BSD เก่า |
| **`mv`** | `mv -t dir/ a.txt b.txt` | *(ไม่มี `-t`)* ต้องใช้ `mv a.txt b.txt dir/` | BSD `mv` ไม่มี `-t` (target directory) |
| **`rm`** | `rm -rf --preserve-root /` | `rm -rf` | GNU `rm` มี `--preserve-root` ป้องกันการลบ `/` โดยค่าเริ่มต้น |
| **`find`** | `find -name "*.log"` | `find . -name "*.log"` | BSD `find` **ต้องระบุ Path** (`.`) เสมอ ห้ามละ |
| **`sed`** | `sed -i 's/foo/bar/g' file.txt` | `sed -i '' 's/foo/bar/g' file.txt` | **เจอบ่อยที่สุด:** BSD `sed -i` บังคับใส่นามสกุล backup (`''` = ไม่สร้างไฟล์สำรอง) |
| **`grep`** | `grep -P "\d+" file.txt` | `grep -E "[0-9]+" file.txt` | BSD `grep` **ไม่รองรับ `-P`** (Perl regex) ให้ใช้ `-E` แทน |
| **`stat`** | `stat -c "%s" file.txt` | `stat -f "%z" file.txt` | Flag จัดรูปแบบต่างกัน (`-c` vs `-f`) เพื่อดูขนาดไฟล์เป็น byte |

---

## 10. ตัวอย่างการใช้งานจริงข้ามระบบ

### ตัวอย่าง A: แก้ไขข้อความในไฟล์ด้วย `sed` (จุดที่สคริปต์มักพังข้าม OS)

```bash
# [GNU/Linux] แทนที่คำว่า localhost เป็น 127.0.0.1 ในไฟล์เดิม
$ sed -i 's/localhost/127.0.0.1/g' .env

# [macOS] ต้องมี '' หลัง -i มิฉะนั้นจะ error ว่า "invalid command code"
$ sed -i '' 's/localhost/127.0.0.1/g' .env
```

### ตัวอย่าง B: ค้นหาไฟล์และแก้ไขด้วย [[nano-editor]]

```bash
# [Both] หาไฟล์ .conf ใน /etc ที่มีคำว่า "server" (ใช้ . หลัง find เพื่อให้ใช้ได้ทั้ง 2 ระบบ)
$ find . -name "*.conf" -type f

# เปิดไฟล์ที่ต้องการขึ้นมาแก้ไขด้วย GNU Nano
$ nano ./nginx.conf
```

### ตัวอย่าง C: ติดตั้ง GNU Tools บน macOS (ทางเลือกสำหรับคนที่อยากใช้ Option แบบ Linux)

หากต้องทำงานกับสคริปต์ฝั่ง Linux บ่อยๆ บน macOS สามารถติดตั้ง GNU version ผ่าน Homebrew ได้ (คำสั่งจะมีคำนำหน้า `g` เช่น `gsed`, `gfind`, `gstat`):

```bash
# [macOS]
$ brew install coreutils findutils gnu-sed grep
$ gsed -i 's/foo/bar/g' file.txt
```

---

## Related Topics
- [[nano-editor]] — การใช้งาน Nano Editor เพื่อแก้ไขไฟล์ใน Terminal
- [[Terminal-Shell-and-TTY]] — โครงสร้างการทำงานของ Terminal, Shell และ TTY
- [[Environment-Variables-and-PATH]] — การทำงานของตัวแปร Environment และ `$PATH`
- [[Shell-Startup-Files]] — ลำดับการโหลดไฟล์ตั้งค่าของ Bash และ Zsh
- [[Linux-chmod-Permissions]] — การจัดการสิทธิ์ไฟล์และ Directory ด้วย `chmod`
