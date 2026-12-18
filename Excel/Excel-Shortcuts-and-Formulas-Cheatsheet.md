---
title: Excel 365 Shortcuts, Formulas & Formatting Cheatsheet
topic: excel
type: reference
status: published
updated: 2026-12-18
aliases:
  - excel cheatsheet
  - excel shortcuts
  - excel formulas
  - คีย์ลัด excel
  - รวมสูตร excel
  - รวมสูตรและคีย์ลัด excel
  - excel formulas and shortcuts
  - custom number format
tags: [excel, cheatsheet, shortcuts, formulas, formatting, reference]
---

# Excel 365 Cheatsheet: Shortcuts (Win & Mac), Formulas & Custom Formats

> กลับหน้าหลักหัวข้อ → [[Excel-Home]] · ข้ามไปส่วน: [[#1. Essential Keyboard Shortcuts (Windows & Mac)|Shortcuts]] · [[#2. Master Workplace Formulas Reference|Formulas]] · [[#3. Custom Number Format Codes (`Ctrl+1` / `Cmd+1` > Custom)|Custom Formats]] · [[#4. Common Formula Errors|Errors]]

---

## 1. Essential Keyboard Shortcuts (Windows & Mac)

> [!note] ข้อควรรู้สำหรับผู้ใช้ Mac
> บน macOS ปุ่ม `Cmd (⌘)` ใช้กับงานไฟล์/Copy/Paste ส่วน `Control (⌃)` ใช้กับ Fill (`Control+D`), Select Column (`Control+Space`) และ Static Date (`Control+;`) และปุ่ม `F1–F12` อาจต้องกดร่วมกับ `Fn`

### Navigation & Selection
| การทำงาน | Windows | Mac | Tip |
| :--- | :--- | :--- | :--- |
| กระโดดไปขอบกลุ่มข้อมูล | `Ctrl + Arrow` | `Cmd + Arrow` | ข้ามตารางหมื่นแถวใน 1 กด |
| คลุมถึงขอบกลุ่มข้อมูล | `Ctrl + Shift + Arrow` | `Cmd + Shift + Arrow` | คลุมทั้งคอลัมน์ที่มีข้อมูลต่อเนื่อง |
| เลือกทั้งตาราง / ทั้งชีต | `Ctrl + A` | `Cmd + A` | กดครั้งที่ 1 = ตาราง, ครั้งที่ 2 = ทั้งชีต |
| เลือกทั้งแถว / ทั้งคอลัมน์ | `Shift + Space` / `Ctrl + Space` | `Shift + Space` / `Control + Space` | ใช้ก่อนแทรก/ลบแถวหรือคอลัมน์ |
| เปิดหน้าต่าง Go To / Special | `Ctrl + G` หรือ `F5` | `Control + G` หรือ `F5` | กด `Special...` เพื่อเลือกเฉพาะ Blanks/Formulas |
| เลือกเฉพาะเซลล์ที่มองเห็น (Visible) | `Alt + ;` | `Cmd + Shift + Z` | ใช้ก่อน Copy ตารางที่ Filter อยู่ไม่ให้แถวซ่อนติดไป |
| สลับชีตถัดไป / ก่อนหน้า | `Ctrl + PgDn` / `PgUp` | `Option + Right` / `Left Arrow` | เร็วกว่าคลิกแท็บด้านล่าง |

### Editing, Formatting & Formulas
| การทำงาน | Windows | Mac | Tip |
| :--- | :--- | :--- | :--- |
| Paste Special (วางเฉพาะค่า) | `Ctrl + Alt + V` | `Control + Cmd + V` | เลือก Values เพื่อไม่ให้ติดสูตรหรือสีเดิม |
| Fill Down / Fill Right | `Ctrl + D` / `Ctrl + R` | `Control + D` / `Control + R` | คัดลอกค่าและสูตรลงล่าง/ไปขวา |
| Flash Fill (เติมตามรูปแบบ) | `Ctrl + E` | `Ctrl + E` | พิมพ์ตัวอย่าง 1–2 แถวแล้วกดแยก/รวมข้อความ |
| แก้ไขในเซลล์ (Edit Mode) | `F2` | `Control + U` (หรือ `Fn + F2`) | เข้าท้ายข้อความในเซลล์ทันที |
| แทรก / ลบ แถวหรือคอลัมน์ | `Ctrl + Shift + +` / `Ctrl + -` | `Control + Shift + =` / `Control + -` | คลุมทั้งแถว/คอลัมน์ก่อนจะไม่ถาม Dialog |
| ขึ้นบรรทัดใหม่ในเซลล์ | `Alt + Enter` | `Control + Option + Return` | แบ่งบรรทัดโดยไม่หลุดจากเซลล์ |
| ใส่วันที่ / เวลาแบบคงที่ | `Ctrl + ;` / `Ctrl + Shift + ;` | `Control + ;` / `Control + Shift + ;` | ค่าคงที่ไม่เปลี่ยนตามวันเหมือน `TODAY()` |
| เปิดหน้าต่าง Format Cells | `Ctrl + 1` | `Cmd + 1` | คุม Number, Alignment, Border, Fill, Protection |
| รูปแบบ สกุลเงิน / % / คั่นหลักพัน | `Ctrl + Shift + $` / `%` / `!` | `Control + Shift + $` / `%` / `!` | `!` = คั่นหลักพันพร้อมทศนิยม 2 ตำแหน่ง |
| AutoSum (`=SUM(...)`) | `Alt + =` | `Cmd + Shift + T` | วางเคอร์เซอร์ใต้คอลัมน์ตัวเลขแล้วกด |
| สลับล็อก `$A$1` | `F4` | `Cmd + T` (หรือ `Fn + F4`) | วน `A1` → `$A$1` → `A$1` → `$A1` |
| แสดงสูตรทั้งหมดในชีต | `Ctrl + ~` | `Control + `` | ตรวจเช็กเซลล์ที่ถูกคีย์ทับสูตร |
| สร้าง Excel Table | `Ctrl + T` | `Cmd + T` | แปลงช่วงข้อมูลเป็น Table อัจฉริยะ |
| เปิด/ปิด Filter | `Ctrl + Shift + L` | `Cmd + Shift + F` | กดปิดแล้วเปิดใหม่เพื่อล้าง Filter ทั้งหมด |
| Total Row ใน Table | `Ctrl + Shift + T` | `Control + Shift + T` | เพิ่มแถวสรุปท้ายตารางด้วย `SUBTOTAL` |
| เปิด Name Manager / Quick Chart | `Ctrl + F3` / `Alt + F1` | `Cmd + F3` / `Fn + Option + F1` | จัดการ Named Ranges หรือเสกกราฟทันที |
| Evaluate ส่วนของสูตร | `F9` | `Fn + F9` | ลากคลุมส่วนใน Formula Bar แล้วกดดูค่า (กด `Esc` ออก) |

---

## 2. Master Workplace Formulas Reference

### Math & Aggregation
| ฟังก์ชัน | Syntax | การใช้งานจริง |
| :--- | :--- | :--- |
| `SUM` / `AVERAGE` | `=SUM(B2:B100)` / `=AVERAGE(B2:B100)` | ผลรวมและค่าเฉลี่ย (ข้ามข้อความและช่องว่าง แต่ `AVERAGE` นับเลข `0`) |
| `COUNT` / `COUNTA` / `COUNTBLANK` | `=COUNTA(A2:A100)` | `COUNT` นับเฉพาะตัวเลข/วันที่, `COUNTA` นับทุกช่องไม่ว่าง, `COUNTBLANK` นับช่องว่าง |
| `MIN` / `MAX` | `=MAX(B2:B100)` | หาค่าต่ำสุดและสูงสุด |
| `ROUND` / `ROUNDUP` / `ROUNDDOWN` | `=ROUND(B2, 2)` / `=ROUNDUP(4.1, 0)` | ปัดเศษจริง (ใส่ `-2` เพื่อปัดหลักร้อย) |
| `SUBTOTAL` | `=SUBTOTAL(109, G2:G100)` | รวมผลเฉพาะแถวที่มองเห็นหลัง Filter (`109` = SUM, `101` = AVERAGE, `103` = COUNTA) |
| `AGGREGATE` | `=AGGREGATE(9, 7, G2:G100)` | เหมือน `SUBTOTAL` แต่ข้ามเซลล์ที่ติด Error (`7` = ข้ามแถวซ่อนและ Error) |
| `SUMPRODUCT` | `=SUMPRODUCT(E2:E10, F2:F10)` | คูณทีละคู่แล้วบวกรวมในสูตรเดียว (เช่น ยอดขายรวม, ค่าเฉลี่ยถ่วงน้ำหนัก) |

### Logical & Error Handling
| ฟังก์ชัน | Syntax | การใช้งานจริง |
| :--- | :--- | :--- |
| `IF` | `=IF(B2>=50000, "Pass", "Fail")` | ตรวจ 1 เงื่อนไข |
| `IFS` | `=IFS(B2>=100000,"Gold", B2>=50000,"Silver", TRUE,"Bronze")` | ตรวจหลายเงื่อนไข (ปิดท้ายด้วย `TRUE` เสมอเพื่อกัน `#N/A`) |
| `SWITCH` | `=SWITCH(A2, "N","North", "S","South", "Other")` | จับคู่ค่าตรงตัวแบบสั้นกว่า `IFS` |
| `AND` / `OR` / `NOT` | `=IF(AND(B2>=100000, C2>=4), "Bonus", "No")` | รวมหลายเงื่อนไข (`AND` = จริงทั้งหมด, `OR` = จริงอย่างน้อย 1) |
| `IFERROR` / `IFNA` | `=IFERROR(A2/B2, 0)` | ดัก Error ทุกชนิด (`IFERROR`) หรือเฉพาะ `#N/A` (`IFNA`) |

### Conditional Aggregation (`*IFS`)
| ฟังก์ชัน | Syntax | การใช้งานจริง |
| :--- | :--- | :--- |
| `SUMIFS` | `=SUMIFS(sum_range, crit_range1, crit1, ...)` | บวกแบบมี 1–127 เงื่อนไข (ช่วงตัวเลขอยู่หน้าสุดเสมอ รองรับ Wildcard `*`, `?`) |
| `COUNTIFS` | `=COUNTIFS(crit_range1, crit1, ...)` | นับจำนวนรายการตามหลายเงื่อนไข เช่น `">10000"`, `">="&E1` |
| `AVERAGEIFS` | `=AVERAGEIFS(avg_range, crit_range1, crit1, ...)` | เฉลี่ยตามหลายเงื่อนไข |
| `MAXIFS` / `MINIFS` | `=MAXIFS(max_range, crit_range1, crit1)` | หาค่าสูงสุด/ต่ำสุดตามเงื่อนไข |

### Lookup & Reference
| ฟังก์ชัน | Syntax | การใช้งานจริง |
| :--- | :--- | :--- |
| `XLOOKUP` | `=XLOOKUP(val, lookup_arr, return_arr, [if_not_found], [match_mode], [search_mode])` | มาตรฐาน 365: ค้นซ้าย-ขวาได้, Exact Match อัตโนมัติ, `search_mode=-1` ค้นจากล่างขึ้นบน |
| `VLOOKUP` | `=VLOOKUP(val, table, col_idx, FALSE)` | สำหรับอ่านไฟล์เก่า (ต้องใส่ `FALSE`/`0` เสมอ ค้นได้เฉพาะขวา) |
| `INDEX` + `XMATCH` | `=INDEX(A2:D10, XMATCH(id, A2:A10), XMATCH(col, A1:D1))` | ค้นหา 2 มิติ (แถว + คอลัมน์) |
| `CHOOSECOLS` | `=CHOOSECOLS(A2:F20, 1, 3, 6)` | เลือกดึงเฉพาะคอลัมน์ที่ต้องการจากตาราง |

### Text Functions
| ฟังก์ชัน | Syntax | การใช้งานจริง |
| :--- | :--- | :--- |
| `TRIM` / `CLEAN` | `=TRIM(CLEAN(A2))` | ล้างเว้นวรรคเกิน (`TRIM`) และอักขระซ่อนที่ไม่พิมพ์ (`CLEAN`) |
| `UPPER` / `LOWER` / `PROPER` | `=PROPER(TRIM(A2))` | แปลงตัวพิมพ์ใหญ่-เล็กให้มาตรฐาน |
| `TEXTJOIN` / `CONCAT` | `=TEXTJOIN(", ", TRUE, A2:C2)` | เชื่อมข้อความพร้อมตัวคั่นและข้ามช่องว่าง |
| `TEXT` | `="ยอดขาย: " & TEXT(B2, "#,##0.00")` | จัดรูปแบบตัวเลข/วันที่ก่อนนำไปเชื่อมกับข้อความ |
| `LEFT` / `RIGHT` / `MID` / `LEN` | `=MID("TH-2026-045", 4, 4)` | ตัดข้อความตามตำแหน่งและนับความยาว |
| `FIND` / `SEARCH` / `SUBSTITUTE` | `=SUBSTITUTE(A2, "-", "")` | ค้นหาตำแหน่งคำ (`SEARCH` ไม่สนพิมพ์ใหญ่-เล็ก) และแทนที่ข้อความ |
| `TEXTSPLIT` / `TEXTBEFORE` / `TEXTAFTER` | `=TEXTBEFORE(A2, "-")` / `=TEXTSPLIT(A2, ",")` | แยกข้อความแบบ Dynamic ใน Excel 365 |

### Date & Time Functions
| ฟังก์ชัน | Syntax | การใช้งานจริง |
| :--- | :--- | :--- |
| `TODAY()` / `NOW()` | `=TODAY()` | วันที่ปัจจุบัน / วันที่+เวลาปัจจุบัน (อัปเดตอัตโนมัติ) |
| `DATE` / `YEAR` / `MONTH` / `DAY` | `=DATE(2026, 12, 31)` / `=YEAR(A2)` | สร้างวันที่แท้และแยกส่วนปี/เดือน/วัน |
| `EOMONTH` / `EDATE` | `=EOMONTH(A2, 0)` / `=EDATE(A2, 3)` | หาวันสิ้นเดือน (`0` = เดือนนี้, `-1` = เดือนก่อน) / เลื่อนเดือน |
| `NETWORKDAYS` / `WORKDAY` | `=NETWORKDAYS(start, end, [holidays])` | นับจำนวนวันทำงานจริงตัดเสาร์-อาทิตย์ (ใช้ `.INTL` หากวันหยุดไม่ใช่ ส.-อา.) |
| `DATEDIF` | `=DATEDIF(start, TODAY(), "Y")` | หาจำนวนปีเต็ม (`"Y"`), เดือนเต็ม (`"M"`) — เลี่ยง `"MD"` ตามคำแนะนำ Microsoft |

### Dynamic Arrays & Modern 365
| ฟังก์ชัน | Syntax | การใช้งานจริง |
| :--- | :--- | :--- |
| `FILTER` | `=FILTER(A2:C50, (B2:B50="North")*(C2:C50>20000), "None")` | กรองตารางแบบ Spill (`*` = AND, `+` = OR) |
| `UNIQUE` | `=SORT(UNIQUE(tblOrders[Category]))` | ดึงรายชื่อไม่ซ้ำ (ใช้ทำ Dynamic Dropdown `=$J$2#`) |
| `SORT` / `SORTBY` | `=SORT(A2:C50, 3, -1)` | เรียงตารางแบบ Dynamic (`1` น้อย→มาก, `-1` มาก→น้อย) |
| `VSTACK` / `HSTACK` | `=VSTACK(Jan!A2:D10, Feb!A2:D10)` | ต่อหลายตารางเข้าด้วยกันแนวตั้ง/แนวนอน |
| `TAKE` / `DROP` | `=TAKE(SORT(A2:C50, 3, -1), 5)` | ตัดเอาเฉพาะ Top 5 แถวแรก หรือตัดแถวส่วนเกินออก |
| `LET` | `=LET(net, B2*C2, IF(net>50000, net*0.95, net))` | ตั้งชื่อตัวแปรภายในสูตรให้อ่านง่ายและลดการคำนวณซ้ำ |
| `GROUPBY` / `PIVOTBY` | `=GROUPBY(A1:A50, C1:C50, SUM, 3)` | สรุปตารางแบบ PivotTable ด้วยสูตรเดียว (อัปเดตสด) |
| `LAMBDA` / `SCAN` | `=SCAN(0, B2:B10, LAMBDA(acc, x, acc+x))` | สร้างฟังก์ชันใช้เอง หรือคำนวณ Running Total แบบ Spill |

### Financial & Statistical Functions
| ฟังก์ชัน | Syntax | การใช้งานจริง |
| :--- | :--- | :--- |
| `PMT` | `=PMT(6%/12, 36, -500000)` | คำนวณค่างวดผ่อนชำระรายเดือน |
| `XNPV` / `XIRR` | `=XIRR(values, dates)` | ประเมินผลตอบแทนโครงการจากกระแสเงินสดตามวันที่จริง |
| `RANK.EQ` / `STDEV.S` | `=RANK.EQ(B2, $B$2:$B$20, 0)` | จัดอันดับ (`0` = มากไปน้อย) และวัดส่วนเบี่ยงเบนมาตรฐาน |

---

## 3. Custom Number Format Codes (`Ctrl+1` / `Cmd+1` > Custom)

โครงสร้าง 4 ส่วนคั่นด้วย `;`: `Positive ; Negative ; Zero ; Text`

| Format Code | ค่าจริง | แสดงผล | ใช้เมื่อ |
| :--- | :--- | :--- | :--- |
| `#,##0` | `15000` | `15,000` | คั่นหลักพัน ไม่มีทศนิยม |
| `#,##0.00;[Red](#,##0.00);"-"` | `-2500` | `(2,500.00)` สีแดง | รายงานการเงิน (0 แสดงเป็น `-`) |
| `#,##0 "บาท"` | `5000` | `5,000 บาท` | ใส่หน่วยโดยยัง `SUM()` ได้ปกติ |
| `#,##0,,"M"` | `2500000` | `3M` | ย่อหลักล้านบน Dashboard/Chart |
| `00000` | `45` | `00045` | คงเลข 0 นำหน้ารหัสสินค้า/ไปรษณีย์ |
| `dd-mmm-yyyy` | `2026-01-05` | `05-Jan-2026` | วันที่แบบสากลไม่สับสนวัน/เดือน |

---

## 4. Common Formula Errors

| Error | สาเหตุหลัก | วิธีแก้เร็ว |
| :--- | :--- | :--- |
| `#DIV/0!` | หารด้วย 0 หรือช่องว่าง | ครอบด้วย `=IFERROR(A2/B2, 0)` |
| `#VALUE!` | นำข้อความมา `+` / `-` ตรงๆ | ใช้ `SUM()` แทน `+` หรือใช้ `TRIM()` |
| `#NAME?` | พิมพ์ชื่อสูตรผิด หรือลืม `"..."` | เช็กตัวสะกดและใส่ฟันหนูครอบข้อความ |
| `#REF!` | ลบแถว/คอลัมน์ที่สูตรอ้างถึง | กด `Ctrl+Z` / `Cmd+Z` หรือแก้ช่วงอ้างอิง |
| `#N/A` | Lookup ไม่พบค่า | เช็ก Text vs Number, `TRIM()`, หรือใส่ `if_not_found` ใน `XLOOKUP` |
| `#SPILL!` | มีค่าขวาง Dynamic Array หรือสูตรอยู่ใน Table | ลบเซลล์ที่ขวาง หรือย้ายสูตรออกนอก Excel Table |
| `#CALC!` | Dynamic Array คืนค่าว่าง (`FILTER` ไม่เจอ) หรือ `LAMBDA` ผิดรูป | ใส่ค่าสำรองใน argument สุดท้ายของ `FILTER` |
| `#NUM!` | ค่าตัวเลขผิดหลักคณิตศาสตร์ (เช่น `SQRT(-1)`) | ตรวจค่าติดลบหรือช่วงตัวเลขต้นทาง |
