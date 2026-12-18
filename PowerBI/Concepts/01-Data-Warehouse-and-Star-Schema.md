---
title: "Data Warehouse & Star Schema (Weeks 01–02)"
topic: powerbi
type: concept
status: published
updated: 2026-12-18
aliases:
  - star schema
  - fact table
  - dimension table
  - OLTP vs OLAP
  - data warehouse
tags: [powerbi, data-warehouse, star-schema, modeling]
---

# Data Warehouse & Star Schema (Weeks 01–02)

> กลับหน้าแผนที่ → [[PowerBI-Home|Power BI Home]]

## 1. Operational DB (OLTP) vs Data Warehouse (OLAP)

| มิติ | Operational DB (OLTP) | Data Warehouse (OLAP) |
| :--- | :--- | :--- |
| จุดประสงค์ | บันทึกธุรกรรมรายวัน (Insert/Update เร็ว) | วิเคราะห์แนวโน้มและตัดสินใจทางธุรกิจ |
| โครงสร้าง | Normalized ลดความซ้ำซ้อน | Star Schema เพื่อ query เร็วและเข้าใจง่าย |
| ประวัติข้อมูล | มักเก็บเฉพาะสถานะปัจจุบัน | Non-Volatile เก็บย้อนหลังหลายปี (Time-Variant) |

## 2. โครงสร้าง Star Schema

```mermaid
flowchart LR
    D1["DimDate (1)"] -->|1:*| F["FactSales (*)"]
    D2["DimProduct (1)"] -->|1:*| F
    D3["DimCustomer (1)"] -->|1:*| F
```

- **Fact Table**: เก็บตัวเลขเหตุการณ์ที่วัดผลได้ (Measures เช่น `SalesAmount`, `Quantity`, `ExamScore`) + Foreign Keys
- **Dimension Table**: เก็บคุณลักษณะที่ใช้กรอง/จัดกลุ่ม (Who, What, When, Where)
- **Relationship มาตรฐาน**: `One-to-Many (1:*)` ทิศทางเดียวจาก **Dimension → Fact**

> [!warning] ถ้ายังไม่เชื่อม Relationship
> เมื่อดึงคอลัมน์จาก Dimension ที่ไม่ได้เชื่อมกับ Fact ไปวางใน Matrix ค่า Measure จะแสดงเป็น **Grand Total ซ้ำทุกแถว** เพราะ Filter Context ไม่สามารถไหลไปยัง Fact Table ได้

## 3. แนวทาง HW1: Course Evaluation Star Schema

- **ปัญหา**: คะแนนสอบระบุตัวนักศึกษาได้ แต่คะแนนประเมินรายวิชา (Delivery, Content, Overall) เป็นแบบ **Anonymous** (ไม่มี `StudentID`)
- **ทางออก**: แยกเป็น 2 Fact Tables ตาม Grain ที่ต่างกัน
  1. `FactExamResults` เชื่อม `DimStudent`, `DimCourse`, `DimProgram`, `DimAcademicYear`
  2. `FactCourseEvaluation` เชื่อม `DimCourse`, `DimLecturer`, `DimProgram`, `DimAcademicYear`

## 4. ขั้นตอนก่อนเริ่มสร้าง Report (Week 02)

1. กด `Home → Get Data` นำเข้าข้อมูล (เช่น `02 Financial Sample 4 Student.xlsx`)
2. เปิด **Table/Data View** ตรวจคอลัมน์, Data Type และสัญลักษณ์ `Σ` (Default Summarization)
3. ตั้งคำถามธุรกิจที่ต้องการตอบก่อนเริ่มลากกราฟ

---
ต่อไป → [[02-Report-and-Visualization]]
