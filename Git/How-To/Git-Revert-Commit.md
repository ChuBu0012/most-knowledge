---
title: "Git Revert: ย้อน Commit อย่างปลอดภัยโดยไม่แก้ประวัติ"
topic: git
type: how-to
status: published
updated: 2026-12-18
aliases:
  - git revert
  - revert commit
  - ย้อน commit ที่ push แล้ว
  - ยกเลิก commit อย่างปลอดภัย
  - revert merge commit
tags: [git, how-to, undo, revert, collaboration]
---

# Git Revert: ย้อน Commit อย่างปลอดภัย

> [!summary] ใช้เมื่อไร / คืออะไร
> **`git revert`** คือคำสั่งยกเลิกผลลัพธ์ของ Commit เก่าโดยการ **สร้าง Commit ใหม่ที่หักล้างของเดิม (Inverted Patch)** — ไม่ลบหรือเขียนทับประวัติเก่า จึงใช้ได้อย่างปลอดภัยกับ Commit ที่ **Push ขึ้น Remote (`main` / shared branch) ไปแล้ว** โดยไม่ต้องใช้ `git push --force`

---

## วิธีใช้ & ตัวอย่างจริง

💻 **รันที่เครื่องเรา** ในโฟลเดอร์โปรเจกต์

### 1. ดู Hash ของ Commit ที่อยากย้อนก่อน
```bash
git log --oneline -5
# ตัวอย่างผลลัพธ์:
# 9f3c1a2 (HEAD -> main) fix: broken checkout validation
# 8a4b2c1 feat: add discount coupon
# 7d1e0b4 chore: update deps
```

### 2. ย้อน Commit ล่าสุด (`HEAD`)
```bash
git revert HEAD
# Git จะเปิด editor ให้ยืนยัน commit message (กด :wq ใน vim หรือ Ctrl+O → Enter → Ctrl+X ใน nano)
git push
```

### 3. ย้อน Commit ในอดีตแบบเจาะจง (ระบุ Hash)
```bash
git revert 8a4b2c1
git push
```

### 4. ย้อนหลาย Commit หรืออยากตรวจแก้ก่อน Commit (`-n` / `--no-commit`)
```bash
git revert -n 8a4b2c1
git status        # ตรวจไฟล์ที่ถูกย้อนใน Staging Area
git diff --staged # ดู diff ก่อนยืนยัน
git commit -m "revert: rollback discount coupon"
```

### 5. ย้อน Merge Commit (ต้องระบุ `-m 1`)
Merge Commit มี Parent 2 ฝั่ง จึงต้องบอก Git ว่าจะยึดกิ่งหลักฝั่งไหน (ปกติ `1` = กิ่งปลายทางเช่น `main`):
```bash
git revert -m 1 4e9a8c0
git push
```

---

## ตรวจว่าสำเร็จ

```bash
git log --oneline -3
# ควรเห็น Commit ใหม่ขึ้นต้นด้วย Revert "..." อยู่บนสุด และประวัติเดิมยังอยู่ครบ

git status
# ควรขึ้น: nothing to commit, working tree clean
```

---

## ข้อควรระวัง / ถ้าไม่ได้

- **เจอ Merge Conflict ระหว่าง Revert:** แก้ Conflict ในไฟล์ที่ชนกัน → `git add <file>` → `git revert --continue` (ถ้าอยากยกเลิกกลางคันให้รัน `git revert --abort`)
- **ขึ้น Error `commit is a merge but no -m option was given`:** Commit นั้นเป็น Merge Commit ให้เพิ่ม `-m 1` (`git revert -m 1 <hash>`)
- **ยังไม่เคย Push ขึ้น Remote:** ถ้าแค่อยากแก้ Commit ล่าสุดที่ยังอยู่บนเครื่องเรา ใช้ `git commit --amend` หรือ `git reset` จะสะอาดกว่า → ดู [[Git-Undo-Last-Commit]]

---

## ลึกกว่านี้

[[Git-Revert]] · [[Undo-Command-Comparison]] · [[Git-Undo-Last-Commit]] · [[Git-Reset]]
