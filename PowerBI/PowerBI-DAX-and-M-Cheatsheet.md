---
title: "Power BI DAX & Power Query M Cheatsheet"
topic: powerbi
type: reference
status: published
updated: 2026-12-18
aliases:
  - dax cheatsheet
  - power query m cheatsheet
  - รวมสูตร dax
  - สูตร power bi
tags: [powerbi, dax, power-query, cheatsheet]
---

# Power BI: DAX & Power Query M Cheatsheet

> กลับหน้าแผนที่ → [[PowerBI-Home|Power BI Home]]

## DAX Quick Reference

| หมวด | สูตร / ตัวอย่าง | ใช้เมื่อ |
| :--- | :--- | :--- |
| **Logical** | `IF(AND([Sales] > 100000, [Profit] > 10000), "High", "Normal")` | ตรวจเงื่อนไขเดี่ยวหรือผสม (`&&` / `\|\|`) |
| **Multi-tier** | `SWITCH(TRUE(), [Score] >= 90, "Excellent", [Score] >= 75, "Good", "Average")` | จัดกลุ่มหลายช่วง (ตรวจบนลงล่าง) |
| **Null / Error** | `IF(ISBLANK([Total Sales]), "No Data", [Total Sales])` / `DIVIDE(a, b, 0)` | จัดการค่าว่างและกันหารด้วยศูนย์ |
| **Iterator** | `SUMX(FILTER(FactSales, FactSales[Quantity] > 10), FactSales[Qty] * FactSales[Price])` | คำนวณทีละแถวก่อนรวมยอด |
| **Count Rows** | `COUNTROWS(FILTER(HR, ISBLANK(HR[ResignationDate])))` | นับจำนวนแถวที่ผ่านเงื่อนไข |
| **Filter Context** | `CALCULATE([Total Sales], FactSales[Region] = "North")` | เปลี่ยนบริบทการกรองก่อนคำนวณ |
| **Math** | `SIGN([Actual] - [Target])` · `ABS([Actual] - [Target])` | แยกทิศทาง (`1/0/-1`) และขนาดส่วนต่าง |
| **Text (Domain)** | `MID([Email], SEARCH("@", [Email]) + 1, LEN([Email]) - SEARCH("@", [Email]))` | ดึง Domain หลัง `@` |
| **Text (Join)** | `CONCATENATEX(VALUES(Product[Category]), [Category], ", ")` | รวมหลายแถวเป็นสตริงเดียว |
| **YTD** | `TOTALYTD([TotalSale], 'Date'[Date])` | ยอดสะสมรายปี (ต้องใช้ Date Table) |
| **YoY / MoM** | `CALCULATE([TotalSale], SAMEPERIODLASTYEAR('Date'[Date]))` / `PREVIOUSMONTH('Date'[Date])` | เทียบปีก่อน / เดือนก่อน |
| **Shift Date** | `CALCULATE([TotalSale], DATEADD('Date'[Date], -1, MONTH))` | เลื่อนช่วงเวลาอิสระ |
| **Dynamic Title** | `"Sales Report from " & FORMAT(FIRSTDATE(Date[Date]), "dd-MMM-yyyy") & " to " & FORMAT(LASTDATE(Date[Date]), "dd-MMM-yyyy")` | หัวข้อรายงานที่เปลี่ยนตาม Slicer |
| **Top / Bottom** | `MAXX(SUMMARIZE(FactSales, FactSales[ProductID], "S", SUM(FactSales[SalesAmount])), [S])` | หายอดสูงสุด/ต่ำสุดระดับกลุ่ม |

## Power Query M Quick Reference

| งาน | สูตร M / เมนู | ข้อควรจำ |
| :--- | :--- | :--- |
| **Date Table** | `= List.Dates(#date(2025,1,1), 365, #duration(1,0,0,0))` | สร้างผ่าน Blank Query → To Table |
| **Time Table** | `= List.Times(#time(0,0,0), 96, #duration(0,0,15,0))` | ทุก 15 นาทีตลอด 24 ชม. |
| **Number List** | `= List.Numbers(1, 99, 2)` | เริ่ม 1, 99 จำนวน, เพิ่มทีละ 2 |
| **Unpivot** | `Transpose` → `Replace ""→null` → `Fill Down` → `Use First Row` → `Unpivot Other Columns` | Fill Down ทำงานกับ `null` เท่านั้น |
| **Remove Cols** | `Table.RemoveColumns` vs `Table.SelectColumns` | Remove เก็บคอลัมน์ใหม่ในอนาคต; Select ไม่เก็บ |
| **Locale** | คลิกไอคอนชนิดข้อมูลหัวคอลัมน์ → `Using Locale...` | แก้ Error วันที่ `DMY/MDY` และตัวเลขยุโรป |
| **Combine** | `Home → Merge Queries` (Join แนวนอน) / `Append Queries` (ต่อแถวแนวตั้ง) | รวมโฟลเดอร์ JSON ใช้ `Combine & Transform` |
