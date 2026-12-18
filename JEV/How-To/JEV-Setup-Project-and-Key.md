---
title: "How-To: ตั้งค่าโปรเจกต์ JEV, API Key และรันครั้งแรก"
topic: jev
type: how-to
status: published
updated: 2026-12-18
aliases:
  - ติดตั้ง jev
  - setup typesafe sdk
  - TYPESAFE_API_KEY
  - GROQ_API_KEY playground
tags: [jev, how-to, setup, typescript]
---

# ตั้งค่าโปรเจกต์ JEV, API Key และรันครั้งแรก

**ใช้เมื่อ:** ต้องการเริ่มโปรเจกต์ TypeScript ด้วย `@typesafe-ai/sdk` หรือเปิด JEV Visual Playground จำลองบนเครื่อง

## ขั้นตอน (💻 เครื่องเรา)

### แบบที่ 1: โปรเจกต์ TypeScript จริง (`@typesafe-ai/sdk`)

1. ตรวจเวอร์ชัน Node.js (ต้อง `v22.18+` เพื่อรัน `.ts` ตรง ๆ) หรือ Bun:

```bash
node -v
```

2. สร้างโปรเจกต์ ESM และติดตั้ง SDK:

```bash
mkdir my-jev-app && cd my-jev-app
npm init -y
npm pkg set type="module"
npm install @typesafe-ai/sdk
```

3. สร้างไฟล์ `.env` แล้วใส่ API Key จาก `console.typesafe.ai`:

```bash
echo 'TYPESAFE_API_KEY="apikey_your_key_here"' > .env
```

4. รันไฟล์ TypeScript:

```bash
node --env-file=.env index.ts
```

### แบบที่ 2: เปิด JEV Visual Playground ฟรีด้วย Groq (`openai/gpt-oss-120b`)

```bash
cd /Users/most-too/Desktop/JEV
node --env-file=lab/.env lab/server.ts
```

## ตรวจว่าสำเร็จ

- แบบที่ 1: สคริปต์รันจบโดยไม่ขึ้น `Missing TYPESAFE_API_KEY` และคืน `answers` + `usage`
- แบบที่ 2: เห็นข้อความ `JEV Visual Playground (Groq openai/gpt-oss-120b) running at http://localhost:4321` และเปิดหน้าเว็บได้

## ถ้าไม่ได้

- `SyntaxError: Cannot use import statement outside a module` → ลืมตั้ง `"type": "module"` ใน `package.json`
- `EISDIR` เวลาเปิด `/?example=...` → อัปเดต `lab/server.ts` ให้ตัด query string ก่อนเช็ก path `/`

## ลึกกว่านี้

[[00 - JEV System One Overview]] · [[JEV-SDK-Cheatsheet]]
