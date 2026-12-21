---
title: Linux Knowledge Base Home
topic: linux
type: hub
status: published
updated: 2026-12-18
aliases:
  - linux home
  - linux knowledge base
  - แผนที่ความรู้ linux
tags: [linux, knowledge-base, index]
---

# Linux: แผนที่ความรู้

> จะ **ทำ** อะไร → ตาราง How-To ใน [[START-HERE]] · ค้นคำสั่ง → [[Linux-Command-Cheatsheet]]
> หน้านี้คือแผนที่ "มันทำงานยังไง"

## อ่านตามลำดับนี้

```mermaid
flowchart LR
    A["Terminal vs Shell"] --> B["Shell 4 แบบ"]
    B --> C["Startup Files"]
    C --> D["Env Vars & PATH"]
    E["hostname / uname"]
```

1. [[Terminal-Shell-and-TTY]]: Terminal, Shell, TTY คือคนละชิ้น
2. [[Shell-Types-Login-Interactive]]: login / interactive และทำไม script ไม่เห็น alias
3. [[Shell-Startup-Files]]: `.bashrc` `.bash_profile` `.profile` `.zshrc` โหลดตอนไหน
4. [[Environment-Variables-and-PATH]]: `export`, PATH หาโปรแกรมยังไง
5. [[System-Identity-hostname-uname]]: `hostname`, `uname`, `/etc/os-release`

## System Administration & Permissions

1. [[01-Umask]]: Default Permission ของไฟล์และ Directory ใหม่ (`umask`, `.bashrc`, `UMask=`)
2. [[02-User-Management]]: UID/GID, `/etc/passwd`, `/etc/shadow`, `useradd`, `usermod`, `userdel`
3. [[03-Group-Management]]: Primary vs Supplementary Group, `/etc/group`, `newgrp`, Shared Directory
4. [[04-Privilege-Management]]: Authentication vs Authorization, `sudo`, `su`, `/etc/sudoers`, `visudo`
5. [[Linux-chmod-Permissions]]: การจัดการสิทธิ์ไฟล์ด้วย `chmod` (Symbolic & Octal)
6. [[chown-chgrp]]: การเปลี่ยนเจ้าของไฟล์และกลุ่มด้วย `chown` และ `chgrp`

## Filesystem, Mount & Links

1. [[Linux-Mount-umount-and-fstab]]: `umount`, แก้ปัญหา `target is busy`, `/etc/fstab` 6 fields และ Lab `tmpfs`
2. [[Linux-Hard-Link-vs-Soft-Link]]: เปรียบเทียบ Hard Link vs Soft Link, การตรวจ Inode และ `ln -sfn`

## Hands-on Labs & Troubleshooting

- **Labs:** [[Lab-Umask]] · [[Lab-User-Management]] · [[Lab-Group-Management]]
- **Troubleshooting:** [[Linux-Common-Issues]]

## How-To

- [[Linux-Check-System-Info]] · [[Linux-Change-Hostname]]
- [[Linux-Check-Shell-Type]] · [[Linux-Add-Alias-and-Env-Var]] · [[Linux-Add-to-PATH]]
- [[Linux-Fix-Command-Not-Found-in-Script]]
- [[Linux-Manage-Processes-and-Signals]] · [[Linux-Troubleshoot-Slow-Server]]

## Process, Memory & Signals

- [[Linux-Process-Memory-and-Signals]]: Process vs Thread, States (`R/S/D/T/Z`), VSZ/RSS, Swap, I/O Redirection, Signals และ Zombie Process

## เกี่ยวข้อง

- [[SSH-Home|SSH]]: ssh เข้า Linux Server
