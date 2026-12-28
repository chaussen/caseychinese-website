# CFCS — Round 5 deliverables

Date: 14 December 2026. Scope: four books, 32 units, 384 blocks. No content files were changed in this round; this is a review plus a reader edition.

**Governing files.** From 14 December 2026 this repository is the only source of truth for the series. The rules live here, not in a folder passed between chats:

| Rule | File |
|---|---|
| Which character is taught where | `character_progression_v2.json` (library master, byte-exact) |
| Budgets, palette, culture gloss, recycling, S-density, back-matter currency | `validate_governance.py` |
| Round 5 decisions that no tool checked | `r5_check.py` |
| Back-matter generation | `build_backmatter.py` |
| Block payloads and fields | `Content_Schema_v2_1.md` |
| S tiers and strict contexts | `S_Tier_Policy.md` |
| Review procedure and severity | `CFCS_QA_Oracle_v1_3.md` |
| Authoring loop | `Rebuild_Workflow_v4.md` |
| Settled rulings | `CFCS_QA_Decisions_Ledger.json` (v2.4) |

How they were reconciled, and the three defects the reconciliation exposed: **CFCS_R5_Rule_Library_Consolidation.md**. The externally packaged `library-rules/` folder was merged and then deleted; what each file became is recorded in CFCS_R5_DECISIONS_OPEN.md.

| File | What it is |
|---|---|
| CFCS_QA_R5_Structure_Audit.md | Structure, consistency and progression audit. 22 findings (1 critical, 10 major, 9 minor, 2 observations), six appendices with band/unit tables, exercise and pinyin matrices, radical sequence, exact budget overruns. |
| CFCS_QA_R5_Content_Findings.md | Content and idiomaticity review. 94 findings (6 blockers, 29 major, 59 minor), full blocker detail, majors by category, minors by book, seven cross-cutting patterns, verification notes. |
| CFCS_QA_R5_findings.json | Machine-readable content findings, R5-C001–R5-C094, with band, unit, block, quote, category, severity, issue, fix, source reviewer and status. |
| CFCS_QA_R5_Questionnaire.md | 16 policy questions + 15 content decisions, plus fix classes, confirmations and settled items. Now carries the design agent's answers. |
| CFCS_QA_R5_Response.md | Read of those answers: 34 accepted, 3 argued (P3, P4, P2's review_rows), 2 blank items read as apply; the library consolidation answer; ledger bookkeeping. |
| CFCS_R5_Rule_Library_Consolidation.md | The packaged rule files vs the repository: what governs, what was replaced, what still diverges. |
| CFCS_R5_Blockers.md | The six blockers with locator, current text, why wrong, and exact replacement. |
| validate_governance.py | Library validator, working-directory assumption removed. 45 errors on the current books. |
| r5_check.py | The Round 5 decisions no tool enforced: kinds, optional, family tasks, vocabulary, review scope, floors, currency. 752 failures = the fix list. |
| _r5_reader/index.html | Minimal readable edition of all four books; links to per-book HTML and PDF. |
| _r5_reader/book1.html … book4.html | Full books from the JSON: front matter, 8 units each, appendix, back review. |
| _r5_reader/book1.pdf … book4.pdf | Print versions (A4, 155–191 pages each). |
| render_r5.py | Regenerates the HTML from content_b1–b4.json. |
| r5lib.py, r5_metrics.py, _r5_metrics.json | Metrics engine and raw per-unit data used by the structure audit. |

## What the review found

- **Structure:** the architecture is sound (fixed block order, clean W/R progression, correct contents and appendix), but the books do not say the same thing about themselves: B3's pinyin rule is contradicted by four dialogue units, B4's conventions promise a radical corner that the ledger deliberately removed, and the B3 review sequence skips a unit. Vocabulary load is not monotonic (new words per unit 37/57/28/44), and B4's text and reading budgets are exceeded at the median.
- **Content:** 32 units were read in full. Six blockers are verified: 卡片 with 个 instead of 张; 世界 glossed tiānxià; 十分 glossed “ten past”; 反过来 glossed “upside down”; a true/false key that marks a true statement false; and a fill-in blank with no possible answer. The larger pattern is drift between parallel artefacts (pinyin vs characters, text vs speaking model, stem vs key, Chinese vs English).
- **Process:** three approved R3 policy answers (P2(a), P3, P4) are not reflected in the content. This is why the previous round could pass while the books still contained these errors.

## Next step

The questionnaire is answered. Six things still need a person, not a script:

1. **P3** — accept that B4 operates at its +10% ceiling, and either move the printed figure or accept a standing headroom report.
2. **P4** — flat culture floor 230 (B3 level with B2) or the tiered 230/260/290.
3. **P2** — `review_rows` = earlier words reused in this unit (my reading), and whether `review.recycle_words` is its carrier.
4. **P10** — sign the five radical replacements before they are written.
5. **P16** — rebuild the governance checks here (done, in `r5_check.py`) or wait for a canonical copy elsewhere (withdrawn, since the repo now governs).
6. **Ledger** — sign `LEDGER-0319` and the supersession of `LEDGER-0266`; both are drafts.

After those, the fix pass runs in one sweep and the reader is regenerated.

Open the reader at _r5_reader/index.html.
