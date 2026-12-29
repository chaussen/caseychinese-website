# textbooks/design — designed student editions (series design system v2.6)

The designed student editions of the 中文课本 series, built from `textbooks/content_bN.json` and the series design system. One script renders any book that has a content file and an illustration manifest; Book 1 (启蒙 Foundation) is rendered now, Books 2 and 3 later from the same system. Book 4 (高级 Senior) v8.3 has new block types and is rendered by `render_design_b4_v8_3.py` as an imageless preview. Pictures are labelled placeholders until their PNGs exist.

## What is here

| Path | What it is |
|---|---|
| `DESIGN_SYSTEM.md` | The series design system (round 2, layout round 3 and its fix rounds: §0a–§0d, run 4: §0e, run 6: §0f): band colours, covers, the Kaiti rule, the rainbow stroke cell, dense grids, size classes, page budgets. |
| `render_design.py` | The layout script. Reads the content, the book's manifest and the stroke data; writes the book's HTML and PDF. Imports helpers from `../render_r5.py` and `../pinyin_align.py` (never changes them). |
| `item_fields_check.py` | Reads the finished HTML back (print design of Book 1, reading edition of all four books) and fails when a student-facing field of the content is not on the page, or a listening script is. Must be 0. |
| `trim_a4.py` | `trim_a4.py IN.pdf OUT.pdf`: an A4 copy of a design PDF without its bleed (every page box set to the TrimBox). |
| `review_copy.py` | `review_copy.py IN.pdf OUT.pdf [scale] [quality]`: a light copy for upload or mail. Every picture is stored smaller; the text and the layout are untouched. |
| `page_turn_check.py` | `page_turn_check.py --book N`: fails when an exercise, a 拓展阅读 or a 拓展写作 runs from an odd page to the even page behind it. A full render makes the same check. |
| `strokes/stroke-data.json` | Stroke outlines and medians for every card character in the four books (Make Me a Hanzi via hanzi-writer-data, Arphic Public License, `strokes/ARPHICPL.TXT`). |
| `reference_original/` | The original design (covers, `assets/stroke-cell.js`, `assets/textbook.css`): reference only. |
| `bookN/CHARACTERS.md` | Cast sheet for the illustrators of Book N. |
| `bookN/PROMPT_PACKAGE.md` | How to make Book N's pictures and drop them in. |
| `bookN/illustrations/manifest.json` | Every picture of Book N: id, anchor, size class, prompt; `slot_mm` / `slot_px` / `slot_note` where the fill planner changed a printed slot (a cut opener, an inset one size up). Source of truth for ids. `prompts.csv` holds the same prompts for batch tools. |
| `bookN/images/` | Finished pictures go here as `<id>.png` (reference sheets in `images/reference/`, not printed). |
| `bookN/layout_plan.json` | The fill planner's decisions for Book N (which items go full width or may break, where a picture moves, an opener picture's cut, grown cards, grids and drawing boxes, vertical justification). Written by a full render, read by `--html-only`. |
| `bookN/plan_seeds.json` | Layout choices made by eye for a unit (an item kept whole, more or less space after an item, a smaller picture). The fill planner starts from them; what each key does is in the file's `_about`. Optional. |
| `LAYOUT_REVIEWER.md` | The publication-layout reviewer's contract; `review_shots_o16/` holds John's round-2 screenshots. |
| `bookN/bookN_design.html` | One self-contained HTML file (CSS inline, stroke cells inline SVG; pictures referenced as `images/<id>.png`). |
| `bookN/bookN_design.pdf` | A4 print PDF, 3 mm bleed (page box 216 × 303 mm with an A4 TrimBox). Built locally, not committed. |

Student edition only: no answers, answer notes, listening scripts, exercise purposes or teacher notes are printed (the rule of `render_r5.py`).

## Render

After adding or changing a picture, make its print copy first: `python3 textbooks/design/soften_images.py --book 1`. It writes `book1/images_print/` (paper colour removed, soft edges, and the brushed edge used under each unit opener); `images/` keeps the originals.

From the repository root (`--book` defaults to 1):

