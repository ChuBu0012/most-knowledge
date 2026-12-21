---
title: "Playbook: ตั้งค่าและล็อกความปลอดภัย Ubuntu Server ใหม่ตั้งแต่ศูนย์"
topic: playbooks
type: playbook
status: published
updated: 2026-12-21
aliases:
  - setup ubuntu server
  - harden ubuntu server
  - ตั้งค่า server ใหม่
  - เซ็ตเครื่อง server ubuntu
  - new server checklist
tags: [playbook, ssh, linux, git, security, setup]
---

# Playbook: ตั้งค่าและล็อกความปลอดภัย Ubuntu Server ใหม่ตั้งแต่ศูนย์

> [!summary] ใช้เมื่อไร & ผลลัพธ์ที่ได้
> ใช้ทุกครั้งที่เปิด Ubuntu Server / VM เครื่องใหม่ (เช่น Lab หรือ Cloud VPS) — เชื่อม `SSH` + `Linux` + `Git` เข้าด้วยกันจนเครื่องพร้อมใช้งานจริง, ล็อกอินด้วย Key อย่างปลอดภัย, และพร้อมรับการ Deploy

---

## Checklist ทีละขั้น

### ขั้นที่ 1: ตรวจข้อมูลเครื่อง & ตั้งชื่อ Hostname (`Linux`)
- [ ] ตรวจ OS, Kernel, CPU, RAM, Disk → [[Linux-Check-System-Info]]
- [ ] ตั้งชื่อเครื่องให้จำง่ายเวลาเปิดหลาย Terminal → [[Linux-Change-Hostname]]
- [ ] ตรวจชนิด Shell และตั้ง alias / `PATH` ที่ใช้บ่อย → [[Linux-Check-Shell-Type]] · [[Linux-Add-Alias-and-Env-Var]]

### ขั้นที่ 2: เปิด SSH และเปลี่ยนมาใช้ Key-Based Login (`SSH`)
- [ ] ติดตั้งและเปิดบริการ `sshd` บน Server → [[SSH-Install-and-Enable-Server]]
- [ ] สร้าง SSH Key (`ed25519`) บนเครื่องเรา (ถ้ายังไม่มี) → [[SSH-Create-Key]]
- [ ] ส่ง Public Key ไปวางที่ Server เพื่อเข้าแบบไม่ใช้ Password → [[SSH-Add-Public-Key-to-Server]]
- [ ] ตั้งชื่อเล่นใน `~/.ssh/config` (เช่น `ssh lab`) → [[SSH-Setup-Config-Alias]]
- [ ] **ล็อกความปลอดภัย:** ปิด Password Login หลังทดสอบเข้าด้วย Key ผ่านแล้ว → [[SSH-Disable-Password-Login]]

### ขั้นที่ 3: เชื่อม Git & เตรียมพร้อมใช้งานจริง (`Git` + `SSH`)
- [ ] ตั้งค่า SSH Key สำหรับดึง/ส่งโค้ดกับ GitHub → [[SSH-Use-Key-with-GitHub]]
- [ ] เตรียม Tunnel ถ้าต้องต่อ Database / เว็บภายใน Server → [[SSH-Tunnel-to-Remote-Service]]
- [ ] ถ้าเครื่องหายหรือเปลี่ยน Key → ถอน Key เก่าออกทันที → [[SSH-Remove-or-Revoke-Key]]

---

## ตรวจว่าพร้อมใช้งานจริง (Final Verification)

- [ ] รัน `ssh <alias>` จากเครื่องเราแล้วเข้าได้ทันทีโดยไม่ถามรหัสผ่าน
- [ ] ทดสอบล็อกอินด้วยรหัสผ่านถูกปฏิเสธ (`Permission denied (publickey)`)
- [ ] รัน `ssh -T git@github.com` บนเครื่องที่จะใช้ Git แล้วขึ้น `You've successfully authenticated`
- [ ] ถ้าภายหลัง Server ช้าผิดปกติ → เปิด [[Linux-Troubleshoot-Slow-Server]]

---

## ลิงก์ที่เกี่ยวข้อง

[[START-HERE]] · [[SSH-Home]] · [[Linux-Home]] · [[Git-Home]]
