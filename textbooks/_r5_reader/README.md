# CFCS R5 reader

Minimal reading edition generated from content_b1.json .. content_b4.json.

| File | What it is |
|---|---|
| index.html | Entry page with links to all four books (HTML and PDF). |
| book1_R5v1.pdf .. book4_R5v1.pdf | Committed, version-stamped reading PDFs for this fix pass. |
| book1.html .. book4.html | Full book: front matter, 8 units, appendix, back review. |

The PDFs are build output and are not tracked here. To get them (about 20 MB total, 155-191 pages per book):

    chromium --headless --no-pdf-header-footer --print-to-pdf=book1_R5v1.pdf book1.html

Regenerate the HTML from the JSON in the parent folder:

    python3 ../render_r5.py

The edition is deliberately plain: serif body, pinyin under Chinese lines, tables for vocabulary and appendix, no JavaScript, no images. It is for reading, not for classroom projection.

This build includes the whole Round 5 fix pass: the six blockers, all 88 proposed findings, the signed P2–P15 decisions, generated review scope, the instruction-lexicon page and the B1 pinyin pass. The four `../_r5_bookN_report.md` tables list every change for sign-off. Bands 1–2 print pinyin over the 课文 and 拓展阅读; Bands 3–4 keep the text character-only, but the poem, names, new words and support characters still carry readings.
