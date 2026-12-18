---
title: "DAX Fundamentals, Logical, Iterators & CALCULATE (Weeks 13–14)"
topic: powerbi
type: concept
status: published
updated: 2026-12-18
aliases:
  - calculated column vs measure
  - filter context
  - row context
  - dax fundamentals
tags: [powerbi, dax, calculate, iterators, logical]
---

# DAX Fundamentals & Filter Context (Weeks 13–14)

> กลับหน้าแผนที่ → [[PowerBI-Home|Power BI Home]] · รวมสูตร DAX → [[PowerBI-DAX-and-M-Cheatsheet]]

## 1. Calculated Column vs Measure

| คุณสมบัติ | Calculated Column | Measure |
| :--- | :--- | :--- |
| เวลาคำนวณ | ตอนโหลด/รีเฟรชข้อมูล (Static) | ตอนแสดงผลใน Visual (Dynamic / Real-time) |
| ระดับการคำนวณ | แถวต่อแถว (Row Context) | ผลรวมตาม Filter Context |
| การจัดเก็บ | เก็บจริงในตาราง (เปลือง RAM) | ไม่เก็บ คำนวณใหม่ทุกครั้ง (เร็วกว่า) |
| ใช้ใน Slicer / Relationship | ใช้ได้ | ใช้ไม่ได้ |

- **Implicit Measure**: ลากฟิลด์ลง Visual ให้ Power BI สรุปอัตโนมัติ
- **Explicit Measure**: เขียนสูตร DAX เอง ใช้ซ้ำได้ทั่วทั้งรายงาน (Best Practice)

## 2. Logical & Null/Error Functions

- `IF(<cond>, <true>, <false>)`, `AND(c1, c2)` (`&&`), `OR(c1, c2)` (`||`)
- `NOT()` และกฎของ De Morgan:
  - `NOT(AND(A, B))` = `(NOT A) OR (NOT B)`
  - `NOT(OR(A, B))` = `(NOT A) AND (NOT B)`
- `SWITCH(TRUE(), ...)` — ตรวจจากบนลงล่าง หยุดทันทีที่เจอเงื่อนไข `TRUE` ตัวแรก (อ่านง่ายกว่า Nested `IF`):
  ```dax
  Sale Category =
  SWITCH(
      TRUE(),
      [Total Sales] > 200000, "Excellent",
      [Total Sales] > 100000, "Good",
      "Normal"
  )
  ```
- `BLANK()` คือค่า `NULL` (ไม่เท่ากับ `0` และไม่เท่ากับ `""`) ใช้คู่กับ `ISBLANK()` และ `IFERROR()` เพื่อซ่อนแถวที่ไม่ต้องการแสดงใน Visual

## 3. Iterators (`X`-Functions), `FILTER()` & `CALCULATE()`

- **`SUMX(<table>, <expression>)`**: วนลูปคำนวณ expression ทีละแถวก่อนแล้วค่อยรวมผลลัพธ์
  ```dax
  Filter Customer1021 =
  SUMX(
      FILTER(FactSales, FactSales[CustomerKey] > 1020),
      FactSales[SalesAmount] - FactSales[Quantity] * FactSales[UnitPrice] * 0.70
  )
  ```
- **ตระกูล Count**:
  - `COUNT(col)` = นับเฉพาะตัวเลขที่ไม่ว่าง
  - `COUNTA(col)` = นับทุกค่าที่ไม่ว่าง (รวมข้อความ)
  - `COUNTROWS(table)` = นับจำนวนแถวทั้งหมดของตาราง (มักใช้ครอบ `FILTER(...)`)
  - `COUNTX(table, expr)` = นับผลลัพธ์จาก expression ที่ไม่ว่างทีละแถว
- **`CALCULATE(<expression>, <filter1>, ...)`**: เปลี่ยนบริบทการกรอง (**Filter Context**) ก่อนประเมินสูตร
  ```dax
  Total Profit Calculate =
  CALCULATE(
      SUM(FactSales[Estimated Profit C]),
      FactSales[StoreName] = "Store-01"
  )
  ```

---
ต่อไป → [[05-DAX-Math-Text-and-Time-Intelligence]]
