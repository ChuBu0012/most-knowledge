---
title: How-To: สร้าง Excel Table, ไฮไลต์ทั้งแถว และ Dynamic Dropdown
topic: excel
type: how-to
status: published
updated: 2026-12-18
aliases:
  - excel table
  - ctrl+t
  - conditional formatting row
  - dynamic dropdown
  - data validation
  - ไฮไลต์ทั้งแถว excel
  - สร้าง dropdown excel
tags: [excel, how-to, table, conditional-formatting, data-validation]
---

# How-To: สร้าง Excel Table, ไฮไลต์ทั้งแถว และ Dynamic Dropdown

> กลับหน้าหลัก → [[Excel-Home]]

## ใช้เมื่อไร / คืออะไร
ใช้เมื่อต้องการเปลี่ยนช่วงข้อมูลดิบให้เป็น **Excel Table** ที่ขยายสูตร/กราฟ/Pivot อัตโนมัติ, ไฮไลต์สีทั้งแถวตามสถานะ (`Paid`/`Pending`), และสร้าง Dropdown List ที่เพิ่มตัวเลือกใหม่เองได้เมื่อข้อมูลอัปเดต

## วิธีใช้ & ตัวอย่างจริง

### 1. แปลงช่วงข้อมูลเป็น Excel Table (`Ctrl+T` / `Cmd+T`)
1. ตรวจว่าไม่มีแถวว่างคั่นกลางและไม่มี Merged Cells ในหัวตาราง
2. คลิกเซลล์ใดก็ได้ในตาราง → กด **`Ctrl + T`** (Win) หรือ **`Cmd + T`** (Mac) → ติ๊ก `My table has headers` → `OK`
3. ตั้งชื่อ Table (เช่น `tblOrders`) ที่แท็บ `Table Design` (Win) / `Table` (Mac)
4. เปิดแถวผลรวมท้ายตาราง: กด **`Ctrl + Shift + T`** (Win) / **`Control + Shift + T`** (Mac)

### 2. ไฮไลต์สีทั้งแถวเมื่อคอลัมน์ Status (`D`) เป็น `"Paid"`
1. คลุมข้อมูลทั้งหมดเริ่มจากแถวที่ 2 เช่น `A2:F50` (ไม่รวม Header)
2. ไปที่ `Home > Conditional Formatting > New Rule`
   - **Windows:** เลือก `Use a formula to determine which cells to format`
   - **Mac:** ช่อง `Style` เลือก **`Classic`** → เลือก `Use a formula to determine which cells to format`
3. ใส่สูตร (ล็อกคอลัมน์ `$D` เท่านั้น ปล่อยเลขแถว `2` ไหลตาม):
   ```excel
   =$D2="Paid"
   ```
4. เลือกสีพื้นหลังสีเขียวอ่อน → `OK`

### 3. สร้าง Dynamic Dropdown ด้วย `UNIQUE` + Spill Operator (`#`)
1. ที่เซลล์ว่างนอก Table (เช่น `J2`) พิมพ์สูตร:
   ```excel
   =SORT(UNIQUE(tblOrders[Category]))
   ```
2. คลุมคอลัมน์ `Category` ที่ต้องการใส่ Dropdown → ไปที่ `Data > Data Validation`
3. แท็บ `Settings` → `Allow: List` → ช่อง `Source:` พิมพ์ **`=$J$2#`** (เครื่องหมาย `#` คือ Spill Range) → `OK`

## ตรวจว่าสำเร็จ
- ลองพิมพ์ข้อมูลต่อท้ายแถวสุดท้ายของ `tblOrders`: เส้นสลับสี, สูตร, Conditional Formatting และ Dropdown ต้องขยายลงมาอัตโนมัติ
- ลองเปลี่ยนสถานะในคอลัมน์ `D` เป็น `Paid`: สีเขียวต้องไฮไลต์ครบทุกคอลัมน์ในแถวนั้น

## ข้อควรระวัง / ถ้าไม่ได้
- **สีไฮไลต์เยื้องแถวหรือติดแค่คอลัมน์เดียว:** ตรวจว่าคลุมเริ่มที่แถว `2` และสูตรใช้ `=$D2="Paid"` (ห้ามใส่ `=$D$2` เพราะทุกแถวจะเช็กแค่ช่อง `D2`)
- **พิมพ์ `=UNIQUE(...)` ลงช่อง `Source:` ของ Data Validation ตรงๆ:** จะขึ้น Error — ต้องวางสูตรลงเซลล์ในชีตก่อนแล้วอ้างด้วย `=$J$2#`
- **เปิด Total Row แล้วจะเพิ่มแถวใหม่:** คลิกเซลล์สุดท้ายของแถวข้อมูลก่อน Total Row แล้วกด `Tab` (อย่าพิมพ์ใต้ Total Row)

## ลึกกว่านี้
- [[03-Excel-Tables-Data-Cleaning-and-Validation]]
