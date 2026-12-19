# CFCS R5 reader

Minimal reading edition generated from `content_b1.json` .. `content_b4.json`.

| File | What it is |
|---|---|
| `index.html` | Entry page with links to the four student books. |
| `book1.html` .. `book4.html` | **Student edition**: front matter, 8 units, appendix, back review, exercises with prompts only. No answers, answer notes, English marking notes or listening scripts are printed. |
| `bookN_teacher.html` | **Teacher edition** (generated on request), identical pages plus a clearly marked answer key with all keys, scripts and correct `match` pairs. |

Build:

    cd textbooks
    python3 render_r5.py            # student HTML + index
    python3 render_r5.py --teacher  # additionally writes bookN_teacher.html

Print a PDF locally from the HTML you need:

    chromium --headless --no-pdf-header-footer --print-to-pdf=book1.pdf book1.html

PDFs are build output, but since 2026-12-19 the current set is committed (force-added
past the `*.pdf` ignore rule) at John's request, so it can be read from GitHub mobile.
Rebuild them after any content change and commit again; a PDF older than its
`content_bN.json` is stale. Round 6 had removed the committed R5v1 PDFs: they
predated the student/teacher split and printed every answer under its item.
John lifted LEDGER-0320 part (1) on 19 Dec 2026 (LEDGER-0326), so `book4*.pdf` is no longer a draft.

**Run 2 (2026-12-19):** the committed PDFs were rebuilt from the run-2 content with WeasyPrint (Chromium was not available in that session), so page layout differs slightly from a Chromium print. Run 2b: rebuilt again the same way from the final content; B1–B3 were publishable per `CFCS_R6_Gate_Status.json` and B4 a draft (LEDGER-0320).

**Run 3 (2026-12-19):** rebuilt again with WeasyPrint after the exercise redesign. All four books are publishable per `CFCS_R6_Gate_Status.json`. The teacher key now prints each item's purpose, and translation items print their English sentences (`stem_en`), which earlier builds left out.

The edition is deliberately plain: serif body, pinyin under Chinese lines,
tables for vocabulary and appendix, no JavaScript, no images. It is for
reading, not for classroom projection.

The build includes the Round 5 decisions and the signed Round 6 patches.
Bands 1–2 print pinyin over the 课文 and 拓展阅读; Bands 3–4 keep the text
character-only, but the poem, names, new words and support characters still
carry readings.
