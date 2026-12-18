---
title: Codex Agent Hooks
topic: agent-hooks
type: concept
status: published
updated: 2026-12-18
aliases:
  - OpenAI Codex Hooks
  - ChatGPT Learn Hooks
tags: [ai, agent-hooks, codex, openai]
---

# Codex (OpenAI) Agent Hooks

เอกสารอ้างอิง: [Hooks | ChatGPT Learn](https://learn.chatgpt.com/docs/hooks)

## ภาพรวม

Codex เน้นระบบตรวจสอบความน่าเชื่อถือของ hook และการควบคุมระดับองค์กร

1. Review และ Trust Model: non-managed hook ทุกตัวจะยังไม่ทำงานจนกว่าผู้ใช้จะเปิดดูและกด trust ผ่านคำสั่ง `/hooks` โดย Codex จะจำค่า hash ของ hook definition ไว้ ถ้าไฟล์ถูกแก้ไขจน hash เปลี่ยน ระบบจะระงับการทำงานและให้ review ใหม่
2. Managed Hooks ผ่าน `requirements.toml`: ผู้ดูแลระบบบังคับใช้ hook จาก MDM หรือเครื่องส่วนกลางได้ (`allow_managed_hooks_only = true`) โดยผู้ใช้ไม่สามารถปิดหรือแก้ไขได้
3. รวมทุก Tool ไว้ใน `PreToolUse` และ `PostToolUse`: Codex ส่งทั้ง shell, file edit และ MCP tool ผ่าน event เดียวกัน แล้วใช้ `matcher` แยกเป้าหมาย

---

## ที่อยู่ Config และ Handler

- ตำแหน่ง Config (โหลดรวมกันทุกชั้นที่มี ไม่ควรประกาศซ้ำทั้งใน `hooks.json` และ `config.toml` ในชั้นเดียวกัน):
  - Project (เฉพาะ Trusted project): `.codex/hooks.json`
  - User: `~/.codex/hooks.json` หรือ `$CODEX_HOME/hooks.json`
  - System และ Managed: `/etc/codex/hooks.json` หรือ `[hooks]` ใน `requirements.toml`
  - Plugin: `hooks/hooks.json` ใน plugin
- Handler ที่รองรับ:
  - `"command"`: รัน shell script ค่า timeout เริ่มต้นคือ 600 วินาที ยกเว้น `SessionEnd` และ `Interrupt`
  - `"mcp_tool"`: เรียก tool บน MCP server ที่เชื่อมต่ออยู่แล้วโดยตรง รองรับ template `${tool_input.file_path}` รันแบบ synchronous และไม่ trigger hook ซ้อน
  - `"prompt"` และ `"agent"` ถูก parse แต่ยังข้ามการทำงานในเวอร์ชันปัจจุบัน
- Background Mode: ใส่ `"async": true` ใน command hook เพื่อสั่งรันเบื้องหลังโดยไม่บล็อก turn

---

## Lifecycle Events ที่สำคัญ

| ช่วงเวลา | Events | รายละเอียด |
|---|---|---|
| Session และ Subagent | `SessionStart`, `SessionEnd`, `SubagentStart`, `SubagentStop` | `SessionEnd` รันเฉพาะ main thread ไม่รันใน subagent และจำกัด timeout ที่ 1 ถึง 3 วินาที |
| Prompt และ Compaction | `UserPromptSubmit`, `PreCompact`, `PostCompact` | ตรวจหรือเติม context ให้ prompt และจัดการช่วงสรุปบทสนทนา |
| Tool Lifecycle | `PreToolUse`, `PermissionRequest`, `PostToolUse` | ตรวจ, ขออนุมัติ, และตรวจผลลัพธ์หลังรัน tool |
| Model Request | `PreModelRequest`, `PostModelRequest` | ใช้สำหรับเก็บ log เท่านั้น (`model`, `turn_id`, `status`, `token_usage`) ไม่สามารถแก้ context หรือบล็อก request ได้ |
| Stop และ Interrupt | `Stop`, `Interrupt` | `Interrupt` ทำงานเมื่อผู้ใช้กดหยุดกลาง turn (เฉพาะ main thread, timeout 1 ถึง 3 วินาที) ใช้บันทึก audit หรือเก็บกวาดงาน |

---

## Contract และจุดต่างที่ต้องรู้

### 1. รูปแบบ Input และ Output
- Input ใช้ `snake_case`: `session_id`, `transcript_path`, `cwd`, `hook_event_name`, `model` (เฉพาะ Codex), `permission_mode`, และ `turn_id` สำหรับ turn-scoped hooks
- Output รองรับ `systemMessage`, `continue`, `stopReason` และฟิลด์ decision ตามแต่ละ event เช่น `permissionDecision: "deny"` ใน `PreToolUse`
- ฟิลด์ `additionalContextLimit` ใช้จำกัดขนาดข้อความที่ส่งเข้า model หากเกิน Codex จะบันทึกข้อความเต็มลง disk แล้วส่งเฉพาะ preview สั้นๆ ให้โมเดลแทน

### 2. ข้อจำกัดที่มักพลาด
- `PreToolUse` และ `PermissionRequest` ไม่รองรับ `continue` หรือ `stopReason` ถ้า hook คืนฟิลด์เหล่านี้กลับมา Codex จะถือว่า hook พัง แจ้ง error แล้วปล่อยให้ tool รันต่อ
- ควรใช้ `$(git rev-parse --show-toplevel)` ใน path ของ repo-local hooks เพราะ Codex อาจถูกเรียกใช้งานจาก subdirectory

---

## ลึกกว่านี้
- [[Agent-Hooks-Home|Agent Hooks]] (ภาพรวมและเปรียบเทียบ 3 ค่าย)
- [[Claude-Agent-Hooks]] · [[Antigravity-Agent-Hooks]]
