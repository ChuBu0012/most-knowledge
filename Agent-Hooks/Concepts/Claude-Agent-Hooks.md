---
title: Claude Agent Hooks
topic: agent-hooks
type: concept
status: published
updated: 2026-12-18
aliases:
  - Claude Code Hooks
  - Claude Agent SDK Hooks
tags: [ai, agent-hooks, claude, sdk]
---

# Claude Code และ Agent SDK Hooks

เอกสารอ้างอิง: [Intercept and control agent behavior with hooks](https://code.claude.com/docs/en/agent-sdk/hooks)

## ภาพรวม

Claude มีวิธีตั้งค่า Hooks 2 แบบ

1. Settings Hooks (ระดับ CLI และสภาพแวดล้อม): ตั้งค่าใน `~/.claude/settings.json` หรือ `.claude/settings.json` รองรับ handler แบบ `command`, `http`, `prompt` และ `agent`
2. Agent SDK Hooks (ระดับโค้ด Python และ TypeScript): ส่ง callback functions เข้าไปใน `ClaudeAgentOptions` ของ `query()` หรือ `ClaudeSDKClient` ได้โดยตรง ไม่ต้อง spawn shell process ทุกรอบ

> [!note] ข้อแตกต่างระหว่าง Python SDK กับ TypeScript SDK
> TypeScript SDK รองรับ hook events ครบกว่า Python SDK เช่น `SessionStart`, `SessionEnd`, `Setup`, `PostToolBatch`, `StopFailure` และ `WorktreeCreate` ใช้ได้เฉพาะใน TypeScript ส่วน Python SDK รองรับชุดหลักอย่าง `PreToolUse`, `PostToolUse`, `PostToolUseFailure`, `UserPromptSubmit`, `Stop`, `SubagentStart`, `SubagentStop`, `PreCompact`, `PermissionRequest` และ `Notification`

---

## Lifecycle Events ที่สำคัญ

ตารางนี้คัดเฉพาะ event กลุ่มที่ใช้งานบ่อยในทางปฏิบัติ

| กลุ่ม | Events | หน้าที่หลัก |
|---|---|---|
| Tool Lifecycle | `PreToolUse`, `PostToolUse`, `PostToolUseFailure`, `PostToolBatch` (TS) | บล็อกหรือแก้ input ก่อนรัน tool, ตรวจ output หลังรัน, จัดการ error, หรือเติม convention หลังจบทั้ง batch |
| Prompt | `UserPromptSubmit`, `UserPromptExpansion` (TS) | กรองหรือเติม context ให้ prompt, ดักจับ slash command หรือ MCP prompt ก่อนขยายตัว |
| Permission | `PermissionRequest`, `PermissionDenied` (TS) | สร้าง flow ขออนุมัติเอง, หรือบันทึก log และสั่ง retry เมื่อ Auto mode ปฏิเสธคำสั่ง |
| Execution และ Subagents | `Stop`, `StopFailure` (TS), `SubagentStart`, `SubagentStop` | คุมจังหวะจบ turn, แจ้งเตือนเมื่อ API error, ติดตามการทำงานของ subagent |
| Session และ Context | `SessionStart` (TS), `SessionEnd` (TS), `PreCompact`, `PostCompact` (TS) | เตรียมหรือเก็บกวาด resource, archive transcript ก่อนบีบอัด context |
| Model และ Workspace | `PreModelSwitch`, `PostModelSwitch`, `WorktreeCreate`, `WorktreeRemove`, `CwdChanged`, `FileChanged` (TS) | บล็อกหรือปรับคำแนะนำเมื่อสลับ model, สร้าง git worktree เอง, reload env เมื่อเปลี่ยนโฟลเดอร์ |

---

## Contract และจุดต่างที่ต้องรู้

### 1. รูปแบบ Input และ Output
- Input ใช้ `snake_case`: `session_id`, `cwd`, `hook_event_name`, `tool_name`, `tool_input` (และมี `agent_id` กับ `agent_type` เมื่อรันใน subagent)
- Output แยกเป็น 2 ชั้น:
  - Top-level: `systemMessage` สำหรับแสดงข้อความให้ผู้ใช้ และ `continue` (`continue_` ใน Python)
  - `hookSpecificOutput`: สำหรับคุมการทำงานของ event นั้น เช่นใน `PreToolUse` ใช้กำหนด `permissionDecision` (`"allow"`, `"deny"`, `"ask"`, `"defer"`), `permissionDecisionReason`, และ `updatedInput`

> [!tip] การใช้ `permissionDecision: "defer"` (เฉพาะ Claude SDK)
> ใช้หยุด turn ชั่วคราวพร้อม `stop_reason: "tool_deferred"` เพื่อให้ระบบภายนอกอย่าง human-in-the-loop UI กดอนุมัติแล้วค่อย resume ต่อทีหลังได้

### 2. Matcher และชื่อ Tool
- Matcher ใช้ regex เทียบกับชื่อ tool ในตัวของ Claude เช่น `Bash`, `Read`, `Write`, `Edit`, `Glob`, `Grep`, `WebFetch`, `Agent`
- MCP tools ใช้รูปแบบ `mcp__<server>__<action>`
- ใน `settings.json` ใส่ฟิลด์ `"if"` เพิ่มเพื่อกรองเงื่อนไขละเอียดขึ้นได้ เช่น `"if": "Bash(rm -rf *)"`

### 3. ปรับจาก Fail-open เป็น Fail-closed
- โดยค่าเริ่มต้น hook ที่ error หรือ timeout จะปล่อยผ่าน (fail-open) แต่ใน SDK ตั้งค่า `onFailure: "block"` (`on_failure` ใน Python) เพื่อบังคับบล็อก tool call ได้เมื่อ callback พัง

---

## ลึกกว่านี้
- [[Agent-Hooks-Home|Agent Hooks]] (ภาพรวมและเปรียบเทียบ 3 ค่าย)
- [[Codex-Agent-Hooks]] · [[Antigravity-Agent-Hooks]]
