---
title: "Skill Authoring, Description Optimization & Evaluation"
topic: agent-skills
type: concept
status: published
updated: 2026-12-18
aliases:
  - Agent Skill Best Practices
  - Skill Evaluation
  - Optimizing Skill Descriptions
tags: [ai, agent-skills, best-practices, eval]
---

# การเขียน ปรับปรุง Description และวัดผล Agent Skill

เอกสารอ้างอิง: [Best Practices](https://agentskills.io/skill-creation/best-practices), [Optimizing Descriptions](https://agentskills.io/skill-creation/optimizing-descriptions), และ [Evaluating Skills](https://agentskills.io/skill-creation/evaluating-skills)

---

## 1. หลักการเขียน Skill ให้ใช้งานได้จริง

### เริ่มจากงานจริง ไม่ใช่ให้ AI เดาจากศูนย์
การสั่งให้ LLM สร้าง skill โดยไม่มีบริบทมักได้คำแนะนำกว้างๆ ที่ใช้จริงไม่ได้ ให้ใช้วิธี:
- ดึงจากงานที่ทำสำเร็จจริง: ลองทำ task นั้นกับ agent ก่อน แล้วเก็บขั้นตอนที่เวิร์ก, จุดที่เราคอยแก้ให้ agent (เช่น ต้องใช้ library X แทน Y), รูปแบบ input/output, และข้อจำกัดของโปรเจกต์
- สังเคราะห์จากเอกสารในทีม: ป้อน runbook, API spec, schema, style guide, คอมเมนต์ใน PR หรือเคสที่เคยพังจริง

### คุมขอบเขตและงบ Token
- ใส่เฉพาะสิ่งที่ agent ไม่รู้: ไม่ต้องอธิบายพื้นฐานที่โมเดลรู้อยู่แล้ว (เช่น PDF หรือ HTTP คืออะไร) ให้ถามตัวเองเสมอว่าถ้าลบประโยคนี้ไป agent จะทำผิดไหม ถ้าไม่ผิดให้ตัดออก
- หนึ่ง skill ต่อหนึ่งงานที่เชื่อมโยงกัน: ไม่แคบจนต้องโหลดหลาย skill มาตีกัน และไม่กว้างจนคลุมเครือ
- งบประมาณของ `SKILL.md`: เก็บให้ต่ำกว่า **500 บรรทัด** และ **5,000 tokens** เนื้อหาละเอียดหรือเงื่อนไขเฉพาะกรณีให้ย้ายไป `references/` หรือ `assets/`
- ระบุเงื่อนไขการโหลดไฟล์เสริมให้ชัด: เขียนว่า "อ่าน `references/api-errors.md` เมื่อ API คืนค่าที่ไม่ใช่ 200" แทนการเขียนลอยๆ ว่า "ดูรายละเอียดเพิ่มใน `references/`"

### ปรับความเข้มงวดตามความเปราะบางของงาน
- งานที่ต้องการความยืดหยุ่น (เช่น code review): บอกเป้าหมายและเหตุผล (why) เพื่อให้โมเดลตัดสินใจตามบริบท
- งานที่เปราะบาง (เช่น DB migration): ระบุคำสั่งและ flag ตายตัว พร้อมสั่งห้ามแก้ไขคำสั่ง
- เลือก Default ไว้ให้ชัด: ระบุเครื่องมือหลักเพียงตัวเดียวแล้วค่อยบอกทางเลือกสำรอง แทนการโยนรายการเครื่องมือ 4 ถึง 5 ตัวให้โมเดลเลือกเอง
- สอนเป็นขั้นตอนที่ใช้ซ้ำได้ (procedure) แทนการให้คำตอบตายตัวสำหรับเคสเดียว

### แพทเทิร์นที่คุ้มค่าที่สุด
- ส่วน Gotchas: ข้อเท็จจริงเฉพาะระบบที่ขัดกับสัญชาตญาณ (เช่น ต้องกรอง `WHERE deleted_at IS NULL` เสมอ) ควรวางไว้ใน `SKILL.md` ตรงๆ อย่าซ่อนใน `references/`
- Templates และ Checklists: แนบโครงสร้าง output ตัวอย่าง หรือ checklist `- [ ] Step N:` เพื่อกัน agent ข้ามขั้น
- Plan-validate-execute: สำหรับงาน batch หรือแก้ไขข้อมูลสำคัญ ให้สร้างแผนเป็น JSON ก่อน แล้วรัน script ตรวจกับ source of truth ก่อนลงมือแก้จริง
- แยก script ลง `scripts/`: หากเห็นใน trace ว่า agent เขียนโค้ด helper เดิมซ้ำๆ ทุกรอบ ให้เขียนทดสอบและเก็บไว้ใน `scripts/`

---

## 2. การปรับแต่ง `description` ให้ Trigger แม่น

ที่ตอนเริ่ม session ตัว agent เห็นแค่ `name` และ `description` ถ้า `description` แคบไปจะไม่ถูกเรียกใช้ (under-trigger) แต่ถ้ากว้างไปจะถูกเรียกผิดงาน (over-trigger)

### วิธีเขียน `description` ที่ดี
1. ใช้ประโยคคำสั่งหรือเงื่อนไขที่ชัดเจน: `Use this skill when...` แทนการเล่าลอยๆ ว่า `This skill does...`
2. โฟกัสที่เป้าหมายของผู้ใช้ (user intent) ไม่ใช่รายละเอียดโค้ดภายใน
3. ระบุบริบททางอ้อมด้วย: เช่น `even if they don't explicitly mention "CSV" or "analysis"`
4. กระชับและห้ามเกินขีดจำกัด **1,024 ตัวอักษร**

### วิธีทดสอบและจูนด้วย `eval_queries.json`
1. เตรียมชุดทดสอบประมาณ **20 queries**: แบ่งเป็นเคสที่ควรเรียก (`should_trigger: true`) 8 ถึง 10 ข้อ และเคสใกล้เคียงที่ไม่ควรเรียก (near-misses, `should_trigger: false`) 8 ถึง 10 ข้อ ใส่ path ไฟล์และภาษาธรรมชาติจริง (เช่น พิมพ์ย่อหรือพิมพ์ผิดบ้าง)
2. แบ่งข้อมูลเป็น **Train (~60%)** และ **Validation (~40%)** ห้ามนำผลของ Validation ไปแก้ prompt เด็ดขาด เพื่อกัน overfitting
3. รันแต่ละ query อย่างน้อย **3 รอบ** (เพื่อคุมความไม่แน่นอนของ LLM) แล้วคำนวณ `trigger_rate = triggers / runs`
   - เกณฑ์ผ่าน: `> 0.5` สำหรับ `should_trigger: true` และ `< 0.5` สำหรับ `should_trigger: false`
4. ปรับแก้จากความผิดพลาดใน Train set เท่านั้น (ปกติทำประมาณ 5 รอบ) หลีกเลี่ยงการยัด keyword เฉพาะคำจาก query ที่พัง แต่ให้ขยายความหมายระดับหมวดหมู่แทน แล้วเลือกเวอร์ชันที่ได้คะแนน Validation สูงสุด

---

## 3. การวัดผล Skill (Evaluating Skills)

### ออกแบบ Test Cases (`evals/evals.json`)
- เริ่มจาก **2 ถึง 3 test cases** ก่อน โดยมีทั้ง prompt แบบเป็นทางการ แบบสั้น และ edge case อย่างน้อย 1 ข้อ
- รันเปรียบเทียบแบบ isolated context (เริ่ม session ใหม่ทุกครั้ง) ระหว่าง `with_skill/` กับ `without_skill/` (หรือ `old_skill/` กรณีปรับปรุงของเดิม)

### โครงสร้างผลลัพธ์และตัวชี้วัด
```text
<skill>-workspace/iteration-N/
├── eval-<name>/
│   ├── with_skill/     (outputs/, timing.json, grading.json)
│   └── without_skill/  (outputs/, timing.json, grading.json)
└── benchmark.json
```
- `timing.json`: เก็บ `total_tokens` และ `duration_ms` ทันทีที่รันจบ
- `grading.json`: ตรวจตาม assertions ที่วัดผลได้จริง (เช่น เป็น valid JSON, มี label ครบ, มีคำแนะนำอย่างน้อย 3 ข้อ) พร้อมหลักฐานอ้างอิงจาก output จริง ใช้ script สำหรับเช็กเชิงกลไก และใช้ LLM judge หรือ blind comparison สำหรับคุณภาพโดยรวม
- `benchmark.json`: สรุป `mean`, `stddev` และ `delta` (`with_skill - without_skill`) ของ `pass_rate`, `time_seconds` และ `tokens`

### การวิเคราะห์ผลและวงจรปรับปรุง
- Assertion ที่ผ่านตลอดทั้งสองฝั่ง: ตัดทิ้งเพราะวัดความต่างไม่ได้
- ค่า `stddev` สูง: คำสั่งใน skill ยังกำกวม ให้เพิ่มตัวอย่างหรือระบุเงื่อนไขให้ชัดขึ้น
- ใช้เวลาหรือ token สูงผิดปกติ (เช่น ช้ากว่า 3 เท่า): เปิดอ่าน execution transcript เต็มๆ เพื่อหาคอขวด
- นำ 3 สัญญาณ (failed assertions, human `feedback.json`, execution transcripts) มาปรับ `SKILL.md` โดยอธิบาย "เหตุผลว่าทำไม" แทนการสั่งห้ามแข็งๆ (`ALWAYS/NEVER`) แล้วรันซ้ำใน `iteration-<N+1>/` จนกว่าผลจะนิ่ง

---

## ลึกกว่านี้
- [[Agent-Skills-Home|Agent Skills]]
- [[SKILL-Specification]]
- [[Skill-Create-and-Validate]]
