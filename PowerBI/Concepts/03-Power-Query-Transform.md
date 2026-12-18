---
title: "Power Query & Data Transformation (Weeks 07–11)"
topic: powerbi
type: concept
status: published
updated: 2026-12-18
aliases:
  - power query
  - merge vs append
  - duplicate vs reference
  - using locale
  - transform data
tags: [powerbi, power-query, m-language, etl, unpivot]
---

# Power Query & Data Transformation (Weeks 07–11)

> กลับหน้าแผนที่ → [[PowerBI-Home|Power BI Home]] · รวมสูตร M → [[PowerBI-DAX-and-M-Cheatsheet]]

## 1. Duplicate vs Reference & Remove Columns

- **Duplicate**: คัดลอก Query แยกอิสระ (ต้นฉบับเปลี่ยน ลูกไม่เปลี่ยน)
- **Reference**: อ้างอิงผลลัพธ์จาก Query ต้นฉบับโดยตรง (ต้นฉบับเปลี่ยน ลูกเปลี่ยนตาม)
- **Remove Columns** (`Table.RemoveColumns`): ลบเฉพาะชื่อที่ระบุ → คอลัมน์ใหม่ในอนาคตจะติดมาด้วย
- **Remove Other Columns** (`Table.SelectColumns`): เก็บเฉพาะชื่อที่ระบุ → คอลัมน์ใหม่ในอนาคตจะ**ไม่**ตามมา
- **Split Column by Position**: เริ่มนับ Index ตัวแรกที่ `0` (เช่น `15, 20, 25` ตัดครั้งละ 5 ตัวอักษร)

## 2. Merge Queries vs Append Queries

| คำสั่ง | ทิศทาง | เทียบกับ SQL | ตัวอย่างในคลาส |
| :--- | :--- | :--- | :--- |
| **Merge Queries** | แนวนอน (เพิ่มคอลัมน์) | `JOIN` (Left/Right/Inner/Full/Anti) | `Sales` Join `Product_Info.xlsx` หรือ `Supplier_Info.csv` |
| **Append Queries** | แนวตั้ง (ต่อแถว) | `UNION ALL` | `Sales_2023` + `Sales_2024`, `Inventory` + `Inventory_Archive`, หรือ `Folder` (`group-a..c.json`) |

- ใช้ **Enter Data** สร้างแถวที่ตกหล่นแล้วนำมา Append เข้าตารางหลักได้
- ค่า `0` ที่เกิดจากข้อมูลขาดหายควร **Replace Values `0 → null`** เพื่อไม่ให้ดึงค่าเฉลี่ย (`AVERAGE`) ผิดเพี้ยน

## 3. สูตรแก้ตาราง Multi-Header Unpivot (IMDB Top 250 / HR Workforce)

```mermaid
flowchart LR
    A["Transpose"] --> B["Replace '' → null"]
    B --> C["Fill Down"]
    C --> D["Use First Row\nas Headers"]
    D --> E["Unpivot Other\nColumns"]
```

> [!important] กฎเหล็กของ Fill Down
> คำสั่ง `Transform → Fill → Down` ทำงานเฉพาะกับค่า **`null`** เท่านั้น! ถ้าเซลล์เป็นช่องว่าง `""` (Empty String) จะกด Fill Down ไม่ติด — ต้อง **Replace Values จากช่องว่างเป็น `null`** ก่อนเสมอ

## 4. List Generators (Blank Query) & Locale

- สร้าง Date Table 365 วัน:
  ```powerquery
  = List.Dates(#date(2025, 1, 1), 365, #duration(1, 0, 0, 0))
  ```
- สร้างช่วงเวลาทุก 15 นาที (96 รอบ):
  ```powerquery
  = List.Times(#time(0, 0, 0), 96, #duration(0, 0, 15, 0))
  ```
- สร้างเลขลำดับ: `= List.Numbers(1, 99, 2)`
- **Using Locale**: เมื่อรูปแบบวันที่ (`DD/MM/YYYY` vs `MM/DD/YYYY`) หรือตัวเลขยุโรป (`3.000,00`) ไม่ตรงกับเครื่อง ห้ามเปลี่ยน Data Type ตรงๆ ให้คลิกไอคอนชนิดข้อมูลที่หัวคอลัมน์ → **Using Locale...** (หรือใช้ `Number.FromText`)
- **Conditional Column + Fill Down**: ใช้แยกคอลัมน์ที่รวม Year/Quarter/Month ปนกัน (เช่น `PivotFinance.xlsx`) แล้ว Merge ปี+เดือน → แปลงเป็น Date → ลบ Error rows
- **Column Quality & Column Distribution** (แท็บ `View`): ใช้ตรวจ % Valid / Error / Empty และค่าซ้ำทันที

---
ต่อไป → [[04-DAX-Fundamentals-and-Context]]
