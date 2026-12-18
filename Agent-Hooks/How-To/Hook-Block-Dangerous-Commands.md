---
title: "How-To: สร้าง Hook บล็อกคำสั่งอันตราย (rm -rf)"
topic: agent-hooks
type: how-to
status: published
updated: 2026-12-18
aliases:
  - agent hook block rm -rf
  - pretooluse hook example
  - ป้องกันคำสั่งอันตรายด้วย hook
tags: [ai, agent-hooks, how-to, security]
---

# สร้าง Hook บล็อกคำสั่งอันตราย (`rm -rf`)

**ใช้เมื่อ:** ต้องการสร้างด่านตรวจเพื่อบล็อกคำสั่ง shell อันตรายก่อนที่ AI Agent จะรันจริง

## ขั้นตอน (💻 เครื่องเรา)

### 1. สร้าง Script ตรวจคำสั่ง

สำหรับ Antigravity สร้างไฟล์ `.agents/hooks/block-rm.sh` (ใช้ `camelCase` `.toolCall.args.CommandLine`):
```bash
#!/bin/bash
CMD=$(jq -r '.toolCall.args.CommandLine // ""')
if echo "$CMD" | grep -q 'rm -rf'; then
  jq -n '{ decision: "deny", reason: "Destructive rm -rf command blocked" }'
fi
```

สำหรับ Claude Code หรือ Codex สร้างไฟล์ `.claude/hooks/block-rm.sh` หรือ `.codex/hooks/block-rm.sh` (ใช้ `snake_case` `.tool_input.command`):
```bash
#!/bin/bash
CMD=$(jq -r '.tool_input.command // ""')
if echo "$CMD" | grep -q 'rm -rf'; then
  # Claude Code ใช้ hookSpecificOutput; Codex ใช้ top-level permissionDecision: "deny"
  jq -n '{
    hookSpecificOutput: {
      hookEventName: "PreToolUse",
      permissionDecision: "deny",
      permissionDecisionReason: "Destructive rm -rf command blocked"
    }
  }'
fi
```

ให้สิทธิ์รันไฟล์:
```bash
chmod +x .agents/hooks/block-rm.sh
```

### 2. ผูก Hook ใน Config ตามค่ายที่ใช้

- Antigravity (`.agents/hooks.json`):
```json
{
  "safety-gate": {
    "PreToolUse": [
      {
        "matcher": "run_command",
        "hooks": [{ "type": "command", "command": "./.agents/hooks/block-rm.sh" }]
      }
    ]
  }
}
```

- Claude Code (`~/.claude/settings.json`):
```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [{ "type": "command", "command": "$CLAUDE_PROJECT_DIR/.claude/hooks/block-rm.sh" }]
      }
    ]
  }
}
```

- Codex (`~/.codex/hooks.json` หลังแก้ให้รัน `/hooks` เพื่อกด trust):
```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [{ "type": "command", "command": "/usr/local/bin/block-rm.sh", "timeout": 30 }]
      }
    ]
  }
}
```

## ตรวจว่าสำเร็จ

1. ทดสอบส่ง JSON เข้า script ตรงๆ (Antigravity):
```bash
echo '{"toolCall":{"name":"run_command","args":{"CommandLine":"rm -rf /tmp/test"}}}' | ./.agents/hooks/block-rm.sh
```
ต้องได้ผลลัพธ์ `{"decision": "deny", "reason": "..."}`
2. ใน Antigravity CLI หรือ Codex CLI พิมพ์ `/hooks` เพื่อตรวจว่า hook โหลดและทำงานอยู่

## ถ้าไม่ได้

- Hook ไม่ทำงานใน Codex ให้เปิด `/hooks` แล้วกด trust hook ใหม่ เพราะ Codex บังคับ re-trust ทุกครั้งที่ hash ไฟล์เปลี่ยน
- Script error แล้ว Agent ยังรันต่อ เป็นพฤติกรรมปกติ (fail-open) ให้เช็กว่าเครื่องมี `jq` (`which jq`) และไฟล์มีสิทธิ์ `+x`

## ลึกกว่านี้

[[Agent-Hooks-Home|Agent Hooks]] · [[Antigravity-Agent-Hooks]] · [[Claude-Agent-Hooks]] · [[Codex-Agent-Hooks]]
