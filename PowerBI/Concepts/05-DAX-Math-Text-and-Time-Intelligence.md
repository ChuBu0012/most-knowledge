---
title: "DAX Math, Text, Time Intelligence & Project II (Weeks 15–16)"
topic: powerbi
type: concept
status: published
updated: 2026-12-18
aliases:
  - time intelligence
  - dax text functions
  - TOTALYTD
  - DATEADD
  - PREVIOUSMONTH
tags: [powerbi, dax, time-intelligence, text-functions, project]
---

# DAX Math, Text, Time Intelligence & Overall Practice (Weeks 15–16)

> กลับหน้าแผนที่ → [[PowerBI-Home|Power BI Home]] · รวมสูตร DAX → [[PowerBI-DAX-and-M-Cheatsheet]]

## 1. Math Functions (`ROUND`, `ABS`, `SIGN`)

- `ROUND(num, digits)` / `ROUNDUP()` / `ROUNDDOWN()`
- `ABS(num)`: คืนค่าสัมบูรณ์ (บวกเสมอ) → วัด **ขนาด** ความคลาดเคลื่อนจากเป้า
- `SIGN(num)`: คืนค่า `1` (บวก/เกินเป้า), `0` (ตรงเป้า), `-1` (ลบ/ต่ำกว่าเป้า) → วัด **ทิศทาง**

## 2. Text Functions (8 กลุ่มหลัก)

- รวมคำ: `CONCATENATE(t1, t2)` หรือ `&` · รวมหลายแถว: `CONCATENATEX(VALUES(Product[Category]), [Category], ", ")`
- ตัวพิมพ์: `UPPER()`, `LOWER()` *(DAX ไม่มี `PROPER()` ต้องจำลองด้วย `UPPER(LEFT(s,1)) & LOWER(MID(s,2,LEN(s)-1))`)*
- ตัดคำ: `LEFT()`, `RIGHT()`, `MID(text, start, count)`
- ค้นหาตำแหน่ง: `SEARCH()` (ไม่แยกพิมพ์เล็ก-ใหญ่) vs `FIND()` (Case-sensitive)
- แทนที่ & ตรวจ: `SUBSTITUTE()`, `REPLACE()`, `LEN()`, `TRIM()`, `FORMAT(date, "MMM yyyy")`

## 3. Time Intelligence Functions

> [!warning] กฎเหล็ก Time Intelligence
> ต้องมี **Date Table** ที่เชื่อมความสัมพันธ์แบบ **`1:*`** กับ Fact Table และส่ง **`'Date'[Date]`** จาก Date Table เข้าสูตรเสมอ **ห้ามใช้คอลัมน์วันที่จาก Fact Table โดยตรง**

| ฟังก์ชัน | หน้าที่หลัก | ตัวอย่างสูตร |
| :--- | :--- | :--- |
| `TOTALYTD()` | ยอดสะสมรายปี | `TOTALYTD([TotalSale], 'Date'[Date])` |
| `DATESYTD()` | คืนตารางช่วงวัน YTD (ใช้ใน `CALCULATE` เมื่อมีเงื่อนไขเพิ่ม/ปีงบประมาณ) | `CALCULATE([TotalSale], DATESYTD('Date'[Date], "06-30"))` |
| `SAMEPERIODLASTYEAR()` | เทียบช่วงเดียวกันของปีก่อน (YoY) | `CALCULATE([TotalSale], SAMEPERIODLASTYEAR('Date'[Date]))` |
| `PREVIOUSMONTH()` | ยอดเดือนก่อนหน้า (MoM) | `CALCULATE([TotalSale], PREVIOUSMONTH('Date'[Date]))` |
| `DATEADD()` | เลื่อนช่วงเวลาอิสระ (`DAY`/`MONTH`/`QUARTER`/`YEAR`) | `CALCULATE([TotalSale], DATEADD('Date'[Date], -3, MONTH))` |
| `FIRSTDATE()` / `LASTDATE()` | วันแรกและวันสุดท้ายในบริบทปัจจุบัน (ทำ Dynamic Header) | `"Sales Report from " & FORMAT(FIRSTDATE(Date[Date]), "dd-MMM-yyyy") & " to " & FORMAT(LASTDATE(Date[Date]), "dd-MMM-yyyy")` |

- คำนวณ % Growth ให้ใช้ **`DIVIDE([Current] - [Prev], [Prev])`** เสมอเพื่อกัน Error หารด้วย 0

## 4. Pattern สำคัญจาก Overall Practice (Q1–Q10)

- **Q6 (Positive Growth Months)**: นับจำนวนเดือนที่ยอดขายโตกว่าเดือนก่อน
  ```dax
  Positive Growth Months =
  COUNTX(
      VALUES(Date[YearMonth]),
      IF(CALCULATE([Total Sales]) > CALCULATE([Total Sales], DATEADD(Date[Date], -1, MONTH)), 1, BLANK())
  )
  ```
- **Q7 (Top & Bottom Product Sales)**: ใช้ `MAXX` / `MINX` ครอบ `SUMMARIZE(FactSales, FactSales[ProductID], "ProdSales", SUM(FactSales[SalesAmount]))` *(Bottom ให้ครอบ `FILTER(..., [ProdSales] > 0)` ก่อน)*
- **Q9 (Active Employees)**: กรอง `ISBLANK(HR_Performance[ResignationDate])`

## 5. เกณฑ์ Group Project II (100 คะแนน)

1. **Dataset** (20 คะแนน): มีข้อมูล `>= 500` แถว หลากหลาย เหมาะกับ Visualization + Clean/Transform + DAX
2. **การตั้งคำถาม** (25 คะแนน): `>= 10` คำถามที่ตอบได้ด้วย Visualization
3. **Visualization** (25 คะแนน): หลากหลาย สื่อความหมาย และสอดคล้องกับคำถาม
4. **คำสั่ง DAX** (30 คะแนน): แตกต่างกัน `>= 10` คำสั่ง (สูตรที่ซ้อนกันนับเป็น 1 คำสั่ง) พร้อมอธิบายเหตุผล
