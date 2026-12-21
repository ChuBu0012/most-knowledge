---
title: "How-To: ย้อน / แก้ Commit ล่าสุด"
topic: git
type: how-to
status: published
updated: 2026-12-21
aliases:
  - undo commit
  - ย้อน commit
  - แก้ commit message
  - ลืม add ไฟล์
  - commit ผิด
tags: [git, how-to, undo]
---

# ย้อน / แก้ Commit ล่าสุด

> [!summary] ใช้เมื่อไร / คืออะไร
> ใช้เมื่อเพิ่ง Commit เสร็จแล้วอยากแก้ข้อความ, ลืม `git add` บางไฟล์, หรืออยากย้อน Commit ล่าสุดออก (เลือกคำสั่งตามว่า Push ไปแล้วหรือยัง)

เลือกตามสถานการณ์:

| อยากทำอะไร | คำสั่ง |
|---|---|
| แก้ข้อความ Commit | `git commit --amend -m "ข้อความใหม่"` |
| ลืมใส่ไฟล์ | `git add <file>` แล้ว `git commit --amend --no-edit` |
| ยกเลิก Commit แต่เก็บงานไว้ | `git reset --soft HEAD~1` |
| ยกเลิก Commit และทิ้งงานทิ้งเลย | `git reset --hard HEAD~1` ⚠️ |
| Commit ถูก Push ไปแล้ว อยากย้อน | `git revert HEAD` แล้ว `git push` |

> [!warning] ถ้า Push ไปแล้ว ห้ามใช้ `amend` / `reset`
> จะทำให้ประวัติไม่ตรงกับ Remote ใช้ `git revert` แทน (สร้าง Commit ใหม่ที่ย้อนของเดิม) → ดูคู่มือเต็ม [[Git-Revert-Commit]]

## ตรวจ

```bash
git log --oneline -3
git status
```

เผลอ `reset --hard` ไปแล้ว → [[Git-Recover-Lost-Work]]

## ลึกกว่านี้

[[Undo-Command-Comparison]] · [[Git-Reset]] · [[Git-Revert]]
