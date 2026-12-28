# CFCS textbooks: folder guide

Read `../AGENTS.md` first. It holds the working rules for this folder.

## The books and the engine (this folder's top level)

| What | Files |
|---|---|
| **The four books** (the only authority for what is printed) | `content_b1.json` … `content_b4.json` |
| **Character progression** (byte-exact; never hand-edit) | `character_progression_v2.json` |
| **John's rulings** (only John writes it) | `CFCS_QA_Decisions_Ledger.json` |
| **John's observations** (logged the same day) | `CFCS_John_Observations.md` |
| **Data the checks read** | `grammar_sequence.json`, `instruction_pinyin.json`, `support_pinyin.json`, `exercise_design_waivers.json`, `pedagogy_waivers.json` |
| **Governing documents** | `Content_Schema_v2_1.md`, `S_Tier_Policy.md`, `Rebuild_Workflow_v4.md`, `CFCS_QA_Oracle_v1_3.md`, `CFCS_Can_Do_Ladder_v1.md`, `CFCS_R5_DECISIONS_OPEN.md`, `CFCS_R5_Rule_Library_Consolidation.md`, `CFCS_Upgrade_Plan_VCAA.md` |
| **Reviewer briefs** | `CFCS_Pedagogy_Reviewer.md`, `CFCS_Exercise_Design_Reviewer.md`, `CFCS_Curriculum_Reviewer.md`, `CFCS_Language_Agent_Brief_Run2.md`, `design/LAYOUT_REVIEWER.md` |
| **Checks** | `validate_governance.py`, `r5_check.py`, `pedagogy_check.py`, `exercise_check.py`, `vcaa_check.py`, `cfcs_ladder_check.py` (with `cfcs_band_profile.py`), `r6_structure_check.py`, `pinyin_sync.py` (with `pinyin_align.py`) |
| **Generators** | `build_backmatter.py` (run twice; idempotent), `pinyin_gen.py --support …` (regenerates `support_pinyin.json`), `render_r5.py` (reader HTML; `page_ruby.py` decides where a reading prints, `radical_names.json` names the radicals), `reader_pdf.py` (reader PDFs), `build_ledger.py` |
| **Language lookup kit** (for the language reviewer) | `d10_lookup_kit.py`, `idiom_gate.py`, `colloc.py`, `fixture_score.py`, `cfcs_vocab.json`, `cfcs_idiom_model.json`, `cfcs_r1_fixture.json`; see `D10_README.md` |
| **Older validator and reference pack** (cited by the Oracle) | `validate.py`, `build_refpack.py`, `CFCS_QA_Reference_Pack.json` |
| **Project memory** | `CFCS_Textbook_Memory_Archive.md` |

## Folders

| Folder | What is in it |
|---|---|
| `vcaa/` | Teacher-side curriculum data: VCAA content descriptions and elaborations, VCE Chinese SL study design, the progression spines, and the Unit of Work record for each of the 32 units (`vcaa/units/`). Never printed in a student book. |
| `design/` | The print design: `render_design.py` (Books 1–3), `render_design_b4_v8_3.py` (Book 4 imageless preview), the design system, layout reviewer, picture manifests and Gemini prompts (Book 1 and Book 4). |
| `_r5_reader/` | The reading edition, generated HTML: `bookN.html` (student), `bookN_teacher.html` (with the answer key). PDFs are built locally. |
| `reference/` | Source documents: the VCAA Chinese sequences, the community-language-school Unit of Work template and sample, the TLU template. |
| `_archive/` | Finished work kept for the record, used by no check: QA rounds 3–6 and review packets (`qa_rounds/`), the run-1 log (`run1/`), run logs from run 2 on (`run2/`: `DECISION_LOG.md`, `RUN_MANIFEST.json`, briefs and reviews). |

A folder whose name starts with `_` is not published on caseychinese.org (GitHub Pages skips it). Everything else in the repository is public.

Outside this folder: `../_school_admin/` (enrolment form copy, adult-class expression of interest) and `../_audio-fix/` (校园阳光 recording fix: scripts, original and final candidates).

**Where things moved (28 Dec 2026).** Older records (the ledger, John's observations, files inside `_archive/`, the Book 1 render report) keep the old names: `archive/` → `_archive/`, `_run2/` → `_archive/run2/`, `school_admin/` → `../_school_admin/`, `audio-fix/` → `../_audio-fix/`, `design/render_design_v7_4_patched.py` → `design/render_design.py`.

**PDFs are not committed** (John, 28 Dec 2026: no big PDFs). Render them locally.

## Build and check

```
python3 build_backmatter.py content_bN.json      # twice
for n in 1 2 3 4; do python3 exercise_check.py --book $n; done
python3 vcaa_check.py 1 2 3 4
python3 validate_governance.py content_bN.json
python3 r5_check.py; python3 cfcs_ladder_check.py; python3 pedagogy_check.py
<venv>/python r6_structure_check.py; <venv>/python pinyin_sync.py content_bN.json
<venv>/python render_r5.py --teacher            # reader HTML (needs pypinyin since round 10)
<venv>/python page_reading_check.py              # every reading John's ruling asks for is on the page: must be 0
<venv>/python reader_pdf.py                       # reader PDFs (WeasyPrint)
<venv>/python design/render_design.py --book 1    # print design, Book 1 (Book 4: design/render_design_b4_v8_3.py --help)
```
Older files removed in the run-5 tidy (21 Dec 2026: working snapshots, worklists, one-off patch scripts, the R6 audit sheets, unit digests) are in git history.
