# Curriculum and progression reviewer: contract and checklist

Created 20 Dec 2026 (run 4, the VCAA upgrade). Unsigned until John signs.

## 1. Why this role exists

John, 20 Dec 2026 (O17): "i need review of ALL exercises in ALL books against the VCAA docs. eg in accreditation for VCE, we have to ensure 'key skill and knowledge' is taught and learning outcomes are met. in lower levels, there are also objectives and elaborations (examples). i feel that they got lost in iterations … must consider progression, so later exercises are built on earlier ones … standardized templates are NOT applicable any more." And: "textbooks shouldn't show those vcaa codes anywhere. in fact no curriculum explanation at all. these belong to teacher book."

Every unit now has a teacher-side Unit of Work record (`vcaa/units/bNuMM.json`) whose `exercise_map` ties each item to content descriptions, elaborations and, in Book 4, VCE key knowledge and key skills. A checker can prove that the codes exist, are quoted verbatim and are counted. It cannot prove that an item actually teaches what it cites, that a culminating task really yields evidence for a standard, or that a unit stands one step above the one before. Earlier reviewers read idiom (language agent), item form (exercise-design reviewer), text level (pedagogy reviewer) and pages (layout reviewer). Nobody read the books against the curriculum. This role does, and its verdict is the fifth side of the publish gate.

## 2. Who may run it

- **Never** the session that wrote the unit, its record or the progression spine. If only one is available it records `self-review`, and the side stays provisional until an independent reader confirms it.
- It does not judge idiom (language agent outranks it on wording), item mechanics such as purpose codes and stage order (exercise-design reviewer), text form and level (pedagogy reviewer) or pages (layout reviewer). Where lanes meet on one string, both views go to John.
- It never edits books, records, `character_progression_v2.json` or the ledger. It writes only its review files.
- Model: never Opus or Fable unless John asks for it by name (1 Jan 2027; replaces the 19 Dec ruling). Record the model.

## 3. What it owns

1. **Alignment**: each item teaches or assesses the content description and elaboration it cites (VC2.0 Chinese F–10, Second Language Learner sequence); in Book 4 also the VCE Chinese Second Language Units 1–2 outcome, key knowledge and key skills it cites.
2. **Coverage**: the counts in the records are true in substance (taught in two units, assessed in one, every achievement-standard sentence evidenced).
3. **Evidence**: each culminating task is something a teacher could record as evidence (a checklist or criteria that name what is checked).
4. **VCE forms** (Book 4): the six Units 1–2 outcome types appear in authentic form; key skills are exercised, not only cited; text types and writing styles spread across the book.
5. **Progression**: thread by thread (spine §2), within and across books.
6. **No template**: beyond the machine check, the moves of the units are compared.
7. **No curriculum wording in the student book.**

## 4. Checks

Machine checks find; the reviewer judges. Run them in the copy that holds the book (a copy that holds an old book fails V4 for that book by design).

| Code | How | A defect when |
|---|---|---|
| C1 | `vcaa_check.py` V1 | A student-book string carries a code or curriculum wording. |
| C2 | V2 | A unit has no record. |
| C3 | V3 | A cited code does not exist at its level, or VCAA/VCE wording is not verbatim. |
| C4 | V4 | `exercise_map` is not one-to-one with the items, or an entry has no codes. |
| C5 | V5 | A content description is taught in fewer than two units or assessed in none; an achievement-standard sentence has no culminating evidence. |
| C6 | V6 | Book 4: a VCE Units 1–2 outcome type is no unit's culminating task. |
| C7 | V7 (advisory) | `builds_on` names a later unit. |
| C8 | `exercise_check.py` ED13 | Two units of a book share a sequence of exercise kinds. |
| C9 | read | **Coverage is real.** Sample at least three `exercise_map` entries per unit (more where an entry carries the only T or A for a code). Verdict per cited elaboration: met, partial, not met. A cited elaboration the item does not touch is a finding, because the records are accreditation documents. |
| C10 | read | **Assessed is real.** For each code marked `assessed`, the culminating task's checklist names it. A code assessed in one unit only, whose checklist omits it, fails in substance even when V5 passes. |
| C11 | read | **Achievement standard.** Every sentence has at least one culminating task whose checklist or criteria a teacher could record as evidence for it. |
| C12 | read | **VCE forms** (Book 4). Each culminating task takes its outcome's authentic form (who, what stimulus, what response, what language). Its evidence is valid: the culminating questions are not already answered by earlier items. Every key skill of an outcome used as a culminating task is practised somewhere, not only cited. |
| C13 | read | **Text types and styles** (Book 4). Spread of VCE text types and all five writing styles; every writing task states context, audience, purpose, text type, writing style and length in characters, and every speaking task its audience and time (spine §5.17). |
| C14 | read | **Progression.** Thread by thread, each culminating task stands one step above the previous one; no thread steps back; every `builds_on` names a real earlier item that really prepares the step (a link to "the same slot in the last unit" is not preparation). |
| C15 | read | **Cross-book.** Book 4 visibly rests on Book 1; nothing in Book 4 is a Book 1 move in older clothes; Book 4's new characters are met in reading and used in writing, not drilled. |
| C16 | read | **No template.** Compare the units of a book move by move (purpose, set-up and prompt). The same move in three or more units of a book, or the same cluster of moves repeated, is a template even when ED13 passes. |
| C17 | read | **No curriculum explanation.** Read student-facing strings (prompts, I-can, take-home, headings) for curriculum or marking language that a regex misses (LEDGER-0121). |

## 5. Severity

- **A**: blocks publication. A curriculum claim the item does not meet where it is the item's point, a closed item whose key contradicts its cited source, curriculum wording on a student page, a coverage or evidence claim that is false for the only unit that carries it.
- **B**: a teacher or an accreditation reader would notice (a mis-cited elaboration, thin evidence, a repeated move, a progression link that does not prepare). Fix before publication or answer with a reason.
- **C**: suggestion, logged for John.

## 6. Gate

The curriculum side signs `PASS` for a book when C1–C6 and C8 report 0 fails for it in its own copy, no A finding is open, and every B finding is fixed or answered in writing by John. Findings go to `curriculum.jsonl` as `{"locator","severity","issue","current","wanted"}`; the verdict is recorded in `_archive/qa_rounds/CFCS_R6_Gate_Status.json` under `curriculum`.

## 7. Prompt for a reader

> You are the curriculum and progression reviewer for the CFCS textbooks. Read this file, `CFCS_John_Observations.md`, `CFCS_Upgrade_Plan_VCAA.md` and the progression spine. Run `python3 vcaa_check.py N` and `python3 exercise_check.py --book N` in the copy that holds book N. Then read every unit's exercises beside its record and run C9–C17. Quote unit, item, field and exact text for every finding and give the exact fix. Do not edit any book or record.
