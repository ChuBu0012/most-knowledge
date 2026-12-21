---
title: How-To: Google Sheets QUERY, IMPORTRANGE, ARRAYFORMULA & REGEX
topic: excel
type: how-to
status: published
updated: 2026-12-21
aliases:
  - สูตร query google sheets
  - ดึงข้อมูลข้ามไฟล์ importrange
  - arrayformula ทั้งคอลัมน์
  - query google sheets
  - importrange query
  - arrayformula google sheets
  - regexextract google sheets
  - sparkline google sheets
tags: [excel, google-sheets, how-to, query, importrange, arrayformula, regex]
---

# How-To: Google Sheets `QUERY`, `IMPORTRANGE`, `ARRAYFORMULA` & `REGEX`

> กลับหน้าหลัก → [[Excel-Home]] · หลักการเชิงลึก → [[06-Google-Sheets-Core-Query-and-Apps-Script]] · ตารางเทียบ Excel → [[Google-Sheets-Cheatsheet-and-Excel-Comparison]]

## ใช้เมื่อไร / คืออะไร
ใช้เมื่อต้องการสรุปข้อมูลแบบ SQL (`QUERY`), ดึงข้อมูลข้ามไฟล์ Google Sheets (`IMPORTRANGE`), เขียนสูตรเดียวไหลลงทั้งคอลัมน์เมื่อมีข้อมูลใหม่จาก Google Forms (`ARRAYFORMULA`), หรือดึงรหัส/ตัวเลขจากข้อความด้วย `REGEXEXTRACT`

## วิธีใช้ & ตัวอย่างจริง

### 1. สรุปยอดขายแบบ SQL ด้วย `QUERY`
```excel
=QUERY(A1:D50, "SELECT B, SUM(D) WHERE C = 'Paid' GROUP BY B ORDER BY SUM(D) DESC LABEL SUM(D) 'Total'", 1)
```
- ลำดับ Clause: `SELECT` → `WHERE` → `GROUP BY` → `PIVOT` → `ORDER BY` → `LIMIT` → `LABEL`
- ข้อความใน `WHERE` ต้องครอบด้วย Single Quote (`'Paid'`) และวันที่เขียนเป็น `WHERE A >= date '2026-01-01'`

### 2. รวมข้อมูลข้ามไฟล์ด้วย `IMPORTRANGE` + `QUERY` (ใช้ `Col1, Col2`)
```excel
=QUERY({IMPORTRANGE(URL1,"Sales!A2:D"); IMPORTRANGE(URL2,"Sales!A2:D")}, "SELECT Col2, SUM(Col4) WHERE Col1 IS NOT NULL GROUP BY Col2", 0)
```
- ใช้ `{ ; }` ต่อตารางแนวตั้ง และอ้างอิงคอลัมน์ใน `QUERY` เป็น `Col1, Col2` (ตัว C ใหญ่)

### 3. สูตรเดียวคำนวณทั้งคอลัมน์ด้วย `ARRAYFORMULA`
```excel
=ARRAYFORMULA(IF(A2:A="", "", B2:B * C2:C))
```
- พิมพ์สูตรเสร็จแล้วกด **`Ctrl + Shift + Enter`** (Win) / **`Cmd + Shift + Enter`** (Mac) เพื่อครอบ `ARRAYFORMULA` อัตโนมัติ
- ใส่ `IF(A2:A="", "", ...)` เสมอเพื่อไม่ให้แถวว่างด้านล่างแสดงเลข `0`

### 4. ดึงรหัสด้วย `REGEXEXTRACT` และสร้าง Progress Bar ด้วย `SPARKLINE`
```excel
=REGEXEXTRACT(A2, "[A-Z]{2}-\d{4}")
=SPARKLINE(C2, {"charttype","bar";"max",100;"color1","#059669"})
```

## ตรวจว่าสำเร็จ
- ลองเพิ่มแถวใหม่ต่อท้ายตาราง `ARRAYFORMULA` ต้องคำนวณให้อัตโนมัติโดยไม่ต้องลากสูตร
- เมื่อแก้ค่าในไฟล์ต้นทางของ `IMPORTRANGE` ไฟล์ปลายทางต้องอัปเดตตามภายในไม่กี่วินาที

## ข้อควรระวัง / ถ้าไม่ได้
- **ขึ้น `#ERROR!` (Formula parse error):** ตรวจ Single Quote `'...'` ใน `QUERY` หรือวงเล็บที่ไม่ครบ
- **ขึ้น `#REF!` ใน `IMPORTRANGE`:** เอาเมาส์ชี้ที่เซลล์แล้วกดปุ่มสีฟ้า **Allow access** เพื่ออนุญาตการดึงข้อมูลข้ามไฟล์
- **ใช้ `AND` / `OR` ใน `ARRAYFORMULA` ไม่ได้:** ให้ใช้ `*` แทน `AND` และ `+` แทน `OR` เช่น `(A2:A="North")*(B2:B>1000)`
