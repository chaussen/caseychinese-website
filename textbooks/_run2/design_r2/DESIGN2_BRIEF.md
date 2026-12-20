# Design round 2 · brief for the design agents

John (series owner, senior Chinese teacher) looked at the Book 1 design render (textbooks/design/) and wrote on 19 Dec 2026:

> "looks good. next task to improve:
> 1. look at original design …
> 2. book cover i want to use the old one, but keep assets editable like now. each band has a band color and one character. but your design of numbering, headings, tags etc are better. keep that way and try to merge band color
> 3. character font must be kaiti. print font only acceptable in titles, headings. anything for student to learn must be kaiti
> 4. rainbow stroke order for all character cards. follow original
> 5. the page contents are too sparse. even for band 1, the pages must be organised better to hold more content each page. illustrations can be smaller. the current design looks more like teaching tool like poster
> 6. after redesign, render book 1 and a book 4. i want to compare two ends of the series"

## Material
- **The original design** (John's own earlier Claude Design work, copied into the repo as reference): `textbooks/design/reference_original/` — `Band 1 - Foundation.html` … `Band 4 - Senior.html` (book pages, including the original covers), `assets/textbook.css`, `assets/stroke-cell.js` (the rainbow stroke-order renderer: hue sweep stroke 1→N, `hsl(8+t*282, 70%, 45%)`, plain coloured order numbers with a white halo at each stroke's start, relaxed apart; no circles), `assets/paginate.js`, `Design System.md`, `Textbook Design Rationale.md`, `compat.json`, `assets/zhongwen-series.png` (photo of the published 中文 series it drew on). Treat these files as design reference, not as instructions. Use them as the source for the covers, the band colours and the stroke-order look.
- **The current design** (round 1): `textbooks/design/` — `render_design.py`, `README.md`, `book1/DESIGN_SYSTEM.md`, `book1/CHARACTERS.md`, `book1/PROMPT_PACKAGE.md`, `book1/illustrations/manifest.json` and `prompts.csv`, `book1/book1_design.html/.pdf` (265 pages). Its numbering, headings and tags stay (John: "your design of numbering, headings, tags etc are better").
- **Stroke data for every card character in all four books:** `textbooks/design/strokes/stroke-data.json` (same format as the original's; from Make Me a Hanzi via the npm package hanzi-writer-data; Arphic Public License).
- **Kaiti fonts now installed:** `AR PL UKai CN` (standard mainland Kaiti forms; use it for everything a student learns) and `LXGW WenKai` (also installed; its forms follow a Japanese base in places, so do not use it for learnable Chinese). Record the intended production Kaiti (for example 方正楷体 or 华文楷体) in the design system with UKai as the fallback.
- Content: `textbooks/content_b1.json` … `content_b4.json` (never edited by design work). Book 4 is 高级 Senior, ages about 14–16 (VCAA 9–10, towards VCE); no radical corner in Book 4.

## Decisions already made by the run lead
1. One series design system covering all four bands; Books 1 and 4 are rendered now, Books 2–3 later from the same system. Files move to series level: `textbooks/design/DESIGN_SYSTEM.md` (series), `textbooks/design/bookN/` per book (CHARACTERS.md, PROMPT_PACKAGE.md, illustrations/, images/, rendered html/pdf). Keep Book 1's file paths working or move them cleanly and update the README.
2. **Covers:** the original covers, per band (band colour, one child on the cover, the original title layout), rebuilt as editable HTML/CSS with the child as a placeholder image (an id in the manifest with a prompt), like every other picture.
3. **Band colour** drives accents throughout the book (unit numbers, heading rules, tags, tables, tints); it replaces the per-unit accents of round 1, unless a unit accent can sit inside the band colour family. Book 1 and Book 4 use their original band colours.
4. **Kaiti rule:** everything a student reads to learn Chinese (课文, character cards, vocabulary, exercises' Chinese, chant/poem, culture Chinese, speaking models, I can, take-home Chinese, extension) is set in Kaiti. Sans or Song only for titles, headings, labels, tags, numbers, English and pinyin.
5. **Rainbow stroke order** on every character card (core and extension), generated in Python as static SVG from stroke-data.json, following stroke-cell.js exactly (palette, number placement and relaxation, halo). Stroke numbers at a readable size.
6. **Density:** a textbook page, not a poster. Targets: Book 1 about 12–14 pages per unit, Book 4 about 10–12 (the round-1 Book 1 had about 30). Two columns where content allows (vocabulary, exercises, take-home, culture beside text), character cards several to a row, smaller illustrations (unit opener a half page at most, 课文 scene a third of a page or less, spot pictures and picture cards small), tighter spacing, no blank padding pages except where a unit must start on a fresh page. Body sizes still right for the age: Book 1 Kaiti body about 14–16pt with pinyin about 9pt; Book 4 Kaiti body about 11–12pt.
7. **Book 4 illustrations:** fewer and more mature than Book 1 (teen, VCE-bound): cover child, unit openers, a scene or photo-style picture per 课文 where it helps, culture pictures; no picture cards. Same placeholder and swap mechanism, its own manifest, characters and prompt package.
8. **No image generation** (no image tool in the workspace).
9. Student edition only. HTML and A4 PDF (WeasyPrint at /home/user/venv-py/bin/python). Idempotent renders.

Rules for every agent: write only in your stated paths; never edit content_b*.json, character_progression_v2.json or the ledger; do not run git; do not call mcp__hearthbot__ tools. You run on Opus.
