---
title: How-To: แต่งเซลล์ (Cell Styling) และ Custom Number Format
topic: excel
type: how-to
status: published
updated: 2026-12-18
aliases:
  - excel cell styling
  - custom number format
  - center across selection
  - format painter
  - แต่งตาราง excel
  - ใส่หน่วยแล้วบวกไม่ได้
tags: [excel, how-to, formatting, styling, number-format]
---

# How-To: แต่งเซลล์ (Cell Styling) และ Custom Number Format

> กลับหน้าหลัก → [[Excel-Home]] · ดูโค้ด Format ทั้งหมด → [[Excel-Shortcuts-and-Formulas-Cheatsheet]]

## ใช้เมื่อไร / คืออะไร
ใช้เมื่อต้องการจัดหน้าตารายงานให้ดูสะอาดระดับมืออาชีพ โดย **ไม่ทำลายโครงสร้างตาราง** (เช่น ไม่ใช้ Merge Cells และไม่พิมพ์หน่วยข้อความปนกับตัวเลขจนคำนวณไม่ได้)

## วิธีใช้ & ตัวอย่างจริง

### 1. จัดหัวตารางกึ่งกลางโดยไม่ใช้ Merge & Center (`Center Across Selection`)
1. พิมพ์ชื่อรายงานที่ `A1` (เช่น `รายงานยอดขาย Q1 2026`) แล้วคลุมช่วงหัวตาราง `A1:F1`
2. เปิด **Format Cells**: Windows กด `Ctrl + 1` | Mac กด `Cmd + 1`
3. ไปที่แท็บ `Alignment` → ช่อง `Horizontal` เลือก **`Center Across Selection`** → กด `OK`

### 2. ใส่หน่วย "บาท" / แสดงเลขติดลบสีแดงด้วย Custom Number Format
1. คลุมคอลัมน์ตัวเลข (เช่น `G2:G50`) แล้วกด `Ctrl + 1` (Win) / `Cmd + 1` (Mac)
2. ไปที่แท็บ `Number` → เลือก **`Custom`**
3. พิมพ์โค้ดในช่อง `Type:`:
   - รายงานการเงิน: `#,##0.00;[Red](#,##0.00);"-"`
   - ใส่หน่วยแต่ยังบวกได้: `#,##0 "บาท"`
   - คงเลขศูนย์นำหน้ารหัส: `00000`

### 3. คัดลอกสไตล์หลายจุดต่อเนื่องด้วย Format Painter
1. คลิกเซลล์ต้นแบบที่จัดฟอนต์/สี/เส้นขอบเสร็จแล้ว
2. **ดับเบิลคลิก** ปุ่ม `Format Painter` (รูปแปรงทาสีบนแท็บ `Home`)
3. คลิกทาสไตล์ลงเซลล์ปลายทางได้หลายจุดต่อเนื่อง → เสร็จแล้วกด `Esc` เพื่อปิดแปรง

### 4. แต่งตารางให้ดูสะอาดตา (Executive Styling)
- **Header:** พื้นหลังสีเข้ม (เช่น เขียวเข้ม `#065F46` หรือกรมท่า) + ตัวอักษรขาวตัวหนา + จัดความสูงแถวเพิ่มเล็กน้อย (Vertical Align = Middle)
- **Borders:** ใช้เส้นขอบบางสีเทาอ่อน (`#CBD5E1`) แทนเส้นดำหนาทุกช่อง และใช้เส้นขอบล่างคู่ (Double Bottom Border) เฉพาะแถว Grand Total
- **Gridlines:** ปิดเส้นตารางพื้นหลังตอนส่งรายงานที่ `View > Gridlines` (เอาติ๊กออก)

## ตรวจว่าสำเร็จ
- คลิกที่ `B1`–`F1` ในหัวตาราง ต้องยังเลือกแยกทีละเซลล์ได้ปกติ (ไม่ถูกรวมเป็นช่องเดียว)
- ลองพิมพ์ `=SUM(G2:G50)` กับคอลัมน์ที่ใส่ Custom Format `#,##0 "บาท"` ต้องคำนวณผลรวมได้ปกติไม่ขึ้น `0` หรือ `#VALUE!`

## ข้อควรระวัง / ถ้าไม่ได้
- **พิมพ์ "5000 บาท" ลงในเซลล์ตรงๆ:** Excel จะมองเป็น Text (ชิดซ้าย) และ `SUM()` จะข้ามเซลล์นั้นทันที — ให้คีย์เฉพาะ `5000` แล้วแต่งด้วย Custom Number Format แทน
- **ใช้ Merge & Center ในตารางข้อมูล:** จะทำให้ Sort, Filter, AutoFit Row Height และ PivotTable พัง

## ลึกกว่านี้
- [[01-Excel-Grid-Data-Types-and-Cell-Styling]]
