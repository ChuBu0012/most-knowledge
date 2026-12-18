---
title: Knowledge Base Start Here
tags: [knowledge-base, start-here, navigation]
type: hub
status: published
---

# เริ่มตรงนี้: อยากทำอะไร?

> กำลังเลือก technology หรือเรียนรู้ภาพรวม → [[Technical-Knowledge/00-Home/Home|Technical Knowledge Home]] · [[Technical-Knowledge/00-Home/Technology-Index|Technology Index]]

> หาไม่เจอ → กด `Cmd+O` แล้วพิมพ์สิ่งที่นึกออก (เช่น "public key", "conflict", "render")
> ทุกหน้า How-To ตั้งชื่อเล่นภาษาไทย/อังกฤษไว้แล้ว

## Linux / Shell

| อยากทำ | เปิด |
|---|---|
| ดูข้อมูลเครื่อง (ชื่อ, OS, Kernel, CPU, RAM, Disk) | [[Linux-Check-System-Info]] |
| เปลี่ยนชื่อเครื่อง | [[Linux-Change-Hostname]] |
| ตั้ง alias / ตัวแปรให้ถาวร (ใส่ `.bashrc` หรือ `.profile`?) | [[Linux-Add-Alias-and-Env-Var]] |
| เพิ่มโฟลเดอร์เข้า PATH | [[Linux-Add-to-PATH]] |
| ใน Terminal ได้ แต่ script / ssh / cron ไม่ได้ | [[Linux-Fix-Command-Not-Found-in-Script]] |
| เช็กว่าอยู่ใน shell อะไร แบบไหน | [[Linux-Check-Shell-Type]] |
| ค้นคำสั่ง + option ที่ใช้บ่อย | [[Linux-Command-Cheatsheet]] |

## SSH

| อยากทำ | เปิด |
|---|---|
| ติดตั้ง / เปิด SSH Server บนเครื่องใหม่ | [[SSH-Install-and-Enable-Server]] |
| สร้าง SSH Key | [[SSH-Create-Key]] |
| **ใส่ Public Key ให้ Server (เข้าแบบไม่ใช้ Password)** | [[SSH-Add-Public-Key-to-Server]] |
| ตั้งชื่อเล่น Server (`ssh lab`) | [[SSH-Setup-Config-Alias]] |
| ปิด Login ด้วย Password | [[SSH-Disable-Password-Login]] |
| ถอน Key ออก (เครื่องหาย) | [[SSH-Remove-or-Revoke-Key]] |
| ใช้ Key กับ GitHub | [[SSH-Use-Key-with-GitHub]] |
| ส่ง / ดึงไฟล์ | [[SSH-Copy-Files]] |
| ต่อ Database / เว็บบน Server ผ่าน Tunnel | [[SSH-Tunnel-to-Remote-Service]] |
| แก้ `Permission denied (publickey)` | [[SSH-Fix-Permission-Denied-Publickey]] |
| แก้ `REMOTE HOST IDENTIFICATION HAS CHANGED` | [[SSH-Fix-Host-Key-Changed]] |
| ค้นคำสั่ง | [[SSH-Command-Reference-and-Cheatsheet]] |

## Git

| อยากทำ | เปิด |
|---|---|
| เริ่มงานใหม่ → Commit → เปิด PR | [[Git-Feature-Branch-to-PR]] |
| เอาโปรเจกต์ขึ้น GitHub ครั้งแรก | [[Git-Push-New-Project-to-GitHub]] |
| ย้อน / แก้ Commit ล่าสุด | [[Git-Undo-Last-Commit]] |
| ทิ้งสิ่งที่แก้ไว้ | [[Git-Discard-Changes]] |
| พักงานแล้วสลับ Branch | [[Git-Stash-and-Switch]] |
| แก้ Conflict | [[Git-Fix-Merge-Conflict]] |
| แก้ Push ถูก Rejected | [[Git-Fix-Push-Rejected]] |
| กู้งานที่หาย | [[Git-Recover-Lost-Work]] |
| `.gitignore` ไม่ทำงาน / Secret หลุด | [[Git-Stop-Tracking-File]] |
| ค้นคำสั่ง | [[Git-Command-Cheatsheet]] |