```bash
/home/user/venv-py/bin/python textbooks/design/render_design.py --book 1              # fill planner + HTML + PDF (about 10 min; add --slots to write the printed picture slots into the manifest)
/home/user/venv-py/bin/python textbooks/design/render_design.py --book 4              # fill planner + HTML + PDF (about 7 min)
/home/user/venv-py/bin/python textbooks/design/render_design.py --book 4 --html-only  # HTML only from the saved plan (about 1 min: cards, items and boxes are measured first)
/home/user/venv-py/bin/python textbooks/design/render_design.py --book 1 --from-plan  # HTML + PDF from the saved plan, no planner run (about 3 min; e.g. after a new picture)
/home/user/venv-py/bin/python textbooks/design/render_design.py --book 1 --status     # which pictures exist
```

Each run prints:

- how many manifest ids were placed (all of them) and how many have a PNG;
- the **Kaiti scan**: every Chinese run in the HTML is checked; it must be inside a Kai element (learnable text) or a named heading/label (block-header tabs, section titles, unit titles, skill pills, chips, cover furniture). The count "outside both" must be 0, otherwise the script exits with status 1. Chinese quoted inside English (glosses, notes) is wrapped in Kai automatically and counted. Add `--scan` to list every heading/label string;
- the PDF page count, the front-matter pages and the **pages per unit**;
- **headings left at a page foot**: any block header, activity band, sub-header or section title with under 20 mm of its own content (in its own column) below it, when its block goes on to the next page (DESIGN_SYSTEM §4.2);
- any line or picture past the bottom margin;
- **sideways overflow**: any line wider than its box by more than 1 mm, with the page and the start of its text;
- the tallest character card and every card over the book's limit (82 mm Book 1, 75 mm Book 4; a report, not an error: §7.2 explains the heights), the card heights used, and (run 6) any card whose text flows through its columns or that stands at its own height (§7.2);
- **ruby word spaces** (layout review 2): how many word boundaries needed space, the widest space between two words and how many exceed 1.5 mm (printed as CHECK FAILS when any do; the PDF is still written);
- **doubled brackets** (layout review 4): every （（ or ）） in the printed text; the count must be 0, otherwise the script exits with status 1 (CHECK FAILS);
- **text lines over a picture** (run 4): every text line on a page is checked against every picture on it (a line inside a picture's own placeholder apart); the count must be 0 (printed as CHECK FAILS otherwise);
- **pictures dropped in run 4** (`dropped_run4: true` in the manifest): kept in the manifest for the record, never printed; counted apart from the placed ids, and the line fails if one prints;
- **inline answer boxes** (layout review 2): every one-character blank's box is checked against the text before it on its line; the count drawn over the text must be 0;
- the **page fill** (layout round 3): the blank depth at the foot of every unit page, the count of pages ending more than 30 mm short, and for each such page what the next page starts with; then (layout review 3) every page but a unit's last whose **white in total** (foot plus vertical justification) is over 30 mm;
- **slots the fill planner resized** (layout review 3): the openers it cut and the insets it printed one size up, with their printed slot in pixels, and a warning when the manifest's `slot_px` does not match (update the manifest and the prompt package, then the picture pack).

**Fill planner (layout round 3).** Before the PDF, a full run lays each unit out alone (four at a time), finds every page that ends more than 26 mm short (4 mm inside the 30 mm rule, since a measure of the ink finds a page 1–3 mm shorter than the box tree) and makes the smallest in-order change that fills it (DESIGN_SYSTEM §4.2: steps 0–7, from cutting the opener picture to growing the unit's last writing grid), repeating until nothing changes. The decisions are written to `bookN/layout_plan.json`; `--html-only` reads that file, so the HTML is byte-identical with or without a PDF run, and twice in a row. `--units` skips the planner.

**The planner since round 10, second pass.** Each unit is planned to its end in its own process. The pages are planned 3 mm shorter than they print (`SPARE_MM`), and the plan records the element that opens each page (`pb-…`), so a word more or less in the content moves no page. If a unit no longer has the number of pages its plan was made for (`np-N`), a `--from-plan` run says `PLAN OUT OF DATE`, frees that unit's page breaks and prints; run the planner again. After any change that adds or removes an item, run the full command.

**Room to work in.** Where a prompt tells the child to draw, tally or number, the page has the room for it: `SPACES` in `render_design.py` lists these items by a phrase of the Chinese prompt (drawing box, tally table, faces, number boxes, schoolbag outline). The run prints `CHECK FAILS` when a phrase no longer matches exactly one item, i.e. when the prompt was reworded: change the phrase there.

**Readings on characters not yet taught (round 10, John 28 Dec 2026).** Books 1–2 print a reading on every occurrence of a character the book has not taught by that unit, page furniture included. The rule and the readings live in `../page_ruby.py` (which reads `../page_readings.py`); here `zh()` and `hz()` set them, `furn()` and `tag2()` do headings, labels and tags, and `kai_wrap()` puts pinyin after Chinese quoted in English and catches anything no builder set (the run prints a line when it does). Radicals are named from `../radical_names.json`. Check the HTML with `python3 textbooks/page_reading_check.py --book 1 textbooks/design/book1/book1_design.html`: it must be at 0. Books 3–4 of the print design do not carry the per-unit first-occurrence readings yet; the reading edition does.

**Proofing some units.** `--units 1,2` writes `bookN_proof.html/.pdf` (not committed) from the saved plan and leaves the book's own files alone; add `--plan` to run the fill planner for just those units.

The HTML is deterministic: rendering twice gives byte-identical HTML. 

On another machine: `pip install weasyprint pypinyin Pillow` (WeasyPrint also needs Pango: `brew install pango` on macOS, the GTK runtime on Windows), then run the same commands with `python3` in place of the path above.

### Fonts

The kai font is in the repository: nothing to install. **To change its edition**, put the file in `fonts/` and change one line, `KAI_FONT_FILE` in `../render_r5.py`; the print design, the reading edition and the Book 4 preview all read it. Install the others before a print render; otherwise the PDF falls back to whatever the machine has.

| Role | Production face | Proof fallback |
|---|---|---|
| All learnable Chinese (课文, cards, vocabulary, exercises, culture, take-home …) | **LXGW WenKai GB** (霞鹜文楷 GB, mainland standard forms), the CFCS kai font for all four books (John, 28 Dec 2026): bundled in `fonts/` with its licence `fonts/OFL.txt` (SIL OFL 1.1), embedded as `CFCSKai` | The same file; a render stops if it is missing |
| Chinese titles and headings (cover title, unit titles, block tabs, section titles) | Source Han Serif SC Heavy / Bold | WenQuanYi Zen Hei |
| Chinese labels (pills, chips, table heads) | Source Han Sans SC Medium | WenQuanYi Zen Hei |
| Pinyin | Andika | Andika (installed 20 Dec 2026, embedded in the proofs) |
| English headings, labels, numbers | Nunito ExtraBold / Bold | Inter (block-header English in spaced capitals, so nothing is synthesised) |
| English body | Books 1–2 Andika; Books 3–4 Source Serif 4 | Andika / DejaVu Serif |
| Stroke-order numerals | Schibsted Grotesk 800 | Inter ExtraBold |

## Swap a picture in

1. Save the PNG as `bookN/images/<id>.png` (the id is in `bookN/illustrations/manifest.json` and on each placeholder box).
2. Re-run the render for that book. The HTML and the PDF now show the picture in the same box at the same size; reused pictures (avatars, picture cards and their 11 mm vocabulary thumbnails) update everywhere at once.
3. A file that is missing, unreadable or not a PNG is drawn as the placeholder (the script prints a warning). In the HTML, an image that fails to load in the browser also falls back to its placeholder.

Pictures may be added a few at a time; nothing else needs to change. Placeholders show the id, the pixel size and the size class; boxes under 40 mm show only the id and size, and the 11 mm thumbnails only a picture glyph (the brief is in the tooltip).

## Status (22 Dec 2026, run 6 fix round 2, after layout review r6)

Layout review r6 (`/home/user/run6/layout_review_r6.md`) did not sign: 20 findings outside the run-lead rule, from four causes. Each is now fixed once in the engine (DESIGN_SYSTEM §0g): the measure lays elements out as printed (the Kai wrap included), so a Book 1 card's last line ends at least 1.5 mm above its trace row; a Book 4 card whose 字源 the columns pushed into column 2 lets it break instead, so 字源 starts under the head on every card; every tile, chip, picture-card and word-chip set balances its rows; Latin inside learner Chinese prints in the pinyin or English face, never Kai's own Latin. The back-matter recto head names the section the page opens with. Notes: `/home/user/run6/layout_fixes_r6b.md`. The re-sign comes next.

| | Book 1 · 启蒙 | Book 4 · 高级 |
|---|---|---|
| PDF pages | 150: front 7 · units 14, 17, 16, 17, 17, 17, 17, 18 · back 10 | 166 (was 167): front 5 · units 18, 17, 19, 18, 19, 19, 19, 20 · back 12 |
| Mid-unit pages over 60 mm at the foot | none | none |
| Mid-unit pages 30–60 mm (ink), each before a block or item that cannot break | 2: p27 46.0, p69 33.3 | 6: p24 30.7 and p41 30.1 (opener pages), p30 32.6, p58 52.9, p131 32.6, p146 35.2 |
| Unit last pages | all at least 64 % full | all at least 62 % full |
| White bands of 16 mm or more inside a unit page (ink, 40 dpi) | none | none |
| Character cards | text to trace row at least 1.51 mm on all 80 cards; 字源 under the head on all | no text clipped on 152 cards; 字源 under the head on all; 7 cards flow 字源 through their columns (将, 娱, 绸, 迹, 简, 适, 侨); 侨 and its page-mates 68.4 mm |
| Latin printed in Kai / Kaiti scan / doubled brackets / text over a picture / overflow | 0 / 0 / 0 / 0 / none | 0 / 0 / 0 / 0 / none |
| Ruby word spaces | widest 1.11 mm, 0 over 1.5 mm | no ruby |

## Status (22 Dec 2026, run 6: layout pass after the run 5 content and the language review)

Run 5 added exercise items (Book 1 18 a unit, Book 4 16–17) and a new Book 1 picture with a colouring-task layout (B1 U2 item 12); run 6 changed wording. This pass brings both books back to the contract (DESIGN_SYSTEM §0f): the page measure now sees pages that a split item's stretched box or a picture placeholder hid (B1 p130); a card over the book's card limit flows its text through its columns and its page-mates take its height (Book 4 U6: cards 118 mm before, 67.7 mm now, U6 22 → 20 pages); new planner levers set a wide exercise picture beside short sub-items or a 排一排's tiles (`wside`), give only the last sub-items a row or ruled line more (`growl`), let a wide 拓展阅读 picture follow its reading, and let an item break between a wide picture and a picture-beside-body row; 读后 rows of up to four questions never split; picture option chips close up or balance their rows. Manifests (`slot_mm` / `slot_px` / `slot_note`) give the slots of this render. Notes with before and after figures: `/home/user/run6/layout_fixes_r6.md`. The independent re-sign comes next.

| | Book 1 · 启蒙 | Book 4 · 高级 |
|---|---|---|
| PDF pages | 150 (was 151): front 7 · units 14, 17, 16, 17, 17, 17, 17, 18 · back 10 | 167 (was 169): front 5 · units 18, 17, 19, 18, 19, 20, 19, 20 · back 12 |
| Mid-unit pages over 60 mm at the foot | none (was 3: p80, p131, p140; 92–105 mm by ink) | none (was 4: U6 card pages p100–p103, 86 mm) |
| Mid-unit pages 30–60 mm (ink), each before a block or item that cannot break | 2: p27 44.7, p69 30.1 | 7: p24 30.7 and p41 30.1 (opener pages, 29.7 / 28.9 by the box tree), p30 32.6, p58 52.9, p107 33.9, p123 33.3, p147 34.5 |
| Unit last pages | all at least 65 % full | all at least 63 % full |
| White bands of 16 mm or more inside a unit page (ink, 40 dpi) | none | none |
| Character cards | one height a block, tallest 78 mm | tallest 67.7 mm (U6: 侨 flows its text; 籍 and 华 on its page at the same height) |
| Kaiti scan / doubled brackets / text over a picture / overflow | 0 / 0 / 0 / none | 0 / 0 / 0 / none |
| Ruby word spaces | widest 1.11 mm, 0 over 1.5 mm | no ruby |

## Status (21 Dec 2026, run 4: layout pass on the upgraded content)

The exercises of Books 1 and 4 were rewritten against the VCAA documents (run 4: new task forms, labelled text panels, English questions with ruled lines, open listening questions, tone rows, new exercise pictures). This pass makes the new content meet the publication-layout contract again (DESIGN_SYSTEM §0e): English questions and text panels count as parts an item may break between (B4 p81, 109 mm short, and p98 now fill); text panels never break and their labels are Kai in deep; ruled answer lines one visible weight; a scene or inset exercise picture stands beside its item's body instead of alone at half width; short tone-row and tile items pair with their neighbour; framed speaking models and two-row grids never split; Book 4's two-column culture English and Book 1's three-column glossaries no longer run under a floated picture (a new render check counts text lines over a picture); ruby word space spread along runs of wide pinyin; three new planner levers (an exercise picture back above its body, a split item kept whole on a short page, a box's inset on the page before one size up); drawing boxes framed solid. Manifests (`slot_mm` / `slot_px` / `slot_note`) and both prompt packages give the slots of this render. Notes against every issue, with before and after figures: `/home/user/run4/layout_fixes_r4.md`. The independent re-sign comes next.

| | Book 1 · 启蒙 | Book 4 · 高级 |
|---|---|---|
| PDF pages | 138: front 7 · units 13, 15, 14, 16, 15, 15, 16, 17 · back 10 | 154: front 5 · units 15, 16, 17, 17, 18, 18, 18, 18 · back 12 |
| Mid-unit pages over 60 mm at the foot | none (was p117, 60.5 mm) | none (was p81, 109 mm) |
| Mid-unit pages 30–60 mm (box tree), each before a block or item that cannot break | 11: p16 48.7, p26 44.7, p27 33.4, p43 49.2, p62 30.3, p64 43.4, p73 37.6, p103 52.2, p113 45.6, p119 41.7, p125 46.1 | 7: p27 32.4, p37 31.8, p67 30.9, p99 41.9, p113 33.4, p118 33.6, p121 32.9 |
| Unit last pages | all at least 65 % full | all at least 63 % full |
| White bands of 16 mm or more inside a unit page (ink, 40 dpi) | none | none |
| Slots resized | openers U3, U4, U6 (2551 × 1122 px); insets `b1_u01_activity`, `b1_u03_activity`, `b1_u04_culture`, `b1_u04_ext_reading`, `b1_u05_culture_panda`, `b1_u07_activity`, `b1_u07_culture`, `b1_u08_culture` (1039 × 780 px) | opener U1 (2551 × 1039 px); insets `b4_u02_culture`, `b4_u02_ext_reading`, `b4_u03_culture`, `b4_u07_culture` (1039 × 780 px) |
| Manifest ids placed | 141 of 141 (4 dropped in run 4, not printed; 0 PNGs yet) | 34 of 34 (0 PNGs yet) |
| Kaiti scan / doubled brackets / text over a picture / inline boxes over text / overflow | 0 / 0 / 0 / 0 of 28 / none | 0 / 0 / 0 / 0 of 5 / none |
| Ruby word spaces | widest 1.11 mm, 0 over 1.5 mm (was 2.32 mm, 3 over) | no ruby |
| HTML | byte-identical: `--html-only` against the full render | same |

## Status (20 Dec 2026, layout round 3, fix round 4)

Layout review 4 (2 L-A, 11 L-B, 9 L-C) was answered in the engine (DESIGN_SYSTEM §0d): one bracket pair around a choose blank (and a render check that fails on （（ or ））); two new Book 4 拓展阅读 pictures at the scene size (`b4_u06_ext_reading`, `b4_u08_ext_reading`; manifest, `prompts.csv` and PROMPT_PACKAGE updated), so every 拓展阅读 has one; before an item that cannot break is pushed, narrow items above it pair again and a picture-card strip is set smaller (18 mm floor), each kept only if the item comes up; odd last review prompts span both columns; separator dots stay with the word before them; appendix tables keep their first and last two rows together; placeholder ids break only at underscores; no running head over the book review's and the appendix's own titles; a pushed 拓展写作 task first takes back an enlarged inset on its page. Notes against every finding: `/home/user/run3/design/layout_fixes4.md`. The next independent review comes next.

| | Book 1 · 启蒙 | Book 4 · 高级 |
|---|---|---|
| PDF pages | 143: front 7 · units 14, 16, 15, 15, 16, 16, 16, 18 · back 10 | 150: front 5 · units 15, 16, 16, 17, 17, 17, 17, 18 · back 12 |
| Pages of bare grid | none | none |
| White bands of 16 mm or more inside a page (ink) | none | none |
| Mid-unit pages over 30 mm at the foot (box tree) | p28 36.6 (mid-练习: the 9-pair 连一连 does not fit even with items 2 and 3 paired); p82 40.1, p98 56.0 (the 拓展写作 task opens the unit's last page); p27 44.7, p80 32.1, p117 45.6, p129 31.5 (a block or section opens the next page) | p137 32.5 (the U8 拓展写作 task opens the unit's last page); p37 31.8, p66 31.6 (a block or section opens the next page) |
| Slots resized | openers U3, U4, U6 (2551 × 1122 px); insets `b1_u04_culture`, `b1_u05_ext_reading`, `b1_u06_ext_reading` (1039 × 780 px); card strips U5, U6, U8 item 1 (20.5, 18.1, 20.5 mm; art unchanged) | opener U1 (2551 × 1039 px); insets `b4_u02_ext_reading`, `b4_u07_ext_reading` (1039 × 780 px); new scene-size `b4_u06_ext_reading`, `b4_u08_ext_reading` |
| Manifest ids placed | 113 of 113 (0 PNGs yet) | 34 of 34 (0 PNGs yet) |
| Kaiti scan / doubled brackets / inline boxes over text / overflow | 0 / 0 / 0 of 49 / none | 0 / 0 / 0 of 32 / none |
| HTML | byte-identical: `--html-only` twice, and against the full render | same |

## Status (20 Dec 2026, layout round 3, fix round 3)

Layout review 3 (1 L-A, 19 L-B, 6 L-C) was answered in the engine (DESIGN_SYSTEM §0c): the unit-end 拓展写作 task, frame and first rows are one keep unit and the grid's total rows are capped wherever they lie, so no page of bare grid remains; hidden slack is counted (foot plus justification), with levers first (grids by whole rows, drawing boxes, insets one size up) and justification capped at 8 mm (Book 1) / 6 mm (Book 4) a gap; Book 1 culture glossaries of 8+ entries in three columns and 连一连 rows at 6.2 mm; a full-width 连一连 that does not fit tries half width beside the item before it; a 连一连 whose meanings would wrap in a half column goes full width; cut openers and enlarged insets labelled with their real slot (and recorded in the manifests and prompt packages); a tick-box icon for 这一课我会; ▍block（续） on back-matter pages; the closing line under Book 1 grids too. Notes against every finding: `/home/user/run3/design/layout_fixes3.md`. The next independent review comes next.

| | Book 1 · 启蒙 | Book 4 · 高级 |
|---|---|---|
| PDF pages | 143: front 7 · units 14, 16, 15, 15, 16, 16, 16, 18 · back 10 | 150: front 5 · units 15, 16, 16, 17, 17, 17, 17, 18 · back 12 |
| Pages of bare grid | none | none |
| White bands of 16 mm or more inside a page (ink) | none | none |
| Mid-unit pages over 30 mm at the foot (box tree) | 6: p27, 28, 74, 90 (40–45 mm), p117, 123 (31–32 mm), each before an item or block that cannot break and does not fit | 3: p37, 66 (32 mm), p137 (66 mm: the U8 writing task with its first rows, 75 mm, does not fit) |
| Slots resized | openers U2, U3, U6 (2551 × 1122 px); insets `b1_u04_activity`, `b1_u05_activity`, `b1_u05_culture_panda` (1039 × 780 px) | opener U1 (2551 × 1039 px); insets `b4_u02_ext_reading`, `b4_u07_ext_reading` (1039 × 780 px) |
| Kaiti scan / inline boxes over text / overflow | 0 / 0 of 49 / none | 0 / 0 of 32 / none |
| HTML | byte-identical: `--html-only` twice, and against `--from-plan` | same |

## Status (20 Dec 2026, layout round 3, fix round 2)

The independent re-review (layout review 2: 20 L-A, 38 L-B, 7 L-C) was answered in the engine: inline answer boxes no longer drawn over the text, 连一连 and table rows never split, a compact opener review band, ruby spaces spread over the words, three-character last lines, grids on one right edge, trace rows at the card foot with cards grown instead of gaps, the tags and the key-character anchor in the front-matter key (DESIGN_SYSTEM §0b). Notes against every finding: `/home/user/run3/design/layout_fixes2.md`. The next independent review comes next.

| | Book 1 · 启蒙 | Book 4 · 高级 |
|---|---|---|
| PDF pages | 145: front 7 · units 14, 16, 15, 17, 16, 16, 16, 18 · back 10 | 150: front 5 · units 15, 16, 16, 17, 17, 17, 17, 18 · back 12 |
| Page fill (unit pages, box tree / ink) | mean blank at the foot 15.2 / 16.3 mm; one mid-unit page over 30 mm (p59, 42–46 mm: an unbreakable 连一连 that does not fit); four unit last pages 63–80 % full; none mid-unit over 60 mm | 11.1 / 12.8 mm; one mid-unit page over 30 mm (p77, 39–44 mm, same cause); three unit last pages 66–83 % full |
| Inline answer boxes over text / Kaiti scan / overflow | 0 of 49 / 0 outside Kai or headings / none | 0 of 32 / 0 / none |
| Ruby word spaces (HTML) | widest 2.32 mm; 6 over 1.5 mm (was 4.64 mm, 666) | no ruby |
| Card heights | 58.6–78 mm a block, grown up to 82 mm on a page | 41.3–65.5 mm, grown up to 69.7 mm |
| HTML | byte-identical: `--html-only` twice, and against the full render | same |

## Status (20 Dec 2026, layout round 3, before review 2)

John's layout notes and the publication-layout review (`LAYOUT_REVIEWER.md`; review 1, 143 findings) were answered in the engine: one item head, one numbering style per level, no generated titles or cross-reference chips, one card anatomy per book with one height per block, no frames on multi-page sections and closed edges on long boxes, per-word ruby, larger Chinese inside English, continued labels in the running head, and the fill planner (DESIGN_SYSTEM §0a, §4.2). The engineer's notes against every finding are in `/home/user/run3/design/layout_fixes1.md`; the independent re-review comes next.

| | Book 1 · 启蒙 | Book 4 · 高级 |
|---|---|---|
| PDF pages | 145: front 7 · units 14, 16, 15, 15, 16, 17, 17, 18 · back 10 | 151: front 5 · units 16, 16, 16, 17, 17, 17, 17, 18 · back 12 |
| Page fill (unit pages) | mean blank at the foot 12.8 mm; 2 pages 30–42 mm short; none over 60 mm | 11.7 mm; 2 pages 30–46 mm short; none over 60 mm |
| Kaiti scan / headings at a page foot / overflow | 0 outside Kai or headings / none / none | 0 / none / none |
| Card heights (one a block) | 58.6–78 mm | 41.3–65.5 mm |
| HTML | byte-identical: `--html-only` twice, and `--html-only` against the full render | same |

## Status before layout round 3 (20 Dec 2026, design round 2 after the independent review)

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

**Writing table V3 (29 Dec 2026, B1U4 first).** A unit with a `unit_test` block is laid out for the new table (`is_v3`): one bar for every second-level heading (`subhead`: 必写字, 会认字, 拓展字, the groups of exercises, 说一说, the parts of 拓展); the write cards; the recognise characters three to a row, each with its rainbow strokes (`read_only_panel`); the 拓展字 as one strip inside 拓展, between the radical corner and the reading (`choice_panel`); a 不看书写 line on writing tasks (`must_line`); the 选做 swap inside the take-home table (`choice_line`); no skill tags (`pill` returns nothing); and 闯关小挑战 on two pages of its own (`b_test`), the first on a right-hand page. Unit 4's pages were set by hand: its whole plan is in `book1/plan_seeds.json`, so check where 闯关小挑战 starts when the plan or the content changes. `--units N` now measures only the units it proofs.
