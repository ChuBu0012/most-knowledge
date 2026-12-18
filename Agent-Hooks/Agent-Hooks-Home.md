---
title: Agent Hooks
topic: agent-hooks
type: hub
status: published
updated: 2026-12-18
aliases:
  - Agents Hook Knowledge
  - AI Agent Hooks
  - Lifecycle Hooks
  - agent hooks
  - agent hooks home
tags: [ai, agent-hooks, concept, hub]
---

# Agent Hooks

Agent Hook คือโค้ดหรือสคริปต์ที่ผู้ใช้กำหนดเอง (เช่น shell script, HTTP endpoint, MCP tool หรือ callback function) เพื่อแทรกเข้าไปทำงานตามจุดต่างๆ ใน execution loop ของ AI Agent เช่น ก่อนเรียก tool, หลังแก้ไฟล์, ก่อนส่ง prompt ให้โมเดล หรือตอนจบรอบการทำงาน

ตัว hook จะได้รับข้อมูลเหตุการณ์เป็น JSON และส่งค่ากลับเพื่อตัดสินใจว่าจะปล่อยผ่าน, บล็อก, แก้ไข input หรือเติมข้อมูลเพิ่มเข้าไปในบทสนทนา

---

## ปัญหาก่อนมี Hooks

1. Network Gateway มองไม่เห็นงานในเครื่อง
   เดิมทีมวิศวกรใช้ LLM Gateway หรือ Proxy (เช่น LiteLLM, OpenRouter) ดัก traffic ที่ส่งออกนอกเครือข่าย แต่พอ coding agent หันมารัน shell (`Bash` หรือ `run_command`), แก้ไฟล์ในเครื่อง และเรียก local MCP server งานเหล่านี้เกิดขึ้นในเครื่องทั้งหมด Proxy ภายนอกจึงมองไม่เห็นและควบคุมไม่ได้
2. พึ่ง System Prompt อย่างเดียวไม่ได้
   กฎใน `AGENTS.md` หรือ `CLAUDE.md` เป็นแค่คำแนะนำ โมเดลอาจหลุดหรือลืมเมื่อ context ยาวขึ้น Hooks เปลี่ยนกฎสำคัญให้เป็นการตรวจด้วยโค้ดที่ผลลัพธ์แน่นอนกว่า
3. ขาด Audit Trail ระดับ Action
   Log การทำงานกระจัดกระจายอยู่บนเครื่องนักพัฒนาแต่ละคน ทำให้รวมข้อมูลกลางเพื่อตรวจสอบย้อนหลังได้ยากว่า session ไหนแตะไฟล์สำคัญหรือรันคำสั่งอะไรไปบ้าง

---

## มีไว้เพื่ออะไร

| กลุ่มงาน | ตัวอย่างการใช้งาน | Event ที่ใช้บ่อย |
|---|---|---|
| 1. บังคับใช้ Policy แบบ Real-time | บล็อก `rm -rf`, ห้ามแก้ไฟล์ `.env`, กรอง secret หรือ PII ก่อนส่งออก, ขอคนอนุมัติก่อนแตะ production database | `PreToolUse`, `UserPromptSubmit` |
| 2. เก็บ Log และ Audit | ส่งทุก prompt, tool call และ transcript เข้า SIEM หรือระบบ analytics กลาง | `PostToolUse`, `Stop`, `SessionEnd` |
| 3. ตรวจคุณภาพและความปลอดภัยโค้ด | รัน formatter (`prettier`), linter หรือ SAST (`semgrep`) หลังแก้ไฟล์, เช็ก test ก่อน agent หยุดทำงาน | `PostToolUse`, `Stop` |
| 4. ทำ Automation ใน Workflow | เติม `git status` หรือข้อมูล sprint ตอนเริ่ม session, ส่งแจ้งเตือน Slack เมื่องานยาวเสร็จ | `SessionStart`, `Notification`, `Stop` |

---

## หลักการทำงานร่วมกัน

ทุกแพลตฟอร์มทำงานตามลำดับเดียวกัน

1. Event เกิดขึ้นใน agent loop
2. Matcher กรองเป้าหมาย เช่น ชื่อ tool `Bash` หรือ `Write|Edit`
3. Handler รับ JSON payload ทาง stdin หรือ function argument
4. Handler คืนค่า JSON decision กลับไป เพื่อสั่งให้อนุญาต, บล็อกพร้อมส่งเหตุผลกลับให้ agent, แก้ไข input, หรือเติม context
5. หาก hook error หรือ timeout ระบบจะปล่อยผ่าน (fail-open) เพื่อไม่ให้ agent หยุดชะงัก ยกเว้นกรณีที่ตั้งค่าให้บล็อกเมื่อพังโดยเฉพาะ เช่น `onFailure: "block"` ใน Claude SDK

