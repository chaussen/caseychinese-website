# textbooks/design — designed student editions (series design system v2.0)

The designed student editions of the 中文课本 series, built from `textbooks/content_bN.json` and the series design system. One script renders any book that has a content file and an illustration manifest; Books 1 (启蒙 Foundation) and 4 (高级 Senior) are rendered now, Books 2 and 3 later from the same system. Pictures are labelled placeholders until their PNGs exist.

## What is here

| Path | What it is |
|---|---|
| `DESIGN_SYSTEM.md` | The series design system (round 2): band colours, covers, the Kaiti rule, the rainbow stroke cell, dense grids, size classes, page budgets. `book1/DESIGN_SYSTEM.md` now only points here. |
| `render_design.py` | The layout script. Reads the content, the book's manifest and the stroke data; writes the book's HTML and PDF. Imports helpers from `../render_r5.py` and `../pinyin_align.py` (never changes them). |
| `strokes/stroke-data.json` | Stroke outlines and medians for every card character in the four books (Make Me a Hanzi via hanzi-writer-data, Arphic Public License, `strokes/ARPHICPL.TXT`). |
| `reference_original/` | The original design (covers, `assets/stroke-cell.js`, `assets/textbook.css`): reference only. |
| `bookN/CHARACTERS.md` | Cast sheet for the illustrators of Book N. |
| `bookN/PROMPT_PACKAGE.md` | How to make Book N's pictures and drop them in. |
| `bookN/illustrations/manifest.json` | Every picture of Book N: id, anchor, size class, prompt. Source of truth for ids. `prompts.csv` holds the same prompts for batch tools. |
| `bookN/images/` | Finished pictures go here as `<id>.png` (reference sheets in `images/reference/`, not printed). |
| `bookN/bookN_design.html` | One self-contained HTML file (CSS inline, stroke cells inline SVG; pictures referenced as `images/<id>.png`). |
| `bookN/bookN_design.pdf` | A4 print PDF, 3 mm bleed (page box 216 × 303 mm with an A4 TrimBox). |

Student edition only: no answers, answer notes, listening scripts, exercise purposes or teacher notes are printed (the rule of `render_r5.py`).

## Render

From the repository root (`--book` defaults to 1):

```bash
/home/user/venv-py/bin/python textbooks/design/render_design.py --book 1              # HTML + PDF (about 4 min)
/home/user/venv-py/bin/python textbooks/design/render_design.py --book 4              # HTML + PDF (about 2.5 min)
/home/user/venv-py/bin/python textbooks/design/render_design.py --book 4 --html-only  # HTML only (about 45 s: the character cards are measured first)
/home/user/venv-py/bin/python textbooks/design/render_design.py --book 1 --status     # which pictures exist
```

Each run prints:

- how many manifest ids were placed (all of them) and how many have a PNG;
- the **Kaiti scan**: every Chinese run in the HTML is checked; it must be inside a Kai element (learnable text) or a named heading/label (block-header tabs, section titles, unit titles, skill pills, chips, cover furniture). The count "outside both" must be 0, otherwise the script exits with status 1. Chinese quoted inside English (glosses, notes) is wrapped in Kai automatically and counted. Add `--scan` to list every heading/label string;
- the PDF page count, the front-matter pages and the **pages per unit**;
- **headings left at a page foot**: any block header, activity band, sub-header or section title with under 20 mm of its own content (in its own column) below it, when its block goes on to the next page (DESIGN_SYSTEM §4.2);
- any line or picture past the bottom margin;
- **sideways overflow**: any line wider than its box by more than 1 mm, with the page and the start of its text;
- the tallest character card and every card over the book's limit (82 mm Book 1, 75 mm Book 4; a report, not an error: §7.2 explains the heights).

The HTML is deterministic: rendering twice gives byte-identical HTML. `--units 1,4` renders only those units (a proofing aid; the output is then partial, so re-run without it before handing a book on).

On another machine: `pip install weasyprint pypinyin Pillow` (WeasyPrint also needs Pango: `brew install pango` on macOS, the GTK runtime on Windows), then run the same commands with `python3` in place of the path above.

