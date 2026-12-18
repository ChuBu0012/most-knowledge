---
title: 01. Excel Grid, Data Types, Cell Styling & Protection
topic: excel
type: concept
status: published
updated: 2026-12-18
aliases:
  - excel grid
  - workbook worksheet
  - serial date excel
  - cell styling concept
tags: [excel, concept, basics, formatting, styling]
---

# 01. Excel Grid, Data Types, Cell Styling & Protection

> กลับหน้าหลัก → [[Excel-Home]] · วิธีทำเร็ว → [[Excel-Cell-Styling-and-Custom-Number-Format]] · [[Excel-Freeze-Panes-and-Print-Setup]]

## 1. โครงสร้าง Workbook & Grid (Microsoft 365)
- **Workbook (`.xlsx`):** 1 ไฟล์บรรจุได้หลาย Worksheet (Sheet Tab ตั้งชื่อได้สูงสุด 31 ตัวอักษร ห้ามใช้ `/ \ ? * : [ ]`)
- **Grid Limit:** 16,384 Columns (`A`–`XFD`) × 1,048,576 Rows = กว่า 1.7 หมื่นล้านเซลล์ต่อชีต
- **Name Box:** แสดง Active Cell ใช้พิมพ์ตำแหน่งเพื่อกระโดดไปเซลล์ปลายทางทันที (เช่น `Z100` + `Enter`) หรือตั้งชื่อ Named Range
- **Status Bar:** สรุป `Sum`, `Average`, `Count` อัตโนมัติทันทีที่คลุมตัวเลข

## 2. Data Types & พฤติกรรมการจัดแนวเริ่มต้น
ในโหมด General:
- **Text:** ชิดซ้ายอัตโนมัติ
- **Number / Currency / Percentage:** ชิดขวาอัตโนมัติ
- **Date / Time:** ชิดขวาอัตโนมัติ เพราะ Excel เก็บวันที่เป็น **Serial Number** (นับ `1` = 1 Jan 1900) และเก็บเวลาเป็นทศนิยมของ 1 วัน (`0.5` = 12:00 น.) — *หากพิมพ์วันที่แล้วชิดซ้าย แปลว่า Excel มองเป็น Text ไม่สามารถนำไปบวกลบหรือ Group ใน PivotTable ได้*

## 3. หลักการ Cell Styling & Number Formatting
- **Value vs Display:** Number Format เปลี่ยนแค่ **สิ่งที่ตาเห็น** ไม่เปลี่ยนค่าจริงในเซลล์ ทำให้สามารถแสดง `5,000 บาท` หรือ `(2,500.00)` สีแดงได้โดยสูตร `SUM()` ยังทำงานถูกต้อง
- **โครงสร้าง Custom Number Format 4 ส่วน:**
  ```text
  Positive ; Negative ; Zero ; Text
  ตัวอย่าง: #,##0.00 ; [Red](#,##0.00) ; "-" ; @
  ```
- **Currency vs Accounting:** Currency วางสัญลักษณ์ชิดตัวเลข ส่วน Accounting จัดสัญลักษณ์ชิดซ้ายสุดและตัวเลขชิดขวาเป็นแนวตรง เหมาะกับงบการเงิน
- **Center Across Selection vs Merge & Center:** ควรเลี่ยง Merge & Center เสมอในตารางข้อมูลเพราะขัดขวาง Sort/Filter/Selection และใช้ `Center Across Selection` แทนสำหรับหัวรายงาน

## 4. Freeze Panes vs Split View
- **Freeze Panes:** ส่วนที่ล็อกจะค้างนิ่งไม่เลื่อนตาม Scroll (กฎ: เลือกเซลล์ **ใต้แถว** และ **ขวาคอลัมน์** ที่ต้องการล็อก)
- **Split View (`View > Split`):** แบ่งหน้าต่างออกเป็น 2 หรือ 4 Pane ที่เลื่อนอิสระจากกันได้ เหมาะกับการเทียบข้อมูลต้นตารางกับท้ายตาราง

## 5. Protect Sheet vs Protect Workbook
- **Protect Sheet (`Review > Protect Sheet`):** ป้องกันการแก้ไขข้อมูล/สูตรภายในชีตนั้นๆ (ต้องปลด `Locked` ใน `Format Cells > Protection` เฉพาะช่องกรอกก่อนเปิด)
- **Protect Workbook (`Review > Protect Workbook`):** ป้องกันโครงสร้าง Sheet Tabs (ห้ามเพิ่ม/ลบ/เปลี่ยนชื่อ/ซ่อนชีต)
