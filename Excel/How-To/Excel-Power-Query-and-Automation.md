---
title: How-To: Power Query Unpivot, GROUPBY, LAMBDA & Goal Seek
topic: excel
type: how-to
status: published
updated: 2026-12-21
aliases:
  - รวมไฟล์ power query
  - unpivot excel
  - สูตร groupby lambda
  - unpivot power query
  - groupby excel
  - lambda scan excel
  - goal seek break even
tags: [excel, how-to, power-query, groupby, lambda, goal-seek]
---

# How-To: Power Query Unpivot, `GROUPBY`, `LAMBDA` & Goal Seek

> กลับหน้าหลัก → [[Excel-Home]] · หลักการเชิงลึก → [[05-Excel-Power-Query-Data-Model-and-Modern-365]]

## ใช้เมื่อไร / คืออะไร
ใช้เมื่อต้องการแปลงตารางรายเดือนแนวนอนให้พร้อมทำ PivotTable (`Power Query Unpivot`), สรุปตารางด้วยสูตรเดียว (`GROUPBY`), สร้าง Running Total แบบ Spill (`SCAN + LAMBDA`) หรือหาจุดคุ้มทุน (`Goal Seek`)

## วิธีใช้ & ตัวอย่างจริง

### 1. Unpivot ตารางรายเดือนด้วย Power Query
1. คลิกในตารางที่มีหัวคอลัมน์ `Product | Jan | Feb | Mar` → กด `Data > From Table/Range`
2. ใน Power Query Editor คลิกเลือกคอลัมน์ `Product` → คลิกขวา → **`Unpivot Other Columns`**
3. เปลี่ยนชื่อคอลัมน์เป็น `Month` และ `Sales` → กด `Home > Close & Load`

### 2. สรุปยอดขายแบบ PivotTable ด้วยสูตร `GROUPBY` (Excel 365)
```excel
=GROUPBY(A1:A50, C1:C50, SUM, 3, 0, -2)
```
- `3` = ข้อมูลมี Header และแสดง Header ในผลลัพธ์ | `-2` = เรียงคอลัมน์ที่ 2 จากมากไปน้อย

### 3. สร้าง Running Total แบบ Dynamic Spill ด้วย `SCAN` + `LAMBDA`
```excel
=SCAN(0, B2:B10, LAMBDA(acc, x, acc+x))
```
- คำนวณยอดสะสมทีละแถวโดยอัตโนมัติ ไม่ต้องลากสูตรลง

### 4. หาจุดคุ้มทุน (Break-even) ด้วย Goal Seek
1. ไปที่ `Data > What-If Analysis > Goal Seek`
2. ตั้ง `Set cell`: ช่องกำไรสุทธิ (`=Price*Units - FixedCost`) | `To value`: `0` | `By changing cell`: ช่องจำนวนขาย (`Units`)
3. กด `OK` เพื่อดูจำนวนหน่วยขั้นต่ำที่คุ้มทุน

## ตรวจว่าสำเร็จ
- หลัง `Close & Load` ใน Power Query เมื่อเพิ่มเดือน `Apr` แล้วกด `Data > Refresh All` ข้อมูลใหม่ต้องไหลเข้าตาราง Pivot อัตโนมัติ
- สูตร `GROUPBY` และ `SCAN` ต้องอัปเดตทันทีที่แก้ตัวเลขต้นทาง

## ข้อควรระวัง / ถ้าไม่ได้
- **ขึ้น `#CALC!` ใน `LAMBDA`:** ตรวจว่าทดสอบใส่ค่าในวงเล็บต่อท้ายแล้วหรือยัง เช่น `=LAMBDA(x, x*1.07)(100)`
- **Power Query หาไฟล์ไม่เจอ:** หลีกเลี่ยงการย้ายโฟลเดอร์ไฟล์ต้นทาง หรือใช้ Path แบบ SharePoint/OneDrive เมื่อแชร์ทีม
