---
title: How-To: สร้าง PivotTable, PivotChart และ Slicer Dashboard
topic: excel
type: how-to
status: published
updated: 2026-12-18
aliases:
  - pivottable
  - pivotchart
  - slicer timeline
  - report connections
  - สร้าง pivot table
  - ทำ dashboard excel
tags: [excel, how-to, pivot-table, charts, dashboard, slicer]
---

# How-To: สร้าง PivotTable, PivotChart และ Slicer Dashboard

> กลับหน้าหลัก → [[Excel-Home]]

## ใช้เมื่อไร / คืออะไร
ใช้เมื่อต้องการสรุปข้อมูลหลักพัน–หลักแสนแถวเป็นรายงานพร้อมกราฟและปุ่มกดกรอง (Slicer / Timeline) ที่โต้ตอบได้ทันทีโดยไม่ต้องเขียนสูตรซับซ้อน

## วิธีใช้ & ตัวอย่างจริง

### 1. เตรียมข้อมูลต้นทางและสร้าง PivotTable แรก
1. จัดข้อมูลให้เป็น Tabular (1 Header แถวเดียว, ไม่มีแถวว่าง, ไม่มี Merged Cells) แล้วกด `Ctrl + T` (Win) / `Cmd + T` (Mac) ตั้งชื่อ Table ว่า `SalesData`
2. คลิกใน `SalesData` → `Insert > PivotTable` → เลือก `New Worksheet` (ตั้งชื่อชีตว่า `Dashboard`) → `OK`
3. ลากฟิลด์ลง 4 ช่อง: `Region` → **Rows**, `Sales` → **Values**
4. **ตั้ง Number Format ให้ถาวร:** คลิกขวาที่ตัวเลขใน Pivot → `Value Field Settings... > Number Format` (มุมซ้ายล่าง) → เลือก Number/Currency → `OK`

### 2. สร้าง PivotTable ที่ 2 (แนวโน้มรายเดือน) และ Group วันที่
1. กลับไปที่ `SalesData` → `Insert > PivotTable` → เลือก `Existing Worksheet` วางในชีต `Dashboard` ถัดจากตารางแรก
2. ลาก `OrderDate` → **Rows** (คลิกขวาที่วันที่ → `Group...` → เลือก `Years` และ `Months`), ลาก `Sales` → **Values**

### 3. สร้าง PivotChart และเพิ่ม Slicer + Timeline
1. **สร้าง PivotChart:**
   - **Windows:** คลิกใน PivotTable → `PivotTable Analyze > PivotChart`
   - **Mac:** คลิกใน PivotTable → แท็บ `Insert` → เลือกประเภทกราฟ (Column / Line) กราฟจะผูกกับ PivotTable อัตโนมัติ
2. **เพิ่มตัวกรอง Interactive:**
   - คลิกใน PivotTable → `PivotTable Analyze > Insert Slicer` (เลือก `Category`)
   - คลิกใน PivotTable → `PivotTable Analyze > Insert Timeline` (เลือก `OrderDate`)

### 4. เชื่อม 1 Slicer คุมหลาย PivotTables พร้อมกัน (`Report Connections`)
1. คลิกที่ Slicer → แท็บ `Slicer > Report Connections` → ติ๊กเลือกทั้ง `PivotTable1` และ `PivotTable2` → `OK`
2. ทำซ้ำกับ Timeline (`Timeline > Report Connections`)

## ตรวจว่าสำเร็จ
- ลองคลิกเลือกหมวดสินค้าใน Slicer หรือลากช่วงเดือนใน Timeline: ทั้ง PivotTable และ PivotChart ทุกตัวบนชีต `Dashboard` ต้องขยับตามพร้อมกันทันที
- เมื่อเพิ่มแถวใหม่ใน `SalesData` แล้วกด Refresh (`Alt + F5` บน Win หรือ `PivotTable Analyze > Refresh` / Auto Refresh ใน M365) ยอดรวมต้องอัปเดต

## ข้อควรระวัง / ถ้าไม่ได้
- **ตัวเลขขึ้นเป็น `Count of Sales` แทน `Sum`:** คอลัมน์ยอดขายมีช่องว่างหรือข้อความปน ให้แก้ข้อมูลต้นทางหรือคลิกขวา → `Summarize Values By > Sum`
- **Format ตัวเลขหายทุกครั้งที่ Refresh:** เพราะจัดรูปแบบจากแท็บ Home — ต้องตั้งใน `Value Field Settings > Number Format` เท่านั้น
- **`Report Connections` ไม่เห็นอีก PivotTable:** ทั้งสอง PivotTable ต้องสร้างจากแหล่งข้อมูล (`SalesData`) เดียวกัน

## ลึกกว่านี้
- [[04-Excel-Charts-PivotTables-and-Dashboards]]
