---
title: How-To: เขียนสูตรทำงานจริง (XLOOKUP, SUMIFS, FILTER, SUBTOTAL, LET)
topic: excel
type: how-to
status: published
updated: 2026-12-18
aliases:
  - xlookup
  - sumifs
  - filter unique sort
  - sumproduct
  - subtotal
  - เขียนสูตร excel
  - #SPILL!
tags: [excel, how-to, formulas, xlookup, dynamic-arrays]
---

# How-To: เขียนสูตรทำงานจริง (XLOOKUP, SUMIFS, FILTER, SUBTOTAL, LET)

> กลับหน้าหลัก → [[Excel-Home]] · ตารางสูตรทั้งหมด → [[Excel-Shortcuts-and-Formulas-Cheatsheet]]

## ใช้เมื่อไร / คืออะไร
ใช้เมื่อต้องการดึงข้อมูลข้ามตาราง (`XLOOKUP`), สรุปยอดแบบหลายเงื่อนไข (`SUMIFS`), กรองรายงานอัตโนมัติ (`FILTER`/`UNIQUE`/`SORT`), หรือรวมยอดเฉพาะแถวที่มองเห็นหลัง Filter (`SUBTOTAL`)

## วิธีใช้ & ตัวอย่างจริง

### 1. ล็อกตำแหน่งเซลล์ `$A$1` เมื่อลากสูตร (เช่น คิด VAT 7% ที่ช่อง `K2`)
```excel
=G2*(1+$K$2)
```
- คลิกที่ `K2` ใน Formula Bar แล้วกด **`F4`** (Windows) หรือ **`Cmd + T`** (Mac) เพื่อล็อกเป็น `$K$2` ก่อนลากสูตรลง

### 2. ดึงข้อมูลข้ามตาราง (ได้ทั้งซ้ายและขวา) ด้วย `XLOOKUP`
```excel
=XLOOKUP(F2, $B$2:$B$100, $A$2:$A$100, "ไม่พบรหัส")
```
- `F2`: รหัสที่ค้นหา | `$B$2:$B$100`: คอลัมน์รหัส | `$A$2:$A$100`: คอลัมน์ผลลัพธ์ (อยู่ซ้ายก็ได้) | `"ไม่พบรหัส"`: ข้อความเมื่อไม่เจอ (แทน `IFERROR`)

### 3. สรุปยอดหลายเงื่อนไขด้วย `SUMIFS` (วางช่วงตัวเลขไว้หน้าสุดเสมอ)
```excel
=SUMIFS(C2:C100, A2:A100, "North", B2:B100, "Laptop*")
```
- ใช้ `*` แทนตัวอักษรต่อท้ายอะไรก็ได้ (Wildcard) และเชื่อมเงื่อนไขกับเซลล์ด้วย `&` เช่น `">=" & E1`

### 4. กรองและเรียงรายงานอัตโนมัติด้วย `SORT` + `FILTER` (Microsoft 365)
```excel
=SORT(FILTER(A2:C50, (B2:B50="North")*(C2:C50>20000), "No Match"), 3, -1)
```
- `*` แทนตรรกะ **AND** | `+` แทนตรรกะ **OR** | `3, -1` = เรียงตามคอลัมน์ที่ 3 จากมากไปน้อย

### 5. รวมยอดเฉพาะแถวที่ผ่าน Filter (`SUBTOTAL`) และคูณแล้วบวกรวม (`SUMPRODUCT`)
```excel
=SUBTOTAL(109, G2:G100)
=SUMPRODUCT(E2:E100, F2:F100)
```
- `109` ใน `SUBTOTAL` = `SUM` โดยข้ามทั้งแถวที่ถูก Filter และแถวที่ซ่อนด้วยมือ

### 6. จัดสูตรยาวให้อ่านง่ายด้วย `LET` (Microsoft 365)
```excel
=LET(net, B2*C2, IF(net>50000, net*0.95, net))
```

## ตรวจว่าสำเร็จ
- กด `Ctrl + ~` (Win) / `Control + \`` (Mac) เพื่อดูสูตรทั้งหมดในชีต ตรวจว่าไม่มีการคีย์ตัวเลขทับสูตร
- เมื่อแก้ค่าในตารางต้นทาง ผลลัพธ์ของ `XLOOKUP`, `SUMIFS` และ `FILTER` ต้องอัปเดตทันที

## ข้อควรระวัง / ถ้าไม่ได้
- **ขึ้น `#SPILL!`:** มีข้อความ/ช่องว่างขวางทางผลลัพธ์ด้านล่าง หรือวางสูตร `FILTER`/`UNIQUE` ไว้ **ข้างใน Excel Table** (ต้องวางสูตร Dynamic Array นอก Table เท่านั้น)
- **ขึ้น `#N/A` ทั้งที่ตาเห็นว่าตรงกัน:** เช็กชนิดข้อมูล (Text vs Number) หรือมีเว้นวรรคซ่อนอยู่ ให้ล้างด้วย `TRIM()`
- **ช่วงใน `SUMIFS` ขนาดไม่เท่ากัน:** จะขึ้น `#VALUE!` ทันที ทุก `criteria_range` ต้องมีจำนวนแถวเท่า `sum_range` เป๊ะ

## ลึกกว่านี้
- [[02-Excel-Formulas-Referencing-and-Errors]]
