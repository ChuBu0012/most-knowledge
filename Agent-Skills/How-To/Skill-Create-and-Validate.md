---
title: "How-To: สร้างและตรวจสอบ Agent Skill (SKILL.md)"
topic: agent-skills
type: how-to
status: published
updated: 2026-12-18
aliases:
  - create agent skill
  - skills-ref validate
  - สร้าง skill ใหม่
tags: [ai, agent-skills, how-to]
---

# สร้างและตรวจสอบ Agent Skill (`SKILL.md`)

**ใช้เมื่อ:** ต้องการสร้าง Agent Skill ใหม่ที่ใช้งานข้ามค่ายได้ (Claude Code, Codex, Antigravity, VS Code)

## ขั้นตอน (💻 เครื่องเรา)

### 1. สร้างโฟลเดอร์มาตรฐาน

ใช้ `.agents/skills/` ใน root ของโปรเจกต์ (หรือ `~/.agents/skills/` หากต้องการใช้ทุกโปรเจกต์):
```bash
mkdir -p .agents/skills/my-skill/scripts .agents/skills/my-skill/references
```

### 2. สร้างไฟล์ `SKILL.md`

ชื่อโฟลเดอร์ (`my-skill`) ต้องตรงกับ `name` ใน frontmatter:
```markdown
---
name: my-skill
description: Brief summary of what this skill does. Use when the user asks to X, mentions Y, or works with Z files.
---

## Steps
1. Run `scripts/check.sh` to inspect the workspace.
2. If it returns an error, read `references/troubleshooting.md` for recovery steps.

## Gotchas
- Always check X before modifying Y.
```

### 3. ตรวจสอบความถูกต้องตามสเปก

รันตัวตรวจสเปก (หากติดตั้ง `skills-ref` ไว้):
```bash
skills-ref validate .agents/skills/my-skill
```

## ตรวจว่าสำเร็จ

1. คำสั่ง `skills-ref validate` ผ่านโดยไม่มี error เรื่อง `name` (ตัวพิมพ์เล็กและ `-` เท่านั้น, ยาวไม่เกิน 64 ตัวอักษร) หรือ `description` (ไม่ว่าง, ยาวไม่เกิน 1,024 ตัวอักษร)
2. ไฟล์ `SKILL.md` ยาวไม่เกิน 500 บรรทัด และไม่ซ่อนกฎสำคัญ (Gotchas) ไว้ใน `references/`

## ถ้าไม่ได้

- YAML parse ไม่ผ่าน: เช็กว่าใน `description` มีเครื่องหมาย `:` หรือไม่ หากมีให้ครอบด้วย double quotes `"..."`
- Agent ไม่ยอมเรียกใช้ skill เอง: ปรับ `description` ให้ขึ้นต้นด้วย `Use when...` และเพิ่มคำสำคัญที่ผู้ใช้มักพิมพ์จริง (ดูเพิ่มใน [[Skill-Authoring-and-Evaluation]])

## ลึกกว่านี้

[[Agent-Skills-Home|Agent Skills]] · [[SKILL-Specification]] · [[Skill-Authoring-and-Evaluation]]
