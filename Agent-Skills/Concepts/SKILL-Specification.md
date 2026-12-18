---
title: "SKILL.md Specification & Client Implementation"
topic: agent-skills
type: concept
status: published
updated: 2026-12-18
aliases:
  - Agent Skills Spec
  - SKILL.md Frontmatter
tags: [ai, agent-skills, spec, reference]
---

# สเปก `SKILL.md` และการทำงานฝั่ง Client

เอกสารอ้างอิง: [Specification](https://agentskills.io/specification) และ [Adding Skills Support](https://agentskills.io/client-implementation/adding-skills-support)

---

## 1. โครงสร้างไฟล์ `SKILL.md`

ไฟล์ `SKILL.md` ประกอบด้วย 2 ส่วน:
1. YAML frontmatter คั่นด้วย `---`
2. เนื้อหา Markdown สำหรับบอกขั้นตอน, ตัวอย่าง input/output, และ edge cases

### ตาราง Frontmatter Fields

| ฟิลด์ | บังคับ | ข้อกำหนดและรายละเอียด |
|---|---|---|
| `name` | ใช่ | ยาว 1 ถึง 64 ตัวอักษร ใช้ได้เฉพาะตัวพิมพ์เล็ก (`a-z`), ตัวเลข (`0-9`) และ `-` ห้ามขึ้นต้นหรือลงท้ายด้วย `-` ห้ามมี `--` ติดกัน และ **ต้องตรงกับชื่อโฟลเดอร์แม่** |
| `description` | ใช่ | ยาว 1 ถึง 1,024 ตัวอักษร ห้ามว่าง ต้องบอกทั้ง **สิ่งที่ skill ทำ** และ **จังหวะที่ควรใช้** พร้อมคำสำคัญสำหรับจับคู่ |
| `license` | ไม่ | ชื่อ license หรือชื่อไฟล์ license ที่แนบมา (ควรเขียนให้สั้น) |
| `compatibility` | ไม่ | ยาว 1 ถึง 500 ตัวอักษร ใส่เฉพาะเมื่อมีข้อจำกัดสภาพแวดล้อม เช่น ต้องใช้ Docker, Python 3.14+ หรือต้องต่อเน็ต |
| `metadata` | ไม่ | Key-value map ที่ทั้ง key และ value เป็น string เช่น `author`, `version` |
| `allowed-tools` | ไม่ | รายการ tool ที่อนุญาตล่วงหน้า คั่นด้วยเว้นวรรค เช่น `Bash(git:*) Read` (ยังเป็น experimental แต่ละ client รองรับไม่เท่ากัน) |

### Client Extended Frontmatter (ส่วนเสริมของ Client)

นอกจากสเปกกลางของ `agentskills.io` แล้ว client อย่าง Claude Code หรือ Antigravity รองรับฟิลด์เสริมเพื่อคุมการเรียกใช้ (หากต้องการให้ skill พกพาข้ามทุก client ได้ ควรใช้เฉพาะฟิลด์มาตรฐานด้านบนเป็นหลัก):

| ฟิลด์ | ค่าเริ่มต้น | หน้าที่และการใช้งาน |
|---|---|---|
| `disable-model-invocation` | `false` | ตั้งเป็น `true` เพื่อไม่ให้โมเดลเรียก skill นี้เองอัตโนมัติ (ตัดออกจาก Tier 1 catalog, ไม่ preload เข้า subagent และไม่รันใน scheduled task) ผู้ใช้ยังเรียกตรงๆ ผ่าน `/skill-name` หรือ `$skill-name` ได้ เหมาะกับคำสั่งที่มี side effect เช่น `/deploy` |
| `user-invocable` | `true` | ตั้งเป็น `false` เพื่อซ่อนจากเมนู `/` ให้โมเดลเป็นฝ่ายเรียกใช้เองเท่านั้น เหมาะกับ background knowledge ที่ผู้ใช้ไม่ควรสั่งรันตรงๆ |
| `when_to_use` | ไม่มี | ตัวอย่างประโยคหรือเงื่อนไขเสริมว่าเมื่อไรควรเรียก skill โดย client จะนำไปต่อท้าย `description` ใน catalog |
| `argument-hint` | ไม่มี | ข้อความใบ้รูปแบบ argument ตอน autocomplete เช่น `[issue-number]` หรือ `[filename] [format]` |
| `arguments` | ไม่มี | ชื่อตัวแปรสำหรับรับค่าตามลำดับตำแหน่งเพื่อนำไปแทนที่ใน `$name` |

### ตัวอย่าง Valid กับ Invalid

- `name` ที่ถูกต้อง: `pdf-processing`, `data-analysis`, `code-review`
- `name` ที่ผิดสเปก: `PDF-Processing` (มีตัวพิมพ์ใหญ่), `-pdf` (ขึ้นต้นด้วย `-`), `pdf--processing` (ขีดติดกัน)
- `description` ที่ดี: `Extracts text and tables from PDF files, fills PDF forms, and merges multiple PDFs. Use when working with PDF documents or when the user mentions PDFs, forms, or document extraction.`
- `description` ที่แย่: `Helps with PDFs.`

### กฎการอ้างอิงไฟล์เสริม
- ใช้ relative path จาก root ของ skill เช่น `[the reference guide](references/REFERENCE.md)` หรือ `scripts/extract.py`
- อ้างอิงลึกแค่ชั้นเดียวจาก `SKILL.md` หลีกเลี่ยงการให้ไฟล์ reference ลิงก์ต่อกันเป็นทอดๆ

---

## 2. การทำงานฝั่ง Client (Discovery, Validation, Activation)

### กฎการสแกน (Scanning)
- ค้นหาโฟลเดอร์ย่อยที่มีไฟล์ชื่อ `SKILL.md` ตรงตัว (ไฟล์อื่นอย่าง `README.md` ที่ระดับ root จะถูกข้าม)
- ข้ามโฟลเดอร์ `.git/`, `node_modules/` และจำกัดความลึกในการสแกน (มักตั้งไว้ที่ 4 ถึง 6 ชั้น และไม่เกิน 2,000 โฟลเดอร์)
- นอกจาก `.agents/skills/` และ `.<client>/skills/` บาง client อาจสแกน `.claude/skills/`, โฟลเดอร์แม่ขึ้นไปจนถึง git root (สำหรับ monorepo), หรือ XDG config directories

### การตรวจสอบความถูกต้อง (Validation)
- ฝั่งผู้เขียน (Strict CLI): รัน `skills-ref validate ./my-skill` เพื่อเช็กสเปก frontmatter และชื่อโฟลเดอร์แบบเข้มงวด
- ฝั่ง Client ตอนรันจริง (Lenient runtime):
  - ถ้า YAML พังจากเครื่องหมาย `:` ที่ไม่ได้ใส่ quote (เช่น `description: Use when: user asks...`) client ควรมี fallback ใส่ quote หรือแปลงเป็น block scalar แล้วลอง parse ใหม่
  - `name` ไม่ตรงชื่อโฟลเดอร์ หรือยาวเกิน 64 ตัวอักษร: แจ้ง warning แต่ยังโหลดใช้งาน
  - `description` ว่างหรือหายไป หรือ YAML parse ไม่ได้เลย: ข้าม skill นั้นและบันทึก error

### การเปิดเผยและการเรียกใช้ (Disclosure & Activation)
- Catalog (Tier 1): ส่ง `name`, `description` (และอาจมี `location`) เข้า system prompt หรือคำอธิบาย tool ในรูปแบบ `<available_skills>` โดยต้องคัด skill ที่ถูกปิดใช้งาน, ติด permission, หรือตั้ง `disable-model-invocation: true` ออกทั้งหมดเพื่อไม่ให้โมเดลเสียรอบเรียกใช้สิ่งที่รันไม่ได้ และหากไม่มี skill ที่เปิดใช้งานอยู่เลย ให้ตัดส่วน catalog และ activation tool ออกทั้งหมด
- Activation (Tier 2):
  - Model-driven: โมเดลสั่งอ่าน `SKILL.md` ด้วย tool อ่านไฟล์ หรือเรียก dedicated tool (เช่น `activate_skill` ที่มี enum รายชื่อ skill)
  - User-explicit: ผู้ใช้พิมพ์ `/skill-name` หรือ `$skill-name` แล้ว client ฉีดเนื้อหาเข้า context โดยตรง
  - Permission allowlisting: client ควรอนุญาตให้อ่านไฟล์ใน `scripts/` และ `references/` ของ skill ที่ active ได้โดยไม่เด้งถามซ้ำทุกไฟล์

### การจัดการ Context ระหว่าง Session
- Exempt from compaction: ป้องกันไม่ให้ระบบย่อบทสนทนา (context compaction) ลบคำสั่งของ skill ที่ active อยู่ทิ้งกลางคัน
- Deduplicate activations: เก็บสถานะ skill ที่เคยเปิดแล้วใน session เพื่อไม่ให้ฉีดเนื้อหาซ้ำซ้อน

---

## ลึกกว่านี้
- [[Agent-Skills-Home|Agent Skills]] (ภาพรวมและ Progressive Disclosure)
- [[Skill-Authoring-and-Evaluation]]