## Code-Generated Animation

ภาพรวมทั้งชุด: [[Code-Generated Animation/README|Code-Generated Animation Home]]


| อยากทำ | เปิด |
|---|---|
| เตรียมเครื่อง + สร้างโปรเจกต์ใหม่ | [[Anim-Setup-New-Project]] |
| สั่ง Claude ทำวิดีโอจนได้ MP4 | [[Anim-Make-Video-with-Claude]] |
| ตรวจงาน + เรนเดอร์ | [[Anim-Check-and-Render]] |
| วิดีโอมีปัญหา | [[Anim-Fix-Common-Problems]] |

## JEV (System One Model)

ภาพรวมทั้งชุด: [[JEV/README|JEV Knowledge Home]]

| อยากทำ | เปิด |
|---|---|
| ตั้งค่าโปรเจกต์, API Key และเปิด Playground | [[JEV-Setup-Project-and-Key]] |
| คัดแยกข้อมูลและส่งต่อตาม `confidence` | [[JEV-Classify-and-Route-with-Confidence]] |
| สร้างด่านตรวจคำสั่ง AI Agent (`Allow / Confirm / Block`) | [[JEV-Build-Agent-Guardrail]] |
| ทำ Browser Automation ด้วย Playwright + JEV | [[JEV-Browser-Pilot-with-Playwright]] |
| สร้าง Pipeline คัดกรองและให้คะแนนหลายมิติ | [[JEV-Composite-Scoring-Pipeline]] |
| หาพิกัดวัตถุในรูปภาพ (`image` + `box`) | [[JEV-Locate-Objects-with-Box]] |
| ค้น Syntax และ Threshold ของ `@typesafe-ai/sdk` | [[JEV-SDK-Cheatsheet]] |

## Multi-Agent Modes

ภาพรวมทั้งชุด: [[Multi-Agent-Modes/Multi-Agent Modes|Multi-Agent Modes Home]]

| อยากทำ / รู้ | เปิด |
|---|---|
| เปรียบเทียบ Orchestrator, Sub-agents, Swarm และเกณฑ์การเลือกใช้ | [[Multi-Agent-Modes/Multi-Agent Modes\|Multi-Agent Modes]] |
| คุมลำดับงานด้วยโค้ด / สคริปต์ (Fan-out & Pipeline) | [[Orchestrator]] |
| แตกงานย่อยแบบ Parent/Child เพื่อแยก Context | [[Sub-agents]] |
| ทำงานขนานกันผ่าน Shared Message Board (`/swarm`) | [[Swarm]] |
| ทีม Autonomous End-to-End พร้อม Interview & Gate (`/teamwork`) | [[Teamwork]] |
| โหมดคิดเชิงลึก & ตรวจเข้มสำหรับ Coder / Investigator (`/boost`) | [[Boost]] |
| ดูตัวอย่างการทำงานจริง `/swarm` โปรเจกต์ URL Shortener | [[Swarm-URL-Shortener]] |
| ดูตัวอย่างการทำงานจริง `/teamwork` โปรเจกต์ URL Shortener | [[Teamwork-URL-Shortener]] |
| ดูตัวอย่าง Use Case ของ Orchestrator (Fan-out & Pipeline) | [[Orchestrator-Use-Cases]] |
| ดูตัวอย่าง Use Case ของ Sub-agents (Research, Review, Browser) | [[Sub-agents-Use-Cases]] |

## Agent Hooks

ภาพรวมทั้งชุด: [[Agent-Hooks/Agent Hooks|Agent Hooks Home]]

