---
title: Excel 365 Knowledge Base Home
topic: excel
type: hub
status: published
updated: 2026-12-18
aliases:
  - excel home
  - microsoft excel
  - excel 365
  - แผนที่ความรู้ excel
  - คู่มือ excel
tags: [excel, microsoft-365, spreadsheet, formulas, pivot-table, knowledge-base, index]
---

# Microsoft Excel 365: แผนที่ความรู้ฉบับทำงานจริง

> กลับหน้าแผนที่รวม → [[START-HERE]] · ค้นคีย์ลัด & สูตรทั้งหมดเร็วๆ → [[Excel-Shortcuts-and-Formulas-Cheatsheet]]
> เว็บ Interactive Knowledge Base & Labs: `~/Desktop/excel/` (`npm run dev`) · ไฟล์ตัวอย่างจริง: `Assets/excel-365-mastery-showcase.xlsx`

## ⚡ เริ่มต้นใช้งานด่วน (How-To)

- [[Excel-Cell-Styling-and-Custom-Number-Format]]: แต่งเซลล์แบบมืออาชีพ (Borders, Fill, Format Painter, Center Across Selection) และ Custom Number Format `#,##0;[Red](#,##0);"-"`
- [[Excel-Freeze-Panes-and-Print-Setup]]: ตรึงแถว/คอลัมน์ (`Freeze Panes`), ตั้งค่าพิมพ์หัวตารางซ้ำทุกหน้า (`Print Titles`) และล็อกชีต (`Protect Sheet`)
- [[Excel-Write-Lookup-and-Dynamic-Array-Formulas]]: เขียนสูตรทำงานจริงครบชุด (`$A$1`, `SUMIFS`, `XLOOKUP`, `INDEX+XMATCH`, `FILTER`, `UNIQUE`, `SORT`, `TEXTSPLIT`, `SUBTOTAL`, `SUMPRODUCT`, `LET`)
- [[Excel-Tables-Conditional-Formatting-and-Validation]]: สร้าง Excel Table (`Ctrl+T`/`Cmd+T`), ไฮไลต์ทั้งแถว (`=$D2="Paid"`), ลบข้อมูลซ้ำ และ Dynamic Dropdown (`=$J$2#`)
- [[Excel-Build-PivotTable-Chart-and-Slicer-Dashboard]]: สร้าง PivotTable, ตั้งค่า Number Format & `Show Values As`, เลือกกราฟ/Combo Chart และเชื่อม Slicer/Timeline คุมทั้ง Dashboard

## เรียนตามลำดับนี้ (Phase 1 Core)

```mermaid
flowchart LR
    A["01 Grid, Styling
& Freeze Panes"] --> B["02 Shortcuts
Win & Mac"]
    B --> C["03 Core Formulas
& Excel 365"]
    C --> D["04 Tables, CF
& Validation"]
    D --> E["05 Charts, Pivot
& Slicer Dashboard"]
```

## เนื้อหาเชิงลึก (Concepts)

1. [[01-Excel-Grid-Data-Types-and-Cell-Styling]]: โครงสร้าง Workbook/Grid, Data Types, Cell Styling, Custom Number Format 4 ส่วน, Freeze Panes, Print & Protection
2. [[02-Excel-Formulas-Referencing-and-Errors]]: PEMDAS, Relative/Absolute/Mixed (`$A$1`), คู่มือสูตรทำงานจริงครบทุกหมวด (Math, Logical, Conditional, Lookup, Text, Date, Dynamic Arrays 365) และ Error 6 ตัวหลัก
3. [[03-Excel-Tables-Data-Cleaning-and-Validation]]: Excel Table & Structured References, Multi-level Sort, AutoFilter, Data Cleaning, Conditional Formatting Rules และ Data Validation
4. [[04-Excel-Charts-PivotTables-and-Dashboards]]: กรอบเลือกกราฟ (Column/Bar/Line/Pie/Combo/Sparklines), Decluttering, PivotTable 4 Areas, Grouping, Auto Refresh และ Mini-Dashboard

## อ้างอิงเร็ว (Reference)

- [[Excel-Shortcuts-and-Formulas-Cheatsheet]]: ตารางรวมคีย์ลัด Windows vs Mac, สูตรทำงานจริงทั้งหมด, Custom Number Format Codes และตารางแก้ Error
