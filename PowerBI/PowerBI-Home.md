---
title: Power BI Knowledge Base Home
topic: powerbi
type: hub
status: published
updated: 2026-12-18
aliases:
  - powerbi home
  - power bi home
  - แผนที่ความรู้ power bi
  - INT502
  - INT520
tags: [powerbi, dax, power-query, data-visualization, knowledge-base, index]
---

# Power BI: แผนที่ความรู้ (INT502 / INT520)

> กลับหน้าแผนที่รวม → [[START-HERE]] · ค้นสูตรเร็ว (DAX & Power Query M) → [[PowerBI-DAX-and-M-Cheatsheet]] · เตรียมไฟล์ต้นทางใน Excel → [[Excel-Home]]
> ไฟล์โปรเจกต์เว็บทบทวน Interactive: `~/Desktop/PowerBI/learning-web/` (`npm run dev`)

## ⚡ เริ่มต้นใช้งานด่วน (How-To)

- [[PowerBI-Unpivot-Multi-Header-Table]]: แปลงตาราง Excel หัวซ้อนหลายชั้นด้วย `Transpose → Replace ""→null → Fill Down → Unpivot Other Columns`
- [[PowerBI-Create-Date-Table-and-Time-Intelligence]]: สร้าง Date Table ด้วย `List.Dates` และสูตร `TOTALYTD`, `SAMEPERIODLASTYEAR`, `PREVIOUSMONTH`, `DATEADD`
- [[PowerBI-Write-DAX-CALCULATE-and-Iterators]]: เขียน `CALCULATE`, `SUMX`/`FILTER`, `SWITCH(TRUE(), ...)` และ `DIVIDE`/`ISBLANK`

## อ่านตามลำดับนี้

```mermaid
flowchart LR
    A["01-02 Data Warehouse\n& Star Schema"] --> B["03-05 Report &\nVisualization"]
    B --> C["07-11 Power Query\n& Transform"]
    C --> D["13-14 DAX Core\n& CALCULATE"]
    D --> E["15-16 Time Intelligence,\nText & Overall Q1-Q10"]
```

## เนื้อหาหลัก (4 Tracks · 17 สัปดาห์)

1. [[01-Data-Warehouse-and-Star-Schema]]: OLTP vs OLAP, Fact vs Dimension, ความสัมพันธ์ `1:*` และแนวทางออกแบบ HW1
2. [[02-Report-and-Visualization]]: On-object interaction, Edit Interaction (`Filter` vs `Highlight`), Gauge/KPI/Map, Bookmark, Sync Slicer, Tooltip & Drillthrough
3. [[03-Power-Query-Transform]]: Duplicate vs Reference, Merge vs Append, สูตร Multi-header Unpivot (`Transpose` → `Replace ""→null` → `Fill Down`), `List.Dates`, Locale และ Conditional Column
4. [[04-DAX-Fundamentals-and-Context]]: Calculated Column vs Measure, Logical (`IF`, `SWITCH`, `NOT`, `BLANK`), Iterators (`SUMX`, `COUNTX`, `COUNTROWS`), `FILTER` และ `CALCULATE`
5. [[05-DAX-Math-Text-and-Time-Intelligence]]: `ABS`/`SIGN`, Text Functions, กฎ Date Table (`1:*`), Time Intelligence 6 ตัวหลัก, สรุปเฉลย Q1–Q10 และเกณฑ์ Project II

## อ้างอิงเร็ว

- [[PowerBI-DAX-and-M-Cheatsheet]]: ตารางรวมสูตร DAX, Power Query M และข้อควรระวังที่ออกบ่อย

## สัปดาห์ที่ข้าม (Milestones)

- **Week 06** (`06_present_week_skip`): นำเสนอ Dashboard ช่วงแรก
- **Week 12** (`12_exam_skip`): สอบกลางภาค (Data Warehouse + Visualization + Power Query)
- **Week 17** (`17_present_week_skip`): นำเสนอ Group Project II
