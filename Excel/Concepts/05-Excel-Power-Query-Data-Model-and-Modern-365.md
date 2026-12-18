---
title: 05. Excel Power Query, Data Model (DAX) & Modern 365
topic: excel
type: concept
status: published
updated: 2026-12-18
aliases:
  - power query excel
  - excel phase 2
  - groupby pivotby lambda
  - power pivot dax excel
  - what-if analysis goal seek
tags: [excel, concept, power-query, dax, lambda, groupby, automation]
---

# 05. Excel Power Query, Data Model (DAX) & Modern 365

> กลับหน้าหลัก → [[Excel-Home]] · วิธีทำทีละขั้น → [[Excel-Power-Query-and-Automation]] · ตารางสูตร → [[Excel-Shortcuts-and-Formulas-Cheatsheet]]

## 1. Power Query (Get & Transform Data — ETL)
เครื่องมือในตัว Excel (`Data > Get Data`) สำหรับดูดข้อมูล ล้างข้อมูล และรวมไฟล์โดยไม่ต้องเขียน VBA:
- **Combine Folder:** รวมไฟล์ CSV/Excel หลายสิบไฟล์ในโฟลเดอร์เดียวเข้าเป็นตารางเดียวอัตโนมัติ
- **Unpivot Columns:** แปลงตารางหัวคอลัมน์เป็นเดือน (`Jan`, `Feb`, `Mar`) ให้กลายเป็นแนวตั้ง (`Month`, `Sales`) เพื่อทำ PivotTable ได้ทันที
- **Merge vs Append:** `Append` = ต่อแถวแนวตั้ง (เหมือน `VSTACK`), `Merge` = เชื่อมคอลัมน์ด้วย Key (เหมือน `XLOOKUP` ที่ไม่ทำให้ไฟล์อืด)
- **One-Click Refresh:** ทุกขั้นตอนถูกบันทึกเป็น Applied Steps — เดือนหน้ามีไฟล์ใหม่มาวาง แค่กด `Data > Refresh All` (`Ctrl+Alt+F5`)

## 2. Modern Excel 365 Aggregation (`GROUPBY`, `PIVOTBY`, `LAMBDA`)
- **`GROUPBY(row_fields, values, function, [header])`:** สรุปตาราง 1 มิติแบบ PivotTable ด้วยสูตรเดียว อัปเดต Real-time ไม่ต้องกด Refresh
- **`PIVOTBY(row_fields, col_fields, values, function)`:** สร้าง Cross-tab 2 มิติด้วยสูตรเดียว
- **`HSTACK` / `CHOOSECOLS`:** ต่อตารางแนวนอน และเลือกดึงเฉพาะคอลัมน์ที่ต้องการ
- **`LAMBDA` / `SCAN` / `MAP`:** สร้างฟังก์ชันใช้เองใน Name Manager (`Ctrl+F3` / `Cmd+F3`) หรือคำนวณยอดสะสม Running Total ด้วย `SCAN`

## 3. What-If Analysis & Financial Modeling
- **Goal Seek:** หาค่าตั้งต้นย้อนกลับ (เช่น ต้องขายกี่ชิ้นถึงจะกำไร `0` บาท)
- **Data Tables (1D / 2D):** จำลองความอ่อนไหว (Sensitivity Analysis) เมื่อราคาและต้นทุนเปลี่ยนพร้อมกัน
- **Scenario Manager:** บันทึกสมมติฐาน Best / Base / Worst Case
- **Financial & Stats:** `PMT` (ค่างวดผ่อนชำระ), `XNPV` / `XIRR` (ผลตอบแทนตามวันที่จริง), `RANK.EQ`, `STDEV.S`

## 4. Power Pivot, Data Model & Basic DAX
- **Star Schema:** แยก **Fact Table** (รายการขาย) และ **Dimension Tables** (สินค้า, ลูกค้า) แล้วเชื่อม Relationship 1-to-Many
- **Measures vs Calculated Columns:** เขียน DAX Measure เช่น `Total Sales := SUM(Sales[Amount])`, `North Sales := CALCULATE([Total Sales], Region[Name]="North")`, `DIVIDE(num, den, 0)` (ใช้ได้เต็มรูปแบบบน Windows)

## 5. Automation & AI
- **Office Scripts (Automate tab):** บันทึกขั้นตอนเป็น TypeScript ใช้ได้ทั้ง Excel Web & Desktop และต่อ Power Automate ได้
- **VBA Macros (`.xlsm`):** บันทึก Macro ทำงานซ้ำบน Desktop
- **Python in Excel (`=PY()`):** รันโค้ด Python (`pandas`, `matplotlib`, `seaborn`) ในเซลล์
- **Copilot in Excel 365:** สั่งสร้างสูตร สรุป PivotTable และวิเคราะห์ Insight จาก Excel Table (`Ctrl+T`) ด้วยภาษาธรรมชาติ
