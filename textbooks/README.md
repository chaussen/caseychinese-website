# CFCS textbooks: folder guide

Read `../AGENTS.md` first. It holds the working rules for this folder.

## The books and the engine (this folder's top level)

| What | Files |
|---|---|
| **The four books** (the only authority for what is printed) | `content_b1.json` … `content_b4.json` |
| **Write characters by unit** (byte-exact; never hand-edit) | `character_progression_v2.json` |
| **Recognise characters by unit** (frozen; signed changes only) | `recognise_schedule.json` |
| **Writing table V3** (signed 29 Dec 2026: 基础写 and 选做写 of all 32 units, printed as 必写字 and 拓展字; a unit follows it once it is listed in `writing_table_v3.units` of the progression, B1U4 first) | `writing_plan_v3.json` |
| **John's rulings** (only John writes it) | `CFCS_QA_Decisions_Ledger.json` |
| **John's observations** (logged the same day) | `CFCS_John_Observations.md` |
| **Data kept by hand** | `support_approved.json` (characters a book may use without teaching them, each with a reason), `reading_overrides.json` (readings the tools get wrong), `radical_names.json` (what each radical is called), `grammar_sequence.json`, `instruction_pinyin.json`, `exercise_design_waivers.json`, `pedagogy_waivers.json` |
| **Data that is generated** | `support_pinyin.json` (`pinyin_gen.py --support`), the generated fields inside `content_bN.json` (`../AGENTS.md` rule 4), `_r5_reader/*.html` |
| **Governing documents** | `Content_Schema_v2_1.md`, `S_Tier_Policy.md`, `Rebuild_Workflow_v4.md`, `CFCS_QA_Oracle_v1_3.md`, `CFCS_Can_Do_Ladder_v1.md`, `CFCS_R5_DECISIONS_OPEN.md`, `CFCS_R5_Rule_Library_Consolidation.md`, `CFCS_Upgrade_Plan_VCAA.md` |
| **Reviewer briefs** | `CFCS_Pedagogy_Reviewer.md`, `CFCS_Exercise_Design_Reviewer.md`, `CFCS_Curriculum_Reviewer.md`, `_archive/run2/CFCS_Language_Agent_Brief_Run2.md`, `design/LAYOUT_REVIEWER.md` |
| **Checks** | `validate_governance.py`, `promotion_check.py` (is every scheduled character taught, does every much-used one have a place), `page_reading_check.py` (reads the rendered HTML: is every reading there), `r5_check.py`, `pedagogy_check.py`, `exercise_check.py`, `vcaa_check.py`, `writing_plan_check.py` (V3 units: does every writing task ask only for characters taught to write by then), `level_marks_check.py` (V3 units: the 必学 and 选做 levels, section headings, tone), `cfcs_ladder_check.py` (with `cfcs_band_profile.py`), `r6_structure_check.py`, `pinyin_sync.py` (with `pinyin_align.py`) |
| **Generators** | `build_backmatter.py` (run twice; idempotent), `pinyin_gen.py --support …` (regenerates `support_pinyin.json`), `render_r5.py` (reader HTML), `reader_pdf.py` (reader PDFs), `build_ledger.py` |
| **Readings on the page** (shared by both renderers and the page check) | `page_readings.py` (what is taught when; the reading of any string), `page_ruby.py` (where a reading prints) |
| **Language lookup kit** (for the language reviewer) | `d10_lookup_kit.py`, `idiom_gate.py`, `colloc.py`, `fixture_score.py`, `cfcs_vocab.json`, `cfcs_idiom_model.json`, `cfcs_r1_fixture.json`; see `D10_README.md` |
| **Older validator and reference pack** (cited by the Oracle) | `validate.py` (superseded by `validate_governance.py`; it still expects eight recognise characters a unit, so do not run it), `build_refpack.py`, `CFCS_QA_Reference_Pack.json` |
| **Project memory** | `CFCS_Textbook_Memory_Archive.md` |

## Folders

| Folder | What is in it |
|---|---|
| `vcaa/` | Teacher-side curriculum data: VCAA content descriptions and elaborations, VCE Chinese SL study design, the progression spines, and the Unit of Work record for each of the 32 units (`vcaa/units/`). Never printed in a student book. |
| `design/` | The print design: `render_design.py` (Books 1–3), `render_design_b4_v8_3.py` (Book 4 imageless preview), the design system, layout reviewer, picture manifests and Gemini prompts (Book 1 and Book 4). |
| `_r5_reader/` | The reading edition, generated HTML: `bookN.html` (student), `bookN_teacher.html` (with the answer key). PDFs are built locally. |
| `reference/` | Source documents: the VCAA Chinese sequences, the community-language-school Unit of Work template and sample, the TLU template. |
| `_archive/` | Finished work kept for the record, used by no check: QA rounds 3–6 and review packets (`qa_rounds/`), the run-1 log (`run1/`), run logs from run 2 on (`run2/`: `DECISION_LOG.md`, `RUN_MANIFEST.json`, briefs and reviews), the round 10 briefs, patches and patch tool (`run10/`). |

A folder whose name starts with `_` is not published on caseychinese.org (GitHub Pages skips it). Everything else in the repository is public.

Outside this folder: `../_school_admin/` (enrolment form copy, adult-class expression of interest) and `../_audio-fix/` (校园阳光 recording fix: scripts, original and final candidates).

**Where things moved (28 Dec 2026).** Older records (the ledger, John's observations, files inside `_archive/`, the Book 1 render report) keep the old names: `archive/` → `_archive/`, `_run2/` → `_archive/run2/`, `school_admin/` → `../_school_admin/`, `audio-fix/` → `../_audio-fix/`, `design/render_design_v7_4_patched.py` → `design/render_design.py`.

**PDFs are not committed** (John, 28 Dec 2026: no big PDFs). Render them locally.

## Build and check

```
# 1. content is edited; 2. pinyin; 3. generated blocks, Books 1 to 4 in order, twice; 4. checks; 5. pages
<venv>/python pinyin_sync.py content_bN.json --fix
<venv>/python pinyin_gen.py --support content_b?.json   # only when a new support character has no reading yet
python3 build_backmatter.py content_bN.json      # twice
python3 validate_governance.py content_bN.json   # 0 errors
<venv>/python promotion_check.py                 # 0
python3 r5_check.py                              # 0
for n in 1 2 3 4; do python3 exercise_check.py --book $n; done   # 0 fails
python3 vcaa_check.py 1 2 3 4                    # 0
<venv>/python r6_structure_check.py              # 0
python3 cfcs_ladder_check.py                     # 0 FAIL
python3 writing_plan_check.py                    # 0 (units rebuilt to writing table V3)
python3 level_marks_check.py                     # 0 (the same units: level marks)
python3 pedagogy_check.py                        # places for a reader to look at
<venv>/python render_r5.py --teacher             # reader HTML
<venv>/python page_reading_check.py              # 0: reads the rendered HTML
<venv>/python reader_pdf.py                      # reader PDFs (WeasyPrint)
<venv>/python design/render_design.py --book 1    # print design, Book 1 (Book 4: design/render_design_b4_v8_3.py --help)
```
`<venv>` is a Python with `pypinyin`, `beautifulsoup4`, `lxml` and `weasyprint`. Everything marked 0 must be 0 for all four books before a merge to `main`.

Older files removed in the run-5 tidy (21 Dec 2026: working snapshots, worklists, one-off patch scripts, the R6 audit sheets, unit digests) are in git history.
