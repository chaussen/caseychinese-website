# AGENTS.md — working in this repository

Whoever you are — a chat session, Claude Code, a design agent, a person — this repository is the only source of truth for the CFCS textbook series. If a rule, a ledger, a schema or a progression table reaches you as an upload or from another folder, it is a **proposal**, not an authority. It becomes authority only by landing here and being signed.

## Where things live

| What | Where |
|---|---|
| The four books | `textbooks/content_b1.json` … `content_b4.json` — the only authority for what is printed |
| Which character is taught where | `textbooks/character_progression_v2.json` — byte-exact master, do not hand-edit |
| Block payloads and fields | `textbooks/Content_Schema_v2_1.md` |
| S tiers, strict contexts, density | `textbooks/S_Tier_Policy.md` |
| Review procedure and severity | `textbooks/CFCS_QA_Oracle_v1_3.md` |
| Text form, level and sequence (the third reviewer) | `textbooks/CFCS_Pedagogy_Reviewer.md`, run with `textbooks/pedagogy_check.py` |
| Exercise-set design (the fourth reviewer) | `textbooks/CFCS_Exercise_Design_Reviewer.md`, run with `textbooks/exercise_check.py` |
| Curriculum alignment and progression (the fifth reviewer, run 4) | `textbooks/CFCS_Curriculum_Reviewer.md`, run with `textbooks/vcaa_check.py`; teacher-side data and the Unit of Work records in `textbooks/vcaa/` (never printed in a student book) |
| John's observations, logged the same day | `textbooks/CFCS_John_Observations.md` — read before any review |
| Authoring loop and budgets | `textbooks/Rebuild_Workflow_v4.md` |
| Settled rulings | `textbooks/CFCS_QA_Decisions_Ledger.json` — **only John (or someone he delegates to in writing) writes entries** |
| What is decided but not yet applied | `textbooks/CFCS_R5_DECISIONS_OPEN.md` — read this before starting work |
| How the rules were reconciled | `textbooks/CFCS_R5_Rule_Library_Consolidation.md` |
| Reader edition | `textbooks/_r5_reader/` — generated, never edited by hand; `render_r5.py` for HTML, `reader_pdf.py` for PDFs |
| Folder guide (what lives where, archive, reference) | `textbooks/README.md` |
| Disposition of the externally packaged rules | `textbooks/CFCS_R5_DECISIONS_OPEN.md` — the package folder was deleted after consolidation |

## The rules that stop sessions drifting

1. **One source per fact.** A number lives in one file. Budgets live in `Rebuild_Workflow_v4.md` and in each content file's measured figures; do not copy them into scripts that can drift.
2. **Validate before delivering.** Run `python3 textbooks/validate_governance.py content_bN.json` (structure, palette, culture gloss, recycling, density, back-matter currency) and `python3 textbooks/r5_check.py` (the Round 5 decisions). Both must be at zero for the thing you touched before you call it done.
3. **Fix requests are field patches.** Quote unit, block, current text, wanted text. No global find-and-replace. Everything a fix touches is provisional until John signs it.
4. **Generated blocks are generated.** `front_matter.contents`, `back_matter.appendix`, `back_matter.review` and `unit.s_support` come from `build_backmatter.py`; run it, never patch them by hand. It is idempotent — run twice and diff.
5. **Never edit the ledger to match the content.** The ledger records what was decided; the content records what is printed. A disagreement between them is a finding to report, not a patch to apply.
6. **The reader is output.** `render_r5.py` rebuilds `_r5_reader/`; `reader_pdf.py` prints the PDFs. PDFs are built locally and not committed (John, 28 Dec 2026: no big PDFs).
7. **Proposals, not overrides.** A new or different version of any rule file (validator, schema, progression) must be brought here as a diff against the current file, listed in `CFCS_R5_DECISIONS_OPEN.md`, and signed. Never overwrite a governing file silently, and never let a chat memory outrank a file.
8. **Read the ledger first.** `CFCS_QA_Decisions_Ledger.json` `_about.how_a_reviewer_uses_it` governs what may be reopened: a ruled locator comes back only as an observation with new evidence.
9. **Vocabulary follows content (ruled by John, 14 Dec 2026).** When options conflict, expand the vocabulary rather than simplify or drop correct content: add an `L`-tier vocabulary row with pinyin and English, or a glossed culture entry. Do not rewrite a correct sentence to fit a smaller word list, and do not stop using a correct word because it is not yet taught.
10. **John's observations go into the repo the day he makes them** (run 2, 19 Dec 2026). Whatever John says about the books, in any chat, is written into `CFCS_John_Observations.md` with a locator and a status before anyone works on it. A report that lives only in a chat is how the B1U1 problem survived two runs.
11. **Four reviewers, four lanes.** The language agent owns idiom and naturalness (it outranks the others on wording). The structure agent owns architecture, counts and generated blocks. The pedagogy reviewer owns text form, level and sequence (Oracle D11, D13, D14). The exercise-design reviewer (run 3, `textbooks/CFCS_Exercise_Design_Reviewer.md`) owns each unit's exercise set as a design: purpose, order, strand balance and no repeated task anywhere in the unit. No reviewer signs off its own author's work. Run 4 (20 Dec 2026) added a fifth lane: the curriculum and progression reviewer (`CFCS_Curriculum_Reviewer.md`) owns alignment with the VCAA documents, coverage and progression across units and books; student books carry no curriculum wording (John, 20 Dec 2026).

## Checks in one line

```
cd textbooks
python3 validate_governance.py content_b1.json   # governance engine
python3 r5_check.py                             # Round 5 decisions + D14, all books
python3 pedagogy_check.py                       # form, level, sequence: locates for the pedagogy reviewer
python3 exercise_check.py                       # exercise design: repeats, strand balance, no template (ED13) (locate-only)
python3 vcaa_check.py 1 2 3 4                   # curriculum: codes verbatim, coverage, no curriculum wording on student pages
python3 build_backmatter.py content_b1.json     # regenerate, then re-run both
python3 render_r5.py                            # reader HTML
```

## History

- Round 1–3: build, audit, fix. Rulings in the ledger.
- Round 4: harness plan only, no review.
- Round 5: structure audit (22 findings), content review (94 findings), questionnaire, reader, answers, rule-library consolidation. The questionnaire answers have all been applied to the four books; `CFCS_R5_DECISIONS_OPEN.md` records what landed and what John still needs to sign off. `validate_governance.py` and `r5_check.py` are both at zero for all four books.
