---
title: "How-To: เริ่มงานใหม่จนเปิด Pull Request"
topic: git
type: how-to
status: published
updated: 2026-12-21
aliases:
  - เปิด PR
  - pull request
  - feature branch
  - workflow ประจำวัน
  - git daily
tags: [git, how-to, workflow, pull-request]
---

# เริ่มงานใหม่จนเปิด Pull Request

> [!summary] ใช้เมื่อไร / คืออะไร
> ใช้เป็น Workflow มาตรฐานทุกครั้งที่เริ่มฟีเจอร์หรือแก้บั๊กใหม่: แตก Branch จาก `main` → Commit → Push → เปิด Pull Request

## 1. เริ่มจาก main ล่าสุด

```bash
git switch main
git pull --ff-only
git switch -c feature/login-page
```

## 2. ทำงาน แล้ว Commit เป็นรอบเล็กๆ

```bash
git status
git add <file>          # เลือกไฟล์ที่ตรวจแล้ว
git diff --staged       # ดูสิ่งที่จะ commit
git commit -m "feat: add login page"
```

## 3. Push แล้วเปิด PR

```bash
git push -u origin feature/login-page
gh pr create --fill          # หรือกดปุ่ม "Compare & pull request" บน GitHub
```

## 4. ระหว่างรอ Review ถ้า main ขยับ

```bash
git fetch
git rebase origin/main
git push --force-with-lease
```

## 5. หลัง Merge แล้ว เก็บกวาด

```bash
git switch main
git pull --ff-only
git branch -d feature/login-page
```


## ข้อควรระวัง / ถ้าไม่ได้

- **เผลอแก้โค้ดบน `main` ไปแล้ว (ยังไม่ commit):** รัน `git switch -c feat/my-task` ทันที โค้ดที่แก้จะย้ายตามไปที่ Branch ใหม่
- **Push แล้วขึ้น rejected:** ให้ `git pull --rebase origin main` แล้วค่อย push ใหม่ → ดู [[Git-Fix-Push-Rejected]]
## ลึกกว่านี้

[[Pull-Request-Workflow]] · [[Branch-Concept]] · [[Upstream-and-Tracking-Branch]]
