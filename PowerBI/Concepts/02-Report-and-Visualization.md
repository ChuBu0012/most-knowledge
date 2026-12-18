---
title: "Report & Data Visualization (Weeks 03–05)"
topic: powerbi
type: concept
status: published
updated: 2026-12-18
aliases:
  - edit interaction
  - sync slicer
  - drillthrough
  - bookmark power bi
  - visual power bi
tags: [powerbi, visualization, report, interaction, tooltip, drillthrough]
---

# Report & Data Visualization (Weeks 03–05)

> กลับหน้าแผนที่ → [[PowerBI-Home|Power BI Home]]

## 1. On-object Interaction & Column Tools

- เปิดใช้ที่ `File → Options and settings → Preview features → On-object interaction`
- **กรอบมุมสี่เหลี่ยม** = โหมด Format กราฟ (คลิกส่วนใดของกราฟจะขึ้น Format ของส่วนนั้น)
- **กรอบมุมวงกลม** = โหมด Interact กับกราฟอื่น
- **Column Tools**: คลิกฟิลด์ใน Data Pane เพื่อปรับ Comma คั่นหลักพัน, Data Type, Format วันที่ และหน่วยแสดงผล (เช่น Thousands)
- **Date Hierarchy**: หากเลือกบางระดับต้องเลือกจากใหญ่ไปเล็ก (`Year → Month`) หรือเปลี่ยนจาก `Date Hierarchy` เป็น `Date` ปกติเมื่อไม่ต้องการแตกชั้น

## 2. การโต้ตอบและการนำทาง (Interactions & Navigation)

| ฟีเจอร์ | เมนูใน Power BI | การใช้งานหลัก |
| :--- | :--- | :--- |
| **Edit Interaction** | `Format → Edit interactions` | สลับพฤติกรรมกราฟจาก `Highlight` เป็น `Filter` ให้เห็นสัดส่วนชัดขึ้น |
| **Conditional Formatting** | `Format your visual → Cell elements` | ใส่ Data Bars หรือเปลี่ยนสีตัวอักษรตามเงื่อนไขใน Table/Matrix |
| **Bookmark** | `View → Bookmarks` | จำสถานะหน้ากราฟ (เลือก `Selected visuals` เมื่ออยากจำเฉพาะ Slicer) |
| **Sync Slicer** | `View → Sync slicers` | ให้ Slicer ตัวเดียวกรองข้อมูลข้ามหลายหน้าพร้อมกันได้ |
| **Tooltip (Report Page)** | สร้างหน้าใหม่ → `Page information → Tooltip` | แสดงกราฟย่อยเมื่อ hover บน Field เป้าหมายทั่วทั้งไฟล์ |
| **Drillthrough** | `Page information → Drillthrough` | คลิกขวาเจาะรายละเอียดข้ามหน้า (Power BI สร้างปุ่ม `Back` ให้อัตโนมัติ) |

## 3. Visuals ขั้นสูง & ข้อควรระวัง

- **Gauge**: ค่าเริ่มต้นจะชี้ที่ครึ่งหนึ่งเสมอ — ต้องตั้ง Min/Max ที่ `Format visual → Gauge axis`
- **KPI**: ต้องใส่ครบ 3 ช่อง (`Value`, `Trend axis`, `Target`) และหากค่าน้อยคือดี (เช่น จำนวนผู้เสียชีวิตจากอุบัติเหตุ) ให้ตั้ง Direction เป็น **Low is good**
- **Map / Filled Map**: ต้องเปิดสิทธิ์ก่อนที่ `File → Options and settings → Security → Map and filled map visuals`
- **การเลือกกราฟ**:
  - `Ribbon Chart` → ดูอันดับที่สลับขึ้น-ลงตามเวลา
  - `Waterfall` → ดูผลรวมสะสม (Cumulative)
  - `Funnel` → ดูลำดับขั้น (Sequential) หรือสัดส่วนเทียบ 100%
  - `Small Multiples` → แตกกราฟย่อยหลายกลุ่มในสเกลเดียวกัน
  - `Line Chart + Analytics Pane` → เพิ่ม Trend line, Min/Max และ Forecasting

---
ต่อไป → [[03-Power-Query-Transform]]