### Fonts

Install these before a print render; otherwise the PDF falls back to whatever the machine has. The proof renders use the fallbacks in brackets.

| Role | Production face | Proof fallback |
|---|---|---|
| All learnable Chinese (课文, cards, vocabulary, exercises, culture, take-home …) | **方正楷体简体 FZKai-Z03S** (licensed for print; or 华文楷体 STKaiti) | AR PL UKai CN (`fonts-arphic-ukai`). Never LXGW WenKai: its forms follow a Japanese base in places. |
| Chinese titles and headings (cover title, unit titles, block tabs, section titles) | Source Han Serif SC Heavy / Bold | WenQuanYi Zen Hei |
| Chinese labels (pills, chips, table heads) | Source Han Sans SC Medium | WenQuanYi Zen Hei |
| Pinyin | Andika | Inter, then DejaVu Sans |
| English headings, labels, numbers | Nunito ExtraBold / Bold | Inter |
| English body | Books 1–2 Andika; Books 3–4 Source Serif 4 | DejaVu Sans / DejaVu Serif |
| Stroke-order numerals | Schibsted Grotesk 800 | Inter ExtraBold |

## Swap a picture in

1. Save the PNG as `bookN/images/<id>.png` (the id is in `bookN/illustrations/manifest.json` and on each placeholder box).
2. Re-run the render for that book. The HTML and the PDF now show the picture in the same box at the same size; reused pictures (avatars, picture cards and their 11 mm vocabulary thumbnails) update everywhere at once.
3. A file that is missing, unreadable or not a PNG is drawn as the placeholder (the script prints a warning). In the HTML, an image that fails to load in the browser also falls back to its placeholder.

Pictures may be added a few at a time; nothing else needs to change. Placeholders show the id, the pixel size and the size class; boxes under 40 mm show only the id and size, and the 11 mm thumbnails only a picture glyph (the brief is in the tooltip).

## Status (20 Dec 2026, design round 2 after the independent review)

| | Book 1 · 启蒙 | Book 4 · 高级 |
|---|---|---|
| Manifest ids placed | 113 of 113 (0 PNGs yet) | 32 of 32 (0 PNGs yet) |
| Stroke cells | every core and extension card (80) | every core and extension card (152) |
| Kaiti scan | 0 Chinese runs outside Kai or headings (the 部首 radical is Kai too) | 0 |
| Headings at a page foot / lines past the margin / sideways overflow | none / none / none | none / none / none |
| PDF pages | 156: front 6 · units 15, 16, 17, 17, 18, 18, 19, 20 · back 10 | 147: front 5 · units 15, 15, 16, 16, 16, 16, 18, 17 · back 13 |

**Page targets revised.** The first round-2 targets (Book 1 12–14 pages a unit, Book 4 10–12) are not met. With Kai at the §3.3 sizes, ruby pinyin in Book 1, every writing box an item needs, a rainbow-cell card for every core and extension character, and Book 4's long texts, the units measure 15–20 pages in Book 1 and 15–18 in Book 4; DESIGN_SYSTEM §10 now gives these numbers as the targets, with a block-by-block breakdown, the reasons, and the levers left (each a decision for John). Round 1 was about 30 pages a unit.

**Illustration style changed (John, 19 Dec 2026).** All pictures now use one minimalist style: a mainland Chinese textbook look with the feel of ink-and-wash painting. Both manifests and `prompts.csv` files carry it (`global_style`, `style_negative`); see each book's PROMPT_PACKAGE §2 and DESIGN_SYSTEM §12. No picture id, size or aspect changed.

**Cast ages** across the series: DESIGN_SYSTEM §13 and both CHARACTERS.md files (two content questions for John: 小红 13 or 15 in Book 4 Unit 5; 小红 10 in a Book 1 Unit 8 example sentence).

Books 2 and 3: add `book2/` and `book3/` with a manifest, then `--book 2` / `--book 3` render with the band colours and cover already in the script (their sizes are provisional, §3.3).
