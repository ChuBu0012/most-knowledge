---
title: "Power Query: แปลงตาราง Multi-Header ด้วย Unpivot"
topic: powerbi
type: how-to
status: published
updated: 2026-12-18
aliases:
  - power query unpivot
  - unpivot multi-header
  - fill down ไม่ทำงาน
  - แยกคอลัมน์หลายหัว
  - transpose fill down unpivot
tags: [powerbi, how-to, power-query, unpivot]
---

# Power Query: แปลงตาราง Multi-Header ด้วย Unpivot

> [!summary] ใช้เมื่อไร / คืออะไร
> ใช้เมื่อได้ไฟล์ Excel ที่ **หัวตารางซ้อนกัน 2 ชั้น** (เช่น แถวบนเป็นปี `2024 | 2025` แบบ Merge Cell, แถวล่างเป็นไตรมาส `Q1 | Q2 | Q3 | Q4`) และต้องการแปลงเป็นตารางยาว (Tidy / Star Schema) เพื่อเอาไปสร้าง Visual และเขียน DAX ได้ง่าย

---

## วิธีใช้ & ตัวอย่างจริง

💻 **ทำใน Power BI Desktop → Transform Data (Power Query Editor)**

1. **Transpose ตาราง** (กลับแถวเป็นคอลัมน์เพื่อให้หัวตารางที่เคย Merge กลายมาอยู่แนวตั้ง):
   - ไปที่แท็บ `Transform` → `Transpose`
2. **เปลี่ยนช่องว่าง (`""`) เป็น `null`** (สำคัญมาก — `Fill Down` ทำงานกับ `null` เท่านั้น):
   - เลือกคอลัมน์หัวตารางชั้นบน → `Transform` → `Replace Values`
   - `Value To Find`: ปล่อยว่าง (หรือพิมพ์ช่องว่างถ้ามี) → `Replace With`: `null`
3. **Fill Down เติมค่าที่หายจาก Merge Cell**:
   - คลิกขวาคอลัมน์นั้น → `Fill` → `Down`
4. **รวมหัวตาราง 2 ชั้นเข้าด้วยกัน** (ถ้าต้องการ) หรือ **Transpose กลับ**:
   - แท็บ `Transform` → `Transpose` กลับเป็นแนวนอน
   - แท็บ `Home` → `Use First Row as Headers`
5. **Unpivot คอลัมน์ตัวเลข**:
   - เลือกคอลัมน์ที่เป็น Key คงที่ (เช่น `Product`, `Region`)
   - คลิกขวา → **`Unpivot Other Columns`** (ปลอดภัยกว่า `Unpivot Columns` เมื่อในอนาคตมีเดือน/ปีเพิ่มเข้ามา)
6. แยกคอลัมน์ `Attribute` (ถ้ามีคั่นด้วย `_` หรือ `-`) ด้วย `Split Column by Delimiter` แล้วตั้ง Data Type ให้ครบ

---

## ตรวจว่าสำเร็จ

- ตารางปลายทางมีคอลัมน์คงที่ (เช่น `Product`, `Year`, `Quarter`, `Value`) ไม่มีคอลัมน์ที่ชื่อเป็นเดือน/ปีเรียงออกไปทางขวา
- คอลัมน์ตัวเลขมีไอคอน `1.2` หรือ `123` (ไม่ใช่ `ABC`) และไม่มีแถว `Error` ใน Column Quality bar

---

## ข้อควรระวัง / ถ้าไม่ได้

- **กด `Fill Down` แล้วไม่ยอมเติมค่า:** ช่องว่างเป็น empty string `""` ไม่ใช่ `null` → ย้อนไปทำข้อ 2 (`Replace Values` → `null`) ก่อน
- **ข้อมูลเดือนใหม่หายตอน Refresh:** ตรวจใน Formula Bar ว่าใช้ `Table.UnpivotOtherColumns` (เลือกคอลัมน์คงที่แล้ว Unpivot ที่เหลือ) ไม่ใช่ `Table.Unpivot` แบบ fix ชื่อคอลัมน์
- **Error วันที่ `DMY/MDY`:** คลิกไอคอนชนิดข้อมูลที่หัวคอลัมน์ → **`Using Locale...`** แทนการเปลี่ยนเป็น `Date` ตรงๆ

---

## ลึกกว่านี้

[[03-Power-Query-Transform]] · [[PowerBI-DAX-and-M-Cheatsheet]] · [[01-Data-Warehouse-and-Star-Schema]]
