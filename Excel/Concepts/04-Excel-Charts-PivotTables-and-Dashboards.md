---
title: 04. Charts, PivotTables & Interactive Dashboards
topic: excel
type: concept
status: published
updated: 2026-12-18
aliases:
  - excel charts guide
  - pivottable concept
  - combo chart secondary axis
  - pivot auto refresh
tags: [excel, concept, charts, pivot-table, dashboard]
---

# 04. Charts, PivotTables & Interactive Dashboards

> กลับหน้าหลัก → [[Excel-Home]] · วิธีสร้าง Dashboard ทีละขั้น → [[Excel-Build-PivotTable-Chart-and-Slicer-Dashboard]]

## 1. กรอบการเลือกกราฟ (Which Chart to Use)
| ประเภทกราฟ | เหมาะกับงาน | Best Practice |
| :--- | :--- | :--- |
| **Column / Bar** | เปรียบเทียบหมวดหมู่ / Ranking | แกน Y เริ่มจาก 0; เรียงค่ามาก→น้อย; Bar แนวนอนเหมาะกับชื่อยาว |
| **Line Chart** | แนวโน้มต่อเนื่องตามเวลา (Trend) | ไม่เกิน 3–5 เส้นต่อกราฟ |
| **Pie / Doughnut** | สัดส่วนรวม 100% | จำกัดไม่เกิน 5–6 ชิ้น ใช้เฉพาะค่าบวก |
| **Combo Chart** | 2 หน่วย/สเกลต่างกัน (บาท vs %) | เปิด **Secondary Axis** ให้เส้น % |
| **Sparklines** | เทรนด์จิ๋วในเซลล์เดียวรายแถว | ตั้ง Axis สเกลเท่ากันหากเปรียบเทียบระหว่างแถว |

## 2. การลดความรกของกราฟ (Decluttering)
- ตั้ง **Chart Title** แบบสรุป Insight แทนชื่อตารางเฉยๆ
- ลบ Gridlines หรือปรับสีจางลง, หากใส่ Data Labels บนแท่งแล้วให้ลบแกน Y ที่ซ้ำซ้อนออกได้
- หลีกเลี่ยงกราฟ 3D เพราะมุมเอียงทำให้สัดส่วนสายตาคลาดเคลื่อน

## 3. PivotTable Architecture & Value Settings
- **Clean Tabular Source:** 1 แถวหัวตาราง, ไม่มีแถว/คอลัมน์ว่างคั่น, ไม่มี Merged Cells และควรทำเป็น Excel Table (`Ctrl+T`)
- **4 Areas:** `Rows` (แนวนอน), `Columns` (ไขว้แนวตั้ง), `Values` (ค่าคำนวณ), `Filters` (กรองระดับบน)
- **`Show Values As`:** คำนวณ `% of Grand Total`, `% of Column Total`, `Running Total In...` โดยไม่ต้องเขียนสูตรเพิ่ม
- **Grouping:** รวมวันที่เป็น Years/Quarters/Months หรือแบ่งช่วงตัวเลข (Binning) ได้จากเมนูคลิกขวา `Group...`
- **Refresh:** Microsoft 365 มีฟีเจอร์ **Auto Refresh** (`PivotTable Analyze > Auto Refresh`) สำหรับ Table ในไฟล์เดียวกัน และยังกด Refresh ด้วยมือได้ (`Alt+F5` บน Win)

## 4. Slicers, Timeline & Report Connections
- **Slicer** ใช้กรองฟิลด์หมวดหมู่ ส่วน **Timeline** ใช้กรองฟิลด์วันที่ (รองรับทั้ง Windows และ Mac ใน Microsoft 365)
- **Report Connections** เชื่อม 1 Slicer/Timeline ให้ควบคุมหลาย PivotTable และ PivotChart พร้อมกัน (เงื่อนไข: ต้องใช้ Data Source / Pivot Cache เดียวกัน)