| อยากทำ / รู้ | เปิด |
|---|---|
| เข้าใจ Concept กลางของ Agent Hooks (คืออะไร, ปัญหาก่อนใช้, 4 Use Cases) | [[Agent-Hooks/Agent Hooks\|Agent Hooks]] |
| เปรียบเทียบ Hooks ของ Claude Code / Agent SDK | [[Claude-Agent-Hooks]] |
| เปรียบเทียบ Hooks ของ Codex (OpenAI) | [[Codex-Agent-Hooks]] |
| เปรียบเทียบ Hooks ของ Antigravity (Google) | [[Antigravity-Agent-Hooks]] |
| สร้าง Hook บล็อกคำสั่งอันตราย (`rm -rf`) ข้ามค่าย | [[Hook-Block-Dangerous-Commands]] |

## Agent Skills

ภาพรวมทั้งชุด: [[Agent-Skills/Agent Skills|Agent Skills Home]]

| อยากทำ / รู้ | เปิด |
|---|---|
| เข้าใจ Concept กลางของ Agent Skills (Progressive Disclosure, โครงสร้าง, Discovery) | [[Agent-Skills/Agent Skills\|Agent Skills]] |
| ดูสเปก `SKILL.md` Frontmatter และกลไกการทำงานฝั่ง Client | [[SKILL-Specification]] |
| หลักการเขียน Skill, การปรับ `description` และวิธีทำ Eval วัดผล | [[Skill-Authoring-and-Evaluation]] |
| สร้างและตรวจสอบ Agent Skill (`SKILL.md`) ใหม่ | [[Skill-Create-and-Validate]] |

## AI Agent Engineering

ภาพรวมทั้งชุด (Groups 1–14): [[AI-Agent-Engineering/README|AI Agent Engineering Overview]]

| อยากทำ / รู้ | เปิด |
|---|---|
| จัด Context Window, แก้ Lost in the Middle, ตั้ง Agentic RAG และออกแบบ Memory | [[Agent-Design-Context-RAG-Memory]] |
| เลือก Planning Strategy (Workflow / ReAct / LATS) และตัดสินใจ Single vs Multi-Agent | [[Agent-Choose-Planning-and-MultiAgent]] |
| วาง Security Guardrails (OWASP ASI), Least Privilege, Sandbox และระบบ HITL | [[Agent-Harden-Security-and-HITL]] |
| วางระบบ Eval (Trajectory + Regression), คุม GCA Loop Budget และ Optimize ด้วย DSPy | [[Agent-Evaluate-and-Optimize-Loop]] |

---

## อยากรู้ว่ามันทำงานยังไง

ทุกหน้า How-To มีหัวข้อ **"ลึกกว่านี้"** ท้ายหน้า ชี้ไปบทอธิบายที่เกี่ยวข้อง หรือเริ่มจากแผนที่ของแต่ละเรื่อง:

- Linux → [[Linux-Knowledge-Base/README|Linux: แผนที่ความรู้]]
- SSH → [[SSH-Knowledge-Base/README|SSH: แผนที่ความรู้]]
- Git → [[Git-Knowledge-Base/README|Git: แผนที่ความรู้]] · [[Git-Learning-Roadmap]]
- Animation → [[00 - Code-Generated Animation]]
- JEV → [[JEV/README|JEV: แผนที่ความรู้]] · [[00 - JEV System One Overview]]
- Multi-Agent → [[Multi-Agent-Modes/Multi-Agent Modes|Multi-Agent: แผนที่ความรู้]]
- AI Agent Engineering → [[AI-Agent-Engineering/README|AI Agent Engineering: แผนที่ความรู้]] · [[Agent-Foundation-Context-RAG-Memory|Groups 1–4]] · [[Agent-Execution-Planning-Verification|Groups 5–7]] · [[Agent-Production-HITL-Eval-GCA|Groups 8–12]] · [[Agent-Security-and-Optimization|Groups 13–14]]
