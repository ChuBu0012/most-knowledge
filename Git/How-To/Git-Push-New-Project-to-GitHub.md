---
title: "How-To: เอาโปรเจกต์ในเครื่องขึ้น GitHub ครั้งแรก"
topic: git
type: how-to
status: published
updated: 2026-12-21
aliases:
  - git init
  - push project ขึ้น github
  - สร้าง repo ใหม่
  - remote add origin
tags: [git, how-to, github]
---

# เอาโปรเจกต์ในเครื่องขึ้น GitHub ครั้งแรก

> [!summary] ใช้เมื่อไร / คืออะไร
> ใช้เมื่อสร้างโปรเจกต์ใหม่บนเครื่องเรา (`git init`) แล้วต้องการผูกกับ Repository ว่างบน GitHub และ Push ขึ้นครั้งแรก

## ทางเร็ว (มี `gh` CLI)

```bash
cd my-project
git init
git add .
git commit -m "initial commit"
gh repo create my-project --private --source=. --push
```

## ทางปกติ

1. สร้าง Repo เปล่าบน GitHub (ไม่ต้องติ๊ก README / .gitignore)
2. ในเครื่อง:
   ```bash
   cd my-project
   git init
   git add .
   git commit -m "initial commit"
   git branch -M main
   git remote add origin git@github.com:<user>/my-project.git
   git push -u origin main
   ```

> ก่อน `git add .` สร้าง `.gitignore` ก่อน (อย่างน้อย `.env`, `node_modules/`, `.DS_Store`)

`Permission denied (publickey)` → [[SSH-Use-Key-with-GitHub]]


## ตรวจว่าสำเร็จ

```bash
git remote -v
git log --oneline -2
# ควรเห็น origin ชี้ไป repo บน GitHub และเปิดเว็บ GitHub แล้วเห็นไฟล์ครบ
```

## ข้อควรระวัง / ถ้าไม่ได้

- **สร้าง Repo บน GitHub แล้วเผลอติ๊ก Add README/.gitignore:** จะ push ไม่เข้าเพราะประวัติต่างกัน → ให้รัน `git pull origin main --allow-unrelated-histories` ก่อน push
- **เผลอ commit `.env` หรือไฟล์ลับ:** ให้เอาออกจาก Git ทันที → ดู [[Git-Stop-Tracking-File]]
## ลึกกว่านี้

[[Remote-Repository]] · [[Repository-and-Working-Tree]]
