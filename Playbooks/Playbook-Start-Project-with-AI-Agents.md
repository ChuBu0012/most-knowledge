---
title: "Playbook: เริ่มโปรเจกต์ใหม่ด้วย AI Coding Agents แบบปลอดภัยและทำงานขนาน"
topic: playbooks
type: playbook
status: published
updated: 2026-12-21
aliases:
  - setup ai agent project
  - ai coding agent workflow
  - เริ่มโปรเจกต์ด้วย ai agent
  - worktree with ai agents
  - วางระบบ agent ปลอดภัย
tags: [playbook, ai-agent-engineering, agent-hooks, agent-skills, multi-agent-modes, git]
---

# Playbook: เริ่มโปรเจกต์ใหม่ด้วย AI Coding Agents แบบปลอดภัยและทำงานขนาน

> [!summary] ใช้เมื่อไร & ผลลัพธ์ที่ได้
> ใช้เมื่อเริ่มต้นโปรเจกต์โค้ดใหม่หรือเตรียม repo ให้ AI Coding Agents (Antigravity / Claude Code / Codex) ทำงานได้เร็ว ปลอดภัย ไม่เผลอรันคำสั่งอันตราย และรันหลายสายขนานกันได้โดยไม่ชนกัน

---

## Checklist ทีละขั้น

### ขั้นที่ 1: เตรียม Git & แยก Workspace สำหรับทำงานขนาน (`Git`)
- [ ] เอาโปรเจกต์ขึ้น GitHub และตั้ง `.gitignore` ให้เรียบร้อย → [[Git-Push-New-Project-to-GitHub]] · [[Git-Stop-Tracking-File]]
- [ ] วางแผนใช้ `git worktree` แยกโฟลเดอร์ให้แต่ละ Agent ทำงานขนานโดยไม่แย่ง Branch เดียวกัน → [[Worktree-with-AI-Agents]] · [[Worktree-Commands]]

### ขั้นที่ 2: ติดตั้งเกราะป้องกัน (Guardrails & Hooks) (`Agent-Hooks` + `AI-Agent-Engineering`)
- [ ] ติดตั้ง Hook บล็อกคำสั่งอันตราย (`rm -rf`, `git reset --hard`, push ทับ main) → [[Hook-Block-Dangerous-Commands]]
- [ ] วาง Security Guardrails, Least Privilege และจุดตรวจมนุษย์ (HITL) → [[Agent-Harden-Security-and-HITL]]

### ขั้นที่ 3: เตรียม Skills และเลือกโหมด Multi-Agent ให้ถูกงาน (`Agent-Skills` + `Multi-Agent-Modes`)
- [ ] สร้างหรือปรับแต่ง `SKILL.md` สำหรับ workflow เฉพาะของโปรเจกต์ → [[Skill-Create-and-Validate]]
- [ ] เลือกโหมดการทำงานให้ตรงขนาดงาน (`Sub-agents` / `Orchestrator` / `/swarm` / `/teamwork` / `/boost`) → [[Multi-Agent-Choose-Right-Mode]]
- [ ] ออกแบบ Context, Memory และ Planning Strategy สำหรับงานซับซ้อน → [[Agent-Design-Context-RAG-Memory]] · [[Agent-Choose-Planning-and-MultiAgent]]

### ขั้นที่ 4: ส่งมอบโค้ดและตรวจคุณภาพ (`Git` + `AI-Agent-Engineering`)
- [ ] เปิด PR, ตรวจ diff, และแก้ conflict ถ้ามี → [[Git-Feature-Branch-to-PR]] · [[Git-Fix-Merge-Conflict]]
- [ ] วางระบบ Eval วัดผลเมื่อโปรเจกต์มี Agent Loop ในตัว → [[Agent-Evaluate-and-Optimize-Loop]]

---

## ตรวจว่าพร้อมใช้งานจริง (Final Verification)

- [ ] ทดสอบสั่งคำสั่งอันตราย (dry-run) แล้ว Hook บล็อกได้จริง
- [ ] `git status` สะอาด ไม่มี secret หรือไฟล์ชั่วคราวหลุดเข้า repo
- [ ] แต่ละ Agent มีขอบเขตงานชัดเจน ไม่แก้ไขไฟล์เดียวกันทับกัน

---

## ลิงก์ที่เกี่ยวข้อง

[[START-HERE]] · [[Git-Home]] · [[Agent-Hooks-Home]] · [[Agent-Skills-Home]] · [[Multi-Agent-Modes-Home]] · [[AI-Agent-Engineering-Home]]
