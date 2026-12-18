---
title: Google Sheets Cheatsheet & Excel Comparison
topic: excel
type: reference
status: published
updated: 2026-12-18
aliases:
  - google sheets cheatsheet
  - google sheets shortcuts
  - excel vs google sheets
  - แปลสูตร excel google sheets
tags: [excel, google-sheets, cheatsheet, comparison, shortcuts, reference]
---

# Google Sheets Cheatsheet & Excel Comparison

> กลับหน้าหลัก → [[Excel-Home]] · คู่มือ Excel → [[Excel-Shortcuts-and-Formulas-Cheatsheet]] · คู่มือ Google Sheets → [[06-Google-Sheets-Core-Query-and-Apps-Script]]

---

## 1. Google Sheets Keyboard Shortcuts (Windows & Mac)

| การทำงาน | Windows | Mac | Tip |
| :--- | :--- | :--- | :--- |
| วางเฉพาะค่า (Paste Values) | `Ctrl + Shift + V` | `Cmd + Shift + V` | กดสั้นกว่า Excel (`Ctrl+Alt+V`) |
| ครอบ `ARRAYFORMULA` | `Ctrl + Shift + Enter` | `Cmd + Shift + Enter` | ครอบสูตรที่พิมพ์เสร็จทันที |
| ล้างการจัดรูปแบบทั้งหมด | `Ctrl + \` | `Cmd + \` | ล้างสี/กรอบกลับเป็นค่าเริ่มต้น |
| เปิด/ปิด Filter | `Ctrl + Alt + R` | `Cmd + Option + R` | ต่างจาก Excel (`Ctrl+Shift+L`) |
| สลับชีตถัดไป / ก่อนหน้า | `Alt + Down` / `Up` | `Option + Down` / `Up` | สลับแท็บชีตด้านล่าง |
| เปิดรายการคีย์ลัดทั้งหมด | `Ctrl + /` | `Cmd + /` | ค้นหาคีย์ลัดในตัว Sheets |
| แทรก Comment / Link | `Ctrl + Alt + M` / `Ctrl + K` | `Cmd + Option + M` / `Cmd + K` | พิมพ์ `@` เพื่อแทรก Smart Chips |

---

## 2. Google Sheets Errors เฉพาะตัว

| Error | สาเหตุหลัก | วิธีแก้ |
| :--- | :--- | :--- |
| `#ERROR!` | Formula Parse Error (Syntax ผิด หรือ `QUERY` ผิดรูป) | ตรวจ `"..."` และ `'...'` ในสูตร `QUERY` |
| `#REF!` | ลบช่องที่อ้างอิง หรือ `IMPORTRANGE` ยังไม่อนุญาตสิทธิ์ | ชี้ที่เซลล์แล้วกดปุ่ม **Allow access** |
| `Loading...` | `IMPORTRANGE` / `GOOGLEFINANCE` ดึงช่วงใหญ่เกินไป | ระบุช่วงเจาะจง (อย่าดึง `A:Z` ทั้งชีต) |

---

## 3. ตารางแปลสูตร & คีย์ลัด: Excel 365 ↔ Google Sheets

| งานที่ต้องการทำ | Microsoft Excel 365 | Google Sheets | หมายเหตุ |
| :--- | :--- | :--- | :--- |
| วางเฉพาะค่า | `Ctrl + Alt + V` (Win) / `Control + Cmd + V` (Mac) | `Ctrl + Shift + V` (Win) / `Cmd + Shift + V` (Mac) | Sheets วางทันทีไม่เปิด Dialog |
| แยกข้อความ | `=TEXTSPLIT(A2, ",")` | `=SPLIT(A2, ",")` | Sheets ใช้ใน `ARRAYFORMULA` ได้ |
| กรองหลายเงื่อนไข (AND) | `=FILTER(A2:C10, (B2:B10="North")*(C2:C10>1000))` | `=FILTER(A2:C10, B2:B10="North", C2:C10>1000)` | Excel ใช้ `*`, Sheets ใช้จุลภาค `,` |
| ต่อตารางแนวตั้ง | `=VSTACK(Jan!A2:D10, Feb!A2:D10)` | `={Jan!A2:D10; Feb!A2:D10}` หรือ `VSTACK` | Sheets ใช้ปีกกา `{ ; }` ได้ด้วย |
| กราฟจิ๋วในเซลล์ | `Insert > Sparklines` (เมนู UI) | `=SPARKLINE(B2:G2, {"charttype","column"})` | Sheets เขียนเป็นสูตรคุมสี/แกนได้ |
| สรุปตาราง Dynamic | `=GROUPBY(A2:A50, C2:C50, SUM, 3)` | `=QUERY(A1:C50, "SELECT A, SUM(C) GROUP BY A", 1)` | `GROUPBY` ใหม่ใน 365 vs `QUERY` |
| ดึงข้อมูลข้ามไฟล์ | `Power Query (Get Data > From Workbook)` | `=IMPORTRANGE("url", "Sheet1!A1:D50")` | Excel เหมาะกับไฟล์ใหญ่/โฟลเดอร์ |
| ดึง Top N แถว | `=TAKE(SORT(A2:C20, 3, -1), 5)` | `=SORTN(A2:C20, 5, 0, 3, FALSE)` | `SORTN` จัดการค่าซ้ำ (Ties) ได้ |

---

## 4. เลือกใช้ตัวไหนดี?
- **เลือก Excel 365:** ข้อมูลแสน-ล้านแถว, รวมไฟล์ทั้งโฟลเดอร์ด้วย Power Query, งานบัญชีคุม Print Page Setup, Power Pivot DAX, Python `=PY()`
- **เลือก Google Sheets:** ทีมแก้พร้อมกัน Real-time + Filter Views, รับข้อมูล Google Forms, `QUERY`/`REGEX`/`IMPORTRANGE`, Apps Script แจ้งเตือนฟรีบนคลาวด์