> [!important] 5 Events หลักที่ครอบคลุมงานส่วนใหญ่
> แม้บางค่ายจะมี event ให้เลือกหลายสิบตัว แต่ในทางปฏิบัติแค่ 5 จุดนี้ก็เพียงพอสำหรับงาน governance และ automation เกือบทั้งหมด
> 1. `SessionStart` ใช้เตรียม environment หรือเติม context ครั้งแรก
> 2. `UserPromptSubmit` หรือ `PreInvocation` ใช้ตรวจและกรองข้อมูลขาเข้าก่อนถึงโมเดล
> 3. `PreToolUse` ใช้ตรวจคำสั่งขาออกก่อนรัน shell, แก้ไฟล์ หรือเรียก MCP
> 4. `PostToolUse` ใช้ตรวจผลลัพธ์ เช่น ป้องกันข้อมูลจาก `cat .env` หลุดเข้า context หรือรัน linter และ formatter
> 5. `Stop` หรือ `SessionEnd` ใช้เป็นด่านตรวจก่อนจบรอบ และส่ง transcript ไปเก็บ

---

## ข้อจำกัดเมื่อใช้ระดับทีมหรือองค์กร

อ้างอิงจาก [Speakeasy: AI Agent Hooks](https://www.speakeasy.com/resources/ai-agent-hooks) เมื่อขยายการใช้งานจากเครื่องเดียวไปทั้งทีมมักเจอ 3 ปัญหา

1. รูปแบบต่างกันข้ามค่าย: ชื่อ event, รูปแบบตัวพิมพ์ (`snake_case` กับ `camelCase`) และโครงสร้าง JSON ที่ส่งกลับไม่เหมือนกัน ทำให้เขียน script เดียวใช้ข้ามค่ายตรงๆ ไม่ได้
2. การแจกจ่าย config ในองค์กร: การตั้งค่า hook และจัดการ credential ให้ครบทุกเครื่องต้องอาศัย plugin system หรือ MDM (เช่น Jamf, Intune) ไม่อย่างนั้นจะเกิดช่องโหว่จากเครื่องที่ไม่ได้ติดตั้ง
3. การวิเคราะห์ข้อมูลย้อนหลัง: ปริมาณ transcript จากทั้งองค์กรมีขนาดใหญ่เกินกว่าจะโยนเข้า SIEM ธรรมดาแบบดิบๆ ต้องมีระบบจัดเก็บและ query ที่รองรับโครงสร้าง session

---

## เปรียบเทียบ 3 แพลตฟอร์ม

| หัวข้อ | [[Claude-Agent-Hooks\|Claude Code / SDK]] | [[Codex-Agent-Hooks\|Codex (OpenAI)]] | [[Antigravity-Agent-Hooks\|Antigravity (Google)]] |
|---|---|---|---|
| รูปแบบการตั้งค่า | `settings.json` (CLI) และ code callbacks (Python/TS SDK) | `hooks.json`, `config.toml`, `requirements.toml` | `hooks.json` ใน `.agents/` หรือ `~/.gemini/config/` |
| Handler ที่รองรับ | `command`, `http`, `prompt`, `agent`, SDK callback | `command`, `mcp_tool` (`prompt` และ `agent` ถูก skip) | `command` |
| Naming และ Payload | `snake_case` และห่อ decision ใน `hookSpecificOutput` | `snake_case` และใช้ top-level หรือ `hookSpecificOutput` | `camelCase` ทั้งหมด เช่น `toolCall`, `hookEventName` |
| จุดเด่นเฉพาะตัว | แยก event ละเอียด, มี `defer`, ปรับ `onFailure: "block"` ได้ | Trust hash model (`/hooks`), `mcp_tool` hook, `Interrupt`, `Pre/PostModelRequest` | แยก `PreInvocation` และ `PostInvocation` ระดับ model call ชัดเจน, มี `decision` 6 แบบ |
| จุดที่ต้องระวัง | หลาย event ใน SDK ใช้ได้เฉพาะ TypeScript | `PreToolUse` ไม่รองรับ `continue` หรือ `stopReason`; `Interrupt` และ `SessionEnd` timeout สั้น (1 ถึง 3 วินาที) | `injectSteps` ค้างใน history ตลอด, `Stop` ต้องเช็ก `continuationActive` กัน loop |

### อ่านรายละเอียดแยกตามแพลตฟอร์ม
- [[Claude-Agent-Hooks]] (Claude Code CLI และ Agent SDK)
- [[Codex-Agent-Hooks]] (OpenAI Codex CLI และ Cloud Work)
- [[Antigravity-Agent-Hooks]] (Google Antigravity App, CLI และ IDE)

---

## นำไปใช้จริง

- [[Hook-Block-Dangerous-Commands|สร้าง Hook บล็อกคำสั่งอันตราย (rm -rf) ข้ามค่าย]]

## แหล่งอ้างอิง
- [Speakeasy: What are AI agent hooks?](https://www.speakeasy.com/resources/ai-agent-hooks)
- [Claude Code: Agent SDK Hooks](https://code.claude.com/docs/en/agent-sdk/hooks)
- [Google Antigravity: Hooks](https://antigravity.google/docs/hooks/)
- [OpenAI ChatGPT / Codex: Hooks](https://learn.chatgpt.com/docs/hooks)
