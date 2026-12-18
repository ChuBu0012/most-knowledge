---
title: Agent Skills
topic: agent-skills
type: hub
status: published
updated: 2026-12-18
aliases:
  - Agent Skill
  - SKILL.md
  - Progressive Disclosure Skills
  - agent skills
  - agent skills home
tags: [ai, agent-skills, concept, hub]
---

# Agent Skills

Agent Skill คือรูปแบบมาตรฐานเปิดสำหรับแพ็กความสามารถและคู่มือเฉพาะทางให้ AI Agent (เช่น Claude Code, Codex, Antigravity, VS Code Copilot) นำไปใช้ซ้ำได้ รูปแบบพื้นฐานคือโฟลเดอร์หนึ่งตัวที่มีไฟล์ `SKILL.md` (YAML frontmatter และคำสั่ง Markdown)

---

## ทำไมถึงต้องมี (Progressive Disclosure 3 ระดับ)

หากโหลดคู่มือทุกเรื่องเข้า context window ตั้งแต่เริ่ม session จะเปลือง token และทำให้โมเดลสับสน Agent Skills จึงแยกการโหลดออกเป็น 3 ชั้นตามความจำเป็น

| ระดับ | สิ่งที่โหลด | ขนาดที่แนะนำ | โหลดเมื่อไร |
|---|---|---|---|
| Tier 1: Metadata / Catalog | `name`, `description` (และ `location`) | ประมาณ 50 ถึง 100 tokens ต่อ skill | ตอนเริ่ม session เพื่อให้ agent รู้ว่ามี skill อะไรบ้าง |
| Tier 2: Instructions | เนื้อหาทั้งหมดใน `SKILL.md` | ไม่เกิน 500 บรรทัด และต่ำกว่า 5,000 tokens | เมื่อ prompt ตรงกับ `description` หรือผู้ใช้เรียกเอง (`/skill-name`) |
| Tier 3: Resources | ไฟล์ใน `scripts/`, `references/`, `assets/` | ตามขนาดไฟล์ที่เรียกใช้ | เมื่อคำสั่งใน `SKILL.md` สั่งให้อ่านหรือรันไฟล์นั้น |

### วงจรการทำงาน
1. Discovery: ตอนเปิด session ตัว client สแกนโฟลเดอร์ skill แล้วอ่านเฉพาะ frontmatter
2. Activation: เมื่อผู้ใช้สั่งงานที่ตรงเงื่อนไข หรือพิมพ์ `/skill-name` ตัว agent จะโหลดเนื้อหา `SKILL.md` เข้า context
3. Execution: agent ทำตามขั้นตอนใน `SKILL.md` และเปิดอ่านหรือรันไฟล์เสริมเฉพาะเท่าที่จำเป็น

---

## โครงสร้างโฟลเดอร์มาตรฐาน

ชื่อโฟลเดอร์ต้องตรงกับค่า `name` ใน `SKILL.md`

```text
skill-name/
├── SKILL.md          # บังคับ: YAML frontmatter และคำสั่ง Markdown
├── scripts/          # ตัวเลือก: สคริปต์พร้อมรัน (Python, Bash, JS)
├── references/       # ตัวเลือก: เอกสารอ้างอิงที่เปิดอ่านเฉพาะตอนใช้
└── assets/           # ตัวเลือก: template, รูปภาพ, หรือไฟล์ข้อมูล (schema, lookup table)
```

---

## Client ค้นหา Skill จากที่ไหนบ้าง

Client ที่รันบนเครื่องมักสแกนทั้งระดับโปรเจกต์ (Project-level) และระดับผู้ใช้ (User-level) โดยรองรับทั้งโฟลเดอร์เฉพาะของค่ายนั้นและโฟลเดอร์กลาง `.agents/skills/` เพื่อใช้ข้ามค่าย

| ขอบเขต | ตำแหน่ง | จุดประสงค์ |
|---|---|---|
| Project | `<project>/.agents/skills/` | ตำแหน่งกลาง ใช้ข้ามค่ายได้ |
| Project | `<project>/.<client>/skills/` | ตำแหน่งเฉพาะของแต่ละ client (เช่น `.claude/skills/`) |
| User | `~/.agents/skills/` | ตำแหน่งกลางระดับผู้ใช้ |
| User | `~/.<client>/skills/` | ตำแหน่งเฉพาะของแต่ละ client (เช่น `~/.claude/skills/`) |

- กฎการทับซ้อน (Precedence): หากมี skill ชื่อซ้ำกัน **Project-level จะทับ User-level เสมอ**
- ความปลอดภัย (Trust): Client มักถามหรือเช็กว่าโปรเจกต์นั้นเชื่อถือได้ก่อนโหลด project-level skills เพื่อกัน repo แปลกหน้าแอบฉีดคำสั่งอันตราย

---

## อ่านต่อในชุดนี้

- [[SKILL-Specification]]: สเปก YAML frontmatter, ข้อจำกัดของแต่ละฟิลด์, และรายละเอียดฝั่ง client
- [[Skill-Authoring-and-Evaluation]]: หลักการเขียน skill ให้คม, การจูน `description` ให้ trigger แม่น, และการทำ eval วัดผล
- [[Skill-Create-and-Validate]]: ขั้นตอนสร้างและตรวจความถูกต้องของ `SKILL.md`

## แหล่งอ้างอิง
- [Agent Skills Quickstart](https://agentskills.io/skill-creation/quickstart)
- [Agent Skills Specification](https://agentskills.io/specification)
- [Adding Skills Support (Client Implementation)](https://agentskills.io/client-implementation/adding-skills-support#where-to-scan)
- [Best Practices](https://agentskills.io/skill-creation/best-practices)
- [Optimizing Descriptions](https://agentskills.io/skill-creation/optimizing-descriptions)
- [Evaluating Skills](https://agentskills.io/skill-creation/evaluating-skills)
