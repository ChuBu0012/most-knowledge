---
title: Antigravity Agent Hooks
topic: agent-hooks
type: concept
status: published
updated: 2026-12-18
aliases:
  - Google Antigravity Hooks
  - Antigravity Lifecycle Hooks
tags: [ai, agent-hooks, antigravity, google]
---

# Antigravity (Google) Agent Hooks

เอกสารอ้างอิง: [Hooks | Antigravity Docs](https://antigravity.google/docs/hooks/)

## ภาพรวม

Antigravity มี hook events 6 ตัวที่แบ่งขอบเขตระหว่างการเรียก Model กับการเรียก Tool ออกจากกันชัดเจน

- `PreInvocation` และ `PostInvocation` คุมจังหวะก่อนและหลังการเรียก LLM ใช้เติม instruction, system message หรือสั่งหยุด loop ก่อนถึงโมเดล
- `PreToolUse` และ `PostToolUse` คุมจังหวะก่อนและหลังการเรียกเครื่องมือ (shell, file, MCP, browser)
- ใช้ชุด config เดียวกันได้ทั้งบน Antigravity App, CLI และ IDE ตรวจ hook ที่โหลดอยู่ด้วยคำสั่ง `/hooks` ใน CLI หรือเมนู `Customizations > Hooks` ใน IDE

---

## ที่อยู่ Config และ Handler

- Workspace level: `.agents/hooks.json`
- Global level: `~/.gemini/config/hooks.json` (ใช้ร่วมกันทั้ง App, CLI และ IDE)
- Plugin level: `hooks.json` ภายใน plugin ที่ติดตั้ง
- Handler: ปัจจุบันรองรับ `"type": "command"` มีค่า timeout เริ่มต้น 30 วินาที และปิด hook ชั่วคราวได้ด้วย `"enabled": false`

---

## Lifecycle Events ทั้ง 6 ตัว

| Event | จังหวะที่ทำงาน | Matcher | Output หลักที่คืนได้ |
|---|---|---|---|
| `SessionStart` | ครั้งเดียวเมื่อเริ่ม conversation ใหม่ ก่อนเรียก model รอบแรก | ไม่ใช้ | `injectSteps` เช่น `systemMessage` เพื่อเตรียม environment |
| `PreInvocation` | ก่อนเรียก model ทุกครั้ง (มี `invocationNum` และ `initialNumSteps`) | ไม่ใช้ | `injectSteps` (`systemMessage`, `userMessage`, `errorMessage`), `terminationBehavior: "terminate"` |
| `PostInvocation` | ทันทีหลัง model invocation จบแต่ละรอบ | ไม่ใช้ | `injectSteps`, `terminationBehavior` (`"force_continue"` หรือ `"terminate"`) |
| `PreToolUse` | ก่อนรัน tool (`toolCall.id`, `name`, `args`) | Regex ชื่อ tool | `decision` (6 ระดับ), `reason`, `overwrite` (แก้ `args`), `permissionOverrides` |
| `PostToolUse` | หลัง tool ทำงานเสร็จ (มี `error` หากพัง) | Regex ชื่อ tool | `{}` มักใช้รัน linter, formatter หรือเก็บ audit log |
| `Stop` | เมื่อ execution loop จบ (`terminationReason`, `fullyIdle`, `continuationActive`) | ไม่ใช้ | `decision: "continue"` พร้อม `reason` เพื่อสั่งให้ agent ทำงานต่อ |

---

## Contract และจุดต่างที่ต้องรู้

### 1. ใช้ `camelCase` ทั้งระบบ
ต่างจาก Claude และ Codex ที่ใช้ `snake_case` Antigravity ใช้ `camelCase` ทั้ง input และ output
- Common input fields: `conversationId`, `workspacePaths`, `transcriptPath`, `artifactDirectoryPath`, `modelName`, `lastUserInput`, `hookEventName`, `cwd`
- Tool payload: `toolCall.id`, `toolCall.name`, `toolCall.args` (ไม่ได้ใช้ชื่อ `tool_input`)

### 2. `PreToolUse` มี `decision` 6 แบบและแก้ Args ได้
- `"allow"`: ส่งต่อไปยัง hook ถัดไปหรือ policy ปกติ
- `"auto_approve"`: อนุมัติอัตโนมัติแทนการถามผู้ใช้ โดยยังเคารพกฎ explicit ที่ตั้งไว้
- `"deny"`: บล็อกทันที
- `"ask"`: ถามผู้ใช้ โดยเคารพค่า Always Allow เดิม
- `"force_ask"`: บังคับถามผู้ใช้ทุกครั้ง ไม่สน cache เดิม
- `"deny_unless_prior_grant"`: บล็อก เว้นแต่เคยได้รับสิทธิ์มาก่อน
- `overwrite`: ทำ shallow merge ทับ `toolCall.args` ก่อนรันจริง

### 3. Matcher ใช้ชื่อ Tool ปัจจุบันตรงๆ
- ตัวอย่างชื่อ tool: `run_command`, `read_file`, `write_file`, `edit_file`, `search_web`, `call_mcp_tool`, `mcp_<server>_<tool>`, `browser_.*`, `invoke_subagent`
- ไม่รองรับชื่อเก่าที่เลิกใช้แล้ว เช่น `view_file`, `write_to_file`, `replace_file_content`

### 4. การป้องกัน Context บวมและ Infinite Loop
- `PreInvocation` (`injectSteps`): `systemMessage` และ `userMessage` ที่แทรกเข้าไปจะค้างอยู่ใน conversation history ตลอด จึงควร inject เฉพาะเมื่อข้อมูลเปลี่ยน อย่าส่งข้อความเดิมซ้ำทุก turn
- `Stop` (`continuationActive`): ก่อนคืน `{"decision": "continue"}` ต้องเช็ก `continuationActive` หรือ `executionNum > 0` เสมอ เพื่อป้องกัน agent วน loop ไม่รู้จบ

---

## ลึกกว่านี้
- [[Agent-Hooks-Home|Agent Hooks]] (ภาพรวมและเปรียบเทียบ 3 ค่าย)
- [[Claude-Agent-Hooks]] · [[Codex-Agent-Hooks]]
