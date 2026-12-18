---
title: 02. Excel Formulas, Cell Referencing ($A$1) & Dynamic Arrays
topic: excel
type: concept
status: published
updated: 2026-12-18
aliases:
  - excel formula concept
  - pemdas excel
  - relative absolute reference
  - dynamic array spill
tags: [excel, concept, formulas, xlookup, dynamic-arrays]
---

# 02. Excel Formulas, Cell Referencing (`$A$1`) & Dynamic Arrays

> กลับหน้าหลัก → [[Excel-Home]] · วิธีเขียนเร็ว → [[Excel-Write-Lookup-and-Dynamic-Array-Formulas]] · ตารางสูตรครบชุด → [[Excel-Shortcuts-and-Formulas-Cheatsheet]]

## 1. ลำดับการคำนวณ (PEMDAS / Precedence)
ทุกสูตรเริ่มด้วย `=` และคำนวณตามลำดับจากสูงไปต่ำ (ระดับเดียวกันทำจากซ้ายไปขวา; ใช้วงเล็บ `()` บังคับก่อนเสมอ):
1. Reference (`:`, `,`) → 2. Negation (`-`) → 3. Percent (`%`) → 4. Exponent (`^`) → 5. Multiply/Divide (`*`, `/`) → 6. Add/Subtract (`+`, `-`) → 7. Text Concat (`&`) → 8. Comparison (`=`, `<>`, `>`, `<`, `>=`, `<=`)

## 2. ระบบอ้างอิงเซลล์ (`A1`, `$A$1`, `A$1`, `$A1`)
| รูปแบบ | ชื่อเรียก | พฤติกรรมเมื่อลากสูตร | ตัวอย่างการใช้งาน |
| :--- | :--- | :--- | :--- |
| `A1` | Relative | เปลี่ยนทั้งคอลัมน์และแถว | `=E2*F2` ในแต่ละแถว |
| `$A$1` | Absolute | ล็อกตายตัวไม่เปลี่ยน | อ้างอัตรา VAT 7% ที่ `$K$2` |
| `A$1` | Mixed (Row) | ล็อกแถว `1`, คอลัมน์เปลี่ยนได้ | อ้างหัวตารางแถวบนสุด |
| `$A1` | Mixed (Col) | ล็อกคอลัมน์ `A`, แถวเปลี่ยนได้ | สูตร Conditional Formatting `=$D2="Paid"` |

- สลับวนลูปได้ทันทีด้วย **`F4`** (Windows) หรือ **`Cmd + T`** (Mac)

## 3. ทำไม `*IFS` และ `XLOOKUP` จึงเป็นมาตรฐานยุค Microsoft 365
- **`SUMIFS` / `COUNTIFS` / `AVERAGEIFS`:** วางช่วงตัวเลข (`sum_range`) ไว้หน้าสุดเสมอ รองรับ 1–127 เงื่อนไข ใช้สม่ำเสมอกว่า `SUMIF` รุ่นเก่า
- **`XLOOKUP` vs `VLOOKUP`:** `XLOOKUP` เป็น Exact Match โดยค่าเริ่มต้น, ค้นหาฝั่งซ้ายได้, ไม่พังเมื่อแทรกคอลัมน์กลางตาราง, มี `[if_not_found]` ในตัว และค้นย้อนกลับจากล่างขึ้นบนได้ (`search_mode = -1`)
- **`INDEX` + `XMATCH`:** ยังสำคัญสำหรับการค้นหาแบบ 2 มิติ (ระบุทั้งแถวและคอลัมน์)

## 4. กลไก Dynamic Arrays & Spill Behavior (Microsoft 365)
สูตรอย่าง `FILTER`, `UNIQUE`, `SORT`, `TEXTSPLIT`, `VSTACK`, `TAKE` จะเทผลลัพธ์ (Spill) ลงเซลล์ข้างเคียงอัตโนมัติพร้อมกรอบสีน้ำเงิน:
- แก้ไขสูตรได้เฉพาะที่ **Root cell (มุมซ้ายบน)** เท่านั้น
- อ้างอิงทั้ง Spill Range ด้วยเครื่องหมาย `#` เช่น `=$J$2#`
- **ข้อจำกัดสำคัญ:** สูตร Dynamic Array ไม่สามารถวางไว้ *ภายใน* Excel Table (`Ctrl+T`) ได้ (จะขึ้น `#SPILL!`) แต่สามารถ *อ้างอิงเข้าหา* คอลัมน์ใน Excel Table ได้ปกติ

## 5. สูตรระดับทำงานจริงที่ช่วยลด Helper Column
- **`SUBTOTAL(109, range)` / `AGGREGATE(9, 7, range)`:** รวมค่าเฉพาะแถวที่มองเห็นหลัง Filter
- **`SUMPRODUCT(arr1, arr2)`:** คูณทีละคู่แล้วบวกรวมโดยไม่ต้องสร้างคอลัมน์ช่วย
- **`LET(name, calc, expr)`:** ตั้งตัวแปรในสูตรยาว ช่วยให้สูตรอ่านง่ายและคำนวณค่าเดิมเพียงครั้งเดียว
