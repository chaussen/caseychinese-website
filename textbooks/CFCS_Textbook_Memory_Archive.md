# CFCS Textbook Redesign — Memory Archive

*Archived from Claude memory. These entries are no longer needed in active memory as Stage 1 is complete and task reminders are in the school calendar.*

---

## Redesign Status (Stage 1 Complete)

System-first approach: build shared assets once → pilot Band 3 Unit 1 → mass-produce in locked order B3→B1→B2→B4 → cross-band QA.

**Stage 1 — All 7 system assets built:**
- 1.1 CMR (Character Master Register) — no stroke columns; needs stroke_count + stroke_seq added; rebuild as .md or JSON (not xlsx)
- 1.2 CharacterBox_Template.md — needs 例句 field added
- 1.3 Scaffolding_StyleSheet.md (+ phrase bank)
- 1.4 ExerciseTypeBank.md
- 1.5 UnitTemplate.md — accreditation planner only; do NOT touch until John says so
- 1.6 TeacherGuide_Template.md — teacher-only; do NOT touch until John says so
- 1.7 Policies.md

Each asset ends with sign-off judgment calls + mechanical validation checks.

**Stage 2 next (Gate 1):** Build full Band 3 Unit 1 《我的社区》 student unit + teacher-guide unit via the 7 assets, then run 14-point Per-Unit Acceptance Checklist before any other unit.

---

## Key Defects Identified (Historical Diagnosis)

1. Characters listed but NOT taught (no stroke order/components; only unit anchor gets an intro)
2. Analysed anchor often isn't in the handwriting set
3. Chinese-only home-practice instructions unreadable by solo non-heritage kids
4. Recite poems lack pinyin at lower bands
5. Streams differ only in volume not method
6. Exercises single-touch
7. Opening-circle only in Band 1 Unit 1
8. Band 3 oral register under-pitched

---

## Stage 0 Decisions (Defaults)

- Stream S handwrites the full small Core set (no third sub-track)
- Remove opening-circle section from student book
- Keep English vocab gloss at Band 4
- Audio in scope (teacher-recorded first)
- Strict closed-vocabulary in texts
- Teacher-guide companion built in lockstep with each student unit

---

## Re-Foundation (Root Defect Fix)

Root defect = authorship stance (drafts written from planner's seat, 四不像 — chimera of student book + teacher guide + lesson plan + assessment).

New governing artifact: **"Student-Facing Textbook Standard"** — every page written TO the student, readable alone. 8-element character page including 例句. Apparatus: 我会 / 单元小测 / 我可以.

Plan demoted to issue register; 5 assets kept, subordinate.

Built: Standard + B3U1 student pilot exemplar + CMR v1.1.

Pending CMR fixes: 区·近 → Core-W; B3U2 anchor = 水; B4U1 anchor = 想.

See: Rebuild_ReFoundation_Change_Record.md

---

## Pilot Anchor Details (Band 3 Unit 1)

- Anchor re-set to 区 (old anchor 人 broke the anchor∈写一写 rule)
- Write-set: 店·区·近·边; recycle 口
- Other CMR anchor fixes pending: B3U2 (水), B4U1 (想)

---

## Pending John Actions (Before Layout)

1. Sign off / edit the 7 诵读 English glosses in Policies.md §4:
   咏鹅·山村咏怀·春晓·静夜思·悯农其一/其二·登鹳雀楼
2. Confirm judgment-call decisions at end of assets 1.2–1.7:
   - B3 instruction-fade
   - ≥2 touches minimum per character
   - Adding CMR stroke columns
   - 田字格 as the grid
3. CMR Core/L fix: 区·近 → Core-W
4. CharacterBox: add 例句 field

---

## File Format Constraint (Durable)

Produce NO xlsx/docx/pdf for textbook artifacts. All deliverables in plain text — markdown (.md) or JSON only. CMR to be rebuilt as .md or JSON, not xlsx.

*(Does not apply to non-textbook products like VCE exam docx skill.)*
