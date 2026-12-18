---
title: Spreadsheet Work Roadmaps (Excel 365 & Google Sheets)
topic: excel
type: reference
status: published
updated: 2026-12-18
aliases:
  - work roadmaps
  - data cleaning roadmap
  - data visualization roadmap
  - excel roadmap
  - google sheets roadmap
tags: [excel, google-sheets, roadmap, workflow, data-cleaning, visualization, reference]
---

# Spreadsheet Work Roadmaps (เส้นทางทักษะตามสายงาน)

> กลับหน้าหลัก → [[Excel-Home]] · เทียบสูตร Excel ↔ Sheets → [[Google-Sheets-Cheatsheet-and-Excel-Comparison]] · เว็บ Interactive Checklist: `~/Desktop/excel/` (`Work Roadmaps` tab)

---

## 1. Data Cleaning & Prep (ล้างข้อมูลดิบก่อนวิเคราะห์)
1. **Import ไฟล์ให้ถูกตั้งแต่ต้น:**
   - **Excel:** `Data > Get Data > From Text/CSV` เลือก `65001: Unicode (UTF-8)` · แก้วันที่สลับด้วย `Text to Columns > Date: DMY`
   - **Sheets:** `File > Import > Upload` (อ่าน UTF-8 อัตโนมัติ) · ตั้ง `File > Settings > Locale`
2. **จัดโครงสร้างตารางมาตรฐาน:** เลิกใช้ Merge & Center (เปลี่ยนเป็น `Center Across Selection`) แล้วทำเป็น Table (`Ctrl+T` / `Format > Convert to table`)
3. **ล้างเว้นวรรค & แปลง Text เป็นตัวเลข:** `=VALUE(TRIM(SUBSTITUTE(A2,",","")))`, `CLEAN()` (Sheets ใช้ `REGEXREPLACE` + `ARRAYFORMULA` ได้)
4. **แยกคอลัมน์ & ลบแถวซ้ำ:** `Ctrl+E` (Flash Fill), `TEXTSPLIT` / `SPLIT`, `Remove Duplicates`, `UNIQUE()`
5. **เติมช่องว่าง & ทำอัตโนมัติ:** `Ctrl+G > Special > Blanks` · [[Excel-Power-Query-and-Automation|Power Query Unpivot]] / [[Google-Sheets-Query-Importrange-and-ArrayFormula|ARRAYFORMULA]]

---

## 2. Data Visualization & Dashboard (สร้างรายงานและแดชบอร์ด)
1. **Declutter & จัดตัวเลข:** ใช้ [[Excel-Cell-Styling-and-Custom-Number-Format|Custom Number Format]] (`#,##0,,"M"`, `#,##0;[Red](#,##0);"-"`) และซ่อน Gridlines
2. **เลือกกราฟให้ถูกงาน:** Bar/Column (เทียบอันดับ), Line (เทรนด์เวลา), Waterfall (งบ/Variance), Scatter (Correlation), Funnel, `SPARKLINE`
3. **ไฮไลต์จุดผิดปกติ:** [[Excel-Tables-Conditional-Formatting-and-Validation|Conditional Formatting]] สูตร `=$D2="Paid"` (ล็อกเฉพาะคอลัมน์ `$D`), Data Bars, Color Scales
4. **สรุปหลายมิติ:** PivotTable (Tabular Form, Calculated Field `=Profit/Sales`) หรือ `=GROUPBY()` / `=QUERY()`
5. **Interactive Controls:** [[Excel-Build-PivotTable-Chart-and-Slicer-Dashboard|Slicers + Timeline + Report Connections]] (Excel) / `Data > Filter views` + Slicer (Sheets)

---

## 3. Lookup & Data Consolidation (เชื่อมตาราง & รวมหลายไฟล์)
1. **ล็อกตำแหน่งอ้างอิง:** `$A$1` (`F4` / `Cmd+T`), Named Ranges (`Ctrl+F3`), Cross-Sheet `'Sales Q1'!B2`
2. **ดึงข้อมูลข้ามตาราง:** [[Excel-Write-Lookup-and-Dynamic-Array-Formulas|XLOOKUP]] (ค้นซ้าย-ขวาได้), `INDEX+XMATCH`, ดัก Error ด้วย `IFNA` / `IFERROR`
3. **กรองแบบ Dynamic:** `FILTER` (`*` สำหรับ AND ใน Excel, `,` สำหรับ AND ใน Sheets), `SORT` / `SORTN`, `CHOOSECOLS`
4. **รวมหลายชีตในไฟล์เดียว:** `=VSTACK()`, 3D Reference `=SUM(Jan:Dec!B2)` (Excel) / `={Jan!A2:D; Feb!A2:D}` (Sheets)
5. **รวมข้ามไฟล์อัตโนมัติ:** Power Query `From Folder` / `Merge Queries` (Excel) / `=QUERY(IMPORTRANGE(...), "SELECT Col1, SUM(Col4) ...", 1)` (Sheets)

---

## 4. Business Modeling & Automation (โมเดลธุรกิจ & ระบบอัตโนมัติ)
1. **เงื่อนไข & ปัดเศษบัญชี:** `IFS` + `AND`/`OR`, `SUMPRODUCT`, `ROUND(val, 2)` / `MROUND()`
2. **วันทำงาน & การเงิน:** `EOMONTH`, `NETWORKDAYS`, `PMT`, `XNPV`, `XIRR`, `GOOGLEFINANCE`
3. **จำลองสถานการณ์ & แกะสูตร:** `Goal Seek` หาจุดคุ้มทุน, 2-Way Data Table, `Trace Precedents` / กด `F9`
4. **สูตรขั้นสูง & ข้อมูลขนาดใหญ่:** `LET()`, `LAMBDA` / `SCAN`, [[05-Excel-Power-Query-Data-Model-and-Modern-365|Power Pivot DAX]] / Connected Sheets (BigQuery)
5. **Automation & AI:** Office Scripts / VBA / Python `=PY()` / Copilot (Excel) · Google Apps Script Triggers / Gemini / AppSheet (Sheets)
