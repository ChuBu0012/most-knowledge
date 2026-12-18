---
title: "DAX: เขียน CALCULATE, Iterators (SUMX) และ SWITCH"
topic: powerbi
type: how-to
status: published
updated: 2026-12-18
aliases:
  - dax calculate
  - CALCULATE
  - SUMX
  - COUNTROWS FILTER
  - SWITCH TRUE
  - เขียนสูตร dax
  - measure vs calculated column
tags: [powerbi, how-to, dax, calculate, iterators]
---

# DAX: เขียน `CALCULATE`, Iterators (`SUMX`) และ `SWITCH`

> [!summary] ใช้เมื่อไร / คืออะไร
> ใช้เมื่อต้องการสร้าง **Explicit Measure** ที่คำนวณแบบ Dynamic ตาม Slicer/Visual โดยเลือกเครื่องมือให้ถูกงาน:
> - **`CALCULATE`** = เปลี่ยน/เพิ่ม Filter Context ก่อนคำนวณ
> - **`SUMX` / `COUNTX`** (Iterators) = คำนวณทีละแถวแล้วค่อยรวม (ไม่ต้องสร้าง Calculated Column ให้เปลือง RAM)
> - **`SWITCH(TRUE(), ...)`** = แทน Nested `IF` หลายชั้นให้อ่านง่าย

---

## วิธีใช้ & ตัวอย่างจริง

### 1. เปลี่ยนเงื่อนไขการกรองด้วย `CALCULATE`
```dax
// ยอดขายเฉพาะภาคเหนือ
North Sales =
CALCULATE(
    [Total Sales],
    FactSales[Region] = "North"
)

// นับจำนวนพนักงานที่ยังไม่ลาออก (ResignationDate เป็นค่าว่าง)
Active Employees =
COUNTROWS(
    FILTER(HR, ISBLANK(HR[ResignationDate]))
)
```

### 2. คำนวณทีละแถวก่อนรวมยอดด้วย `SUMX` (Iterator)
ใช้แทนการสร้างคอลัมน์ `Qty * Price` ในตาราง:
```dax
// ยอดขายรวมเฉพาะออเดอร์ที่ซื้อมากกว่า 10 ชิ้น
Bulk Order Revenue =
SUMX(
    FILTER(FactSales, FactSales[Quantity] > 10),
    FactSales[Quantity] * FactSales[UnitPrice]
)
```

### 3. จัดกลุ่มหลายระดับด้วย `SWITCH(TRUE(), ...)`
```dax
Sale Category =
SWITCH(
    TRUE(),
    [Total Sales] > 200000, "Excellent",
    [Total Sales] > 100000, "Good",
    "Normal"
)
```

### 4. กันค่าว่าง (`BLANK`) และกันหารศูนย์ (`DIVIDE`)
```dax
Sales Display = IF(ISBLANK([Total Sales]), 0, [Total Sales])
Profit Margin % = DIVIDE([Total Profit], [Total Sales], 0)
```

---

## ตรวจว่าสำเร็จ

- ลองคลิกเลือกค่าใน Slicer (เช่น `Year`, `Region`) แล้วดูว่า Measure เปลี่ยนค่าตาม Filter Context ทันที
- ตรวจยอดรวมแถวล่างสุด (Total Row) ใน Table Visual ว่าคำนวณถูกต้อง (โดยเฉพาะสูตรที่ใช้ `SUMX` หรือ `DIVIDE`)

---

## ข้อควรระวัง / ถ้าไม่ได้

- **สับสนระหว่าง Calculated Column กับ Measure:** ถ้าจะเอาไปใส่เป็นแกน Slicer / Row / Relationship ต้องใช้ **Calculated Column**; ถ้าจะเอาไปคำนวณตัวเลขรวม (ยอดขาย, %, ค่าเฉลี่ย) ให้ใช้ **Measure** เสมอ
- **`BLANK()` ไม่เท่ากับ `0` และไม่เท่ากับ `""`:** ใช้ `ISBLANK(...)` เสมอเวลาเช็กค่าว่าง
- **ลำดับใน `SWITCH(TRUE(), ...)` ผิด:** `SWITCH` ตรวจจากบนลงล่างและหยุดทันทีที่เจอเงื่อนไขแรกที่เป็น `TRUE` → ให้เรียงเงื่อนไขที่แคบ/ค่าสูงไว้ด้านบนสุด

---

## ลึกกว่านี้

[[04-DAX-Fundamentals-and-Context]] · [[05-DAX-Math-Text-and-Time-Intelligence]] · [[PowerBI-DAX-and-M-Cheatsheet]]
