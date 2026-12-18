---
title: "Power BI: สร้าง Date Table และสูตร Time Intelligence (YTD / YoY / MoM)"
topic: powerbi
type: how-to
status: published
updated: 2026-12-18
aliases:
  - date table power bi
  - List.Dates
  - time intelligence
  - TOTALYTD
  - SAMEPERIODLASTYEAR
  - PREVIOUSMONTH
  - สร้างตารางวันที่ power bi
tags: [powerbi, how-to, dax, power-query, time-intelligence]
---

# Power BI: สร้าง Date Table และสูตร Time Intelligence

> [!summary] ใช้เมื่อไร / คืออะไร
> ใช้เมื่อต้องการคำนวณยอดสะสมหรือเทียบช่วงเวลา (**YTD, YoY, MoM**) ด้วยฟังก์ชัน Time Intelligence ใน DAX ซึ่งบังคับว่าต้องมี **Date Table ที่วันที่เรียงต่อเนื่องไม่ขาดแม้แต่วันเดียว** และผูกความสัมพันธ์ `1:*` กับ Fact Table

---

## วิธีใช้ & ตัวอย่างจริง

### ขั้นที่ 1: สร้าง Date Table ด้วย Power Query M (`List.Dates`)
💻 **Power BI Desktop → Transform Data → New Source → Blank Query**

วางสูตรใน Formula Bar (ตัวอย่างปี 2025 ครบ 365 วัน):
```powerquery
= List.Dates(#date(2025, 1, 1), 365, #duration(1, 0, 0, 0))
```
จากนั้น:
1. กด `To Table` → เปลี่ยนชื่อคอลัมน์เป็น `Date` และตั้ง Data Type เป็น `Date`
2. เพิ่มคอลัมน์เสริมจากแท็บ `Add Column` → `Date` (`Year`, `Month`, `Month Name`, `Quarter`)
3. กด `Close & Apply` → คลิกขวาตาราง `Date` ใน Model View → **`Mark as date table`** (เลือกคอลัมน์ `Date`)
4. ลาก Relationship: `'Date'[Date]` (`1`) → `FactSales[OrderDate]` (`*`)

### ขั้นที่ 2: เขียน DAX Measures สำหรับ Time Intelligence
```dax
// 1. Base Measure
Total Sales = SUM(FactSales[SalesAmount])

// 2. ยอดสะสมตั้งแต่ต้นปี (YTD)
Sales YTD = TOTALYTD([Total Sales], 'Date'[Date])

// 3. เทียบช่วงเดียวกันของปีก่อน (YoY)
Sales Last Year =
CALCULATE([Total Sales], SAMEPERIODLASTYEAR('Date'[Date]))

YoY Growth % =
DIVIDE([Total Sales] - [Sales Last Year], [Sales Last Year], 0)

// 4. เทียบเดือนก่อน (MoM) หรือเลื่อนช่วงเวลาอิสระด้วย DATEADD
Sales Prev Month =
CALCULATE([Total Sales], PREVIOUSMONTH('Date'[Date]))

Sales 3 Months Ago =
CALCULATE([Total Sales], DATEADD('Date'[Date], -3, MONTH))
```

---

## ตรวจว่าสำเร็จ

- วาง Table Visual ที่มี `'Date'[Year]`, `'Date'[Month Name]`, `[Total Sales]`, `[Sales YTD]`, `[Sales Last Year]`
- ค่า `[Sales YTD]` ต้องบวกทบเพิ่มขึ้นทุกเดือนและรีเซ็ตเมื่อขึ้นปีใหม่
- ค่า `[Sales Last Year]` ของเดือน ม.ค. 2026 ต้องตรงกับ `[Total Sales]` ของเดือน ม.ค. 2025

---

## ข้อควรระวัง / ถ้าไม่ได้

- **สูตร Time Intelligence คืนค่า Blank ทั้งหมด:** มักเกิดจากลืมผูก Relationship `'Date'[Date]` (`1:*`), ลืม `Mark as date table`, หรือเอาคอลัมน์วันที่จาก Fact Table ไปใส่ใน Visual แทน `'Date'[Date]`
- **คำนวณ `%` แล้วขึ้น `Infinity` หรือ `NaN`:** ใช้ `DIVIDE(a, b, 0)` เสมอ แทนเครื่องหมาย `/`
- **เดือนเรียงตามตัวอักษร (`April, August, ...`):** เลือกคอลัมน์ `Month Name` → แท็บ `Column tools` → `Sort by column` → เลือก `Month` (ตัวเลข 1–12)

---

## ลึกกว่านี้

[[05-DAX-Math-Text-and-Time-Intelligence]] · [[04-DAX-Fundamentals-and-Context]] · [[PowerBI-DAX-and-M-Cheatsheet]]
