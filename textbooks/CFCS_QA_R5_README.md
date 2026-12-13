# CFCS — Round 5 deliverables

Date: 14 December 2026. Scope: four books, 32 units, 384 blocks. No content files were changed in this round; this is a review plus a reader edition.

| File | What it is |
|---|---|
| CFCS_QA_R5_Structure_Audit.md | Structure, consistency and progression audit. 22 findings (1 critical, 10 major, 9 minor, 2 observations), six appendices with band/unit tables, exercise and pinyin matrices, radical sequence, exact budget overruns. |
| CFCS_QA_R5_Content_Findings.md | Content and idiomaticity review. 94 findings (6 blockers, 29 major, 59 minor), full blocker detail, majors by category, minors by book, seven cross-cutting patterns, verification notes. |
| CFCS_QA_R5_findings.json | Machine-readable content findings, R5-C001–R5-C094, with band, unit, block, quote, category, severity, issue, fix, source reviewer and status. |
| CFCS_QA_R5_Questionnaire.md | 16 policy questions + 15 content decisions, plus fix classes, confirmations and settled items. Fill in ANSWER lines and return. |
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

Answer the questionnaire. Blank means apply the recommendation. After that, the fix pass can be applied in one sweep and the reader regenerated.

Open the reader at _r5_reader/index.html.
