---
title: 03. Excel Tables, Sort/Filter, Data Cleaning & Validation
topic: excel
type: concept
status: published
updated: 2026-12-18
aliases:
  - excel table concept
  - structured references
  - data cleaning excel
  - conditional formatting rules
tags: [excel, concept, table, data-cleaning, validation]
---

# 03. Excel Tables, Sort/Filter, Data Cleaning & Validation

> กลับหน้าหลัก → [[Excel-Home]] · วิธีทำเร็ว → [[Excel-Tables-Conditional-Formatting-and-Validation]]

## 1. ทำไม Excel Table (`Ctrl+T` / `Cmd+T`) จึงเหนือกว่า Plain Range
1. **Auto-Expanding:** เมื่อเพิ่มแถวหรือคอลัมน์ติดกัน ขอบเขต Table, ลายสลับสี, สูตร, กราฟ และ PivotTable ที่ผูกไว้จะขยายตามอัตโนมัติ
2. **Calculated Columns:** พิมพ์สูตรในแถวเดียว สูตรจะเติมลงทุกแถวในคอลัมน์นั้นทันที
3. **Structured References:** อ่านง่ายกว่าพิกัดเซลล์ เช่น `=[@Qty]*[@UnitPrice]` หรือ `=SUM(tblSales[Subtotal])`
4. **Total Row (`Ctrl+Shift+T`):** เบื้องหลังใช้ `=SUBTOTAL(109, [Subtotal])` คำนวณเฉพาะแถวที่ผ่านการกรอง

## 2. Sort, AutoFilter & Data Cleaning
- **Multi-level Sort (`Data > Sort`):** เรียงลำดับหลายชั้น (เช่น Department A→Z แล้วตามด้วย Sales มาก→น้อย) และใช้ Custom List (เช่น `High, Medium, Low`)
- **Remove Duplicates (`Data > Remove Duplicates`):** ลบแถวซ้ำถาวรโดยเลือกคอลัมน์คีย์หลัก (ควรสำรองชีตก่อนเสมอ)
- **Text to Columns vs `TEXTSPLIT`:** `Text to Columns` แยกครั้งเดียวจบ (Static) ส่วน `=TEXTSPLIT(A2, ",")` ใน Excel 365 เป็น Dynamic อัปเดตอัตโนมัติ

## 3. Conditional Formatting & Rule Priority
- จัดการลำดับกฎได้ที่ `Home > Conditional Formatting > Manage Rules...` (กฎบนสุดทำงานก่อน สามารถติ๊ก `Stop If True` เพื่อหยุดกฎถัดไป)
- กฎแบบสูตรต้องคืนค่า `TRUE`/`FALSE` และอ้างอิงสัมพันธ์กับ **แถวบนซ้ายสุดของช่วง `Applies to`** เสมอ (เช่น คลุม `A2:F50` ใช้ `=$D2="Paid"`)

## 4. Data Validation & Error Alert Levels
- **Stop (กากบาทแดง):** บล็อกไม่ให้บันทึกค่าที่ผิดกฎเด็ดขาด
- **Warning (สามเหลี่ยมเหลือง):** เตือนแต่ผู้ใช้กด Yes ฝืนบันทึกได้
- **Information (ไอคอนตัว i):** แจ้งเตือนเฉยๆ กด OK บันทึกได้ทันที
- *ข้อควรระวัง:* การ Copy & Paste ปกติจากภายนอกจะเขียนทับกฎ Data Validation ทิ้ง ควรใช้ **Paste Values** และตรวจด้วย `Data > Data Validation > Circle Invalid Data`
