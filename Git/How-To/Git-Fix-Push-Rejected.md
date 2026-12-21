---
title: "How-To: แก้ git push ถูก rejected"
topic: git
type: how-to
status: published
updated: 2026-12-21
aliases:
  - push ไม่ผ่าน
  - แก้ push ถูก rejected
  - non-fast-forward
  - push rejected
  - failed to push some refs
  - fetch first
  - non-fast-forward
tags: [git, how-to, remote]
---

# แก้ `git push` ถูก Rejected

> [!summary] ใช้เมื่อไร / คืออะไร
> ใช้เมื่อสั่ง `git push` แล้ว GitHub ปฏิเสธด้วยข้อความ `[rejected] ... (fetch first)` หรือ `non-fast-forward` เพราะบน Remote มี Commit ใหม่กว่าเครื่องเรา

```text
! [rejected]  main -> main (fetch first)
```

แปลว่า Remote มี Commit ใหม่ที่เครื่องเรายังไม่มี

## แก้

```bash
git pull --rebase
# ถ้ามี conflict → แก้ไฟล์ → git add <file> → git rebase --continue
git push
```

ไม่แน่ใจ ยกเลิกกลางทาง: `git rebase --abort` (กลับสู่สภาพก่อน pull)

> [!danger] อย่าแก้ด้วย `git push --force` บน branch ที่คนอื่นใช้ด้วย
> จะเขียนทับงานเพื่อน ถ้าจำเป็นจริงบน branch ตัวเอง ใช้ `git push --force-with-lease`


## ตรวจว่าสำเร็จ

```bash
git status
# ควรขึ้น: Your branch is up to date with origin/main
```
## ลึกกว่านี้

[[Fetch-Pull-Push]] · [[Git-Fix-Merge-Conflict]] · [[Merge-vs-Rebase]]
