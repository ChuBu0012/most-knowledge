---
title: 06. Google Sheets Core, QUERY, IMPORTRANGE & Apps Script
topic: excel
type: concept
status: published
updated: 2026-12-18
aliases:
  - google sheets concept
  - google sheets query
  - importrange
  - arrayformula
  - apps script google sheets
tags: [excel, google-sheets, concept, query, importrange, arrayformula, apps-script]
---

# 06. Google Sheets Core, `QUERY`, `IMPORTRANGE` & Apps Script

> กลับหน้าหลัก → [[Excel-Home]] · วิธีเขียนจริง → [[Google-Sheets-Query-Importrange-and-ArrayFormula]] · รวมสูตร & เทียบ Excel → [[Google-Sheets-Cheatsheet-and-Excel-Comparison]]

## 1. โครงสร้าง, Tables & Smart Chips (`@`)
- **ขีดจำกัดไฟล์:** สูงสุด **10,000,000 เซลล์ต่อไฟล์** (นับรวมทุก Sheet tabs)
- **Format as Table:** (`Format > Convert to table`) กำหนด Type ของคอลัมน์ (Dropdown, Date, Checkbox) และสร้าง Group by view ในตัว
- **Smart Chips (`@`):** พิมพ์ `@` เพื่อแทรก People, File, Date, Dropdown หรือ Place Chip
- **Checkboxes (`Insert > Checkbox`):** มีค่าเป็น `TRUE` / `FALSE` ใช้ผูกสูตร `=IF(D2, "Done", "Pending")` ได้ทันที
- **Protect Sheets & Ranges:** (`Data > Protect sheets and ranges`) ล็อกเฉพาะคอลัมน์สูตรไม่ให้เพื่อนร่วมทีมเผลอแก้

## 2. สูตรเอกลักษณ์ของ Google Sheets
- **`ARRAYFORMULA`:** เขียนสูตรเดียวที่หัวคอลัมน์แล้วไหลลงทุกแถวอัตโนมัติ (รองรับแถวใหม่จาก Google Forms) — กด `Ctrl+Shift+Enter` (Win) / `Cmd+Shift+Enter` (Mac) เพื่อครอบอัตโนมัติ
- **`REGEXMATCH` / `REGEXEXTRACT` / `REGEXREPLACE`:** ใช้ Regular Expression ตรวจ/ดึง/ล้างข้อความซับซ้อนได้ในตัว
- **`SPLIT` & `JOIN`:** แยกข้อความด้วยตัวคั่นออกเป็นหลายคอลัมน์
- **`SPARKLINE`:** สร้างกราฟจิ๋ว (`line`, `bar`, `column`, `winloss`) ภายในเซลล์ด้วยสูตร
- **`GOOGLEFINANCE` & `GOOGLETRANSLATE`:** ดึงราคาหุ้น/อัตราแลกเปลี่ยนและแปลภาษาในเซลล์

## 3. `QUERY` & `IMPORTRANGE` (SQL & Cross-File Sync)
- **`QUERY(data, "SELECT ... WHERE ... GROUP BY ... ORDER BY ...", headers)`:** เขียนคำสั่งคล้าย SQL สรุปและกรองข้อมูลในสูตรเดียว
- **`IMPORTRANGE("url", "Sheet1!A1:D100")`:** ดึงข้อมูลข้ามไฟล์ Google Sheets แบบ Real-time (ต้องกด **Allow access** ครั้งแรก)
- **กฎ `Col1, Col2`:** เมื่อนำ `IMPORTRANGE` หรือ `{Sheet1; Sheet2}` มาครอบด้วย `QUERY` ต้องอ้างอิงคอลัมน์เป็น `Col1, Col2, ...` แทน `A, B, ...`

## 4. Team Workflow, Connected Sheets & Apps Script
- **Filter Views (`Data > Filter views`):** สร้างมุมมอง Filter ส่วนตัวโดยไม่เปลี่ยนหน้าจอของเพื่อนร่วมทีมที่เปิดไฟล์เดียวกัน
- **Connected Sheets:** เชื่อม BigQuery ระดับพันล้านแถวผ่านหน้าตา Google Sheets
- **Google Apps Script (`Extensions > Apps Script`):** เขียน JavaScript รันอัตโนมัติบนคลาวด์ (Time-driven / On form submit Triggers) ส่งแจ้งเตือน Email/LINE/Slack และสร้าง PDF ได้ฟรี
- **Gemini in Sheets & AppSheet:** สั่ง AI สร้างตาราง/สูตร หรือแปลงชีตเป็น Mobile App แบบ No-code
