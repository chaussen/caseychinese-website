# CFCS 中文课本 · Series Design System v2.7 (Books 1–4)

Art director, design round 2, 19 Dec 2026; layout round 3 (§0a), 20 Dec 2026; layout round 3 fix round 2 (§0b, after layout review 2), 20 Dec 2026; fix round 3 (§0c, after layout review 3), 20 Dec 2026; fix round 4 (§0d, after layout review 4), 20 Dec 2026; run 4 layout pass on the upgraded content (§0e), 21 Dec 2026; run 6 layout pass after the language review (§0f), 22 Dec 2026; run 6 fix round 2 after layout review r6 (§0g), 22 Dec 2026. One system for all four books. Books 1 and 4 are rendered from it now; Books 2 and 3 later, from the same rules. It replaces `book1/DESIGN_SYSTEM.md` (round 1), whose rules that still hold are carried into this file.

Sources: John's round-2 notes (19 Dec 2026, in `/home/user/run3/design/DESIGN2_BRIEF.md`), the original design in `reference_original/` (covers, band colours, `assets/stroke-cell.js`), and the round-1 design (numbering, headings, tags, illustration rules).

---

## 0h. Round 10 (28 Dec 2026): readings, radical names, 认一认 cards, the kai font

John's rulings of 28 Dec 2026, and how the page carries them.

| Ruling | On the page |
|---|---|
| Books 1–2: a reading on every occurrence of a character not taught by that unit | Running text: a line with authored pinyin keeps its word ruby; a line without carries a reading over each untaught character only, and its taught characters keep an empty pinyin row, so the line spacing never jumps. Tiles and chips: pinyin under the word, on the whole set. Headings, labels, tabs: pinyin after the Chinese at 7.5–9 pt. Skill tags and the 拓展 mark: pinyin over the characters inside the tag. Chinese quoted in English: pinyin after it on the line. Running heads: pinyin after the Chinese. Contents page and unit titles: a pinyin line. |
| Notes in English only (Books 1–2) | 字源 / 记一记 print as **Where it comes from** / **Memory tip** with `etymology.en`; the radical corner prints `explain_en`. Books 3–4 keep both languages. |
| Radicals are named, never read | `../radical_names.json`: 亻 单人旁 dānrénpáng standing person, by position on the card (和 口字旁, 台 口字底). The glyph sits in an element with `data-part="1"`. |
| 认一认 | One card a character (`recognise_cards`): reading, character, then a word with its pinyin and English. At most eight a row; 11–16 cards make two rows, the second at most one card short. |
| Review | `recognise_chars` in their own dashed row, without readings: "Read each one. Not sure? Look it up at the back." |
| Kai font | LXGW WenKai (§3.2). |

Second pass (28 Dec 2026), exercise pages of Books 1–2:

| Matter | On the page |
|---|---|
| Every field prints | Each item prints every student-facing field it has, with its pinyin; the word stands under each picture card. `item_fields_check.py` reads it back. |
| 画一画 | Numbered directions, then a row of words to use, then an EMPTY box at least 60 mm high; sentences to finish stand under it. Lines numbered ① in the content get a part of the box each. |
| 排一排 with whole sentences | One a line with a box for its number; lines that carry letters keep them, with a row of boxes for the order. Eight or more cards get a number box each. |
| Notes and cards | The greeting flush left, the text indented, the writer's name at the right. |
| Blanks | One kind an item: boxes only when every answer is one character. Four or more ＿ make a longer line. |
| Pictures | Up to eight picture cards in one row (20 mm floor); blank paper above and below the drawing of a wide exercise picture is not printed. |
| Character cards | Four to a page: padding 1.7 mm, tighter lines (§7.2). |
| Unit 1 opener | No review yet, so its key sentences stand one under the other at 20 pt. |

Pinyin is never set below 7.5 pt. `ruby_layout()` now takes the kai font's real width for “ ” ‘ ’ · and the space (.35 em; it took 1 em, so readings beside a quotation mark could touch).

## 0. What changed from round 1, and why

| John's point (19 Dec 2026) | Round 1 | Round 2 |
|---|---|---|
| 1. Look at the original design | Not used | The original is the source for the covers (§6), the band colours (§2), the character card and its rainbow stroke cell (§7), the extension's ink frame and the take-home track bars (§8). |
| 2. Old cover, editable; one band colour and one character per band; keep round-1 numbering, headings and tags, merged with the band colour | Full-bleed illustrated cover, cfcs-red title; a different accent per unit; skill pills in fixed teal and brown, 拓展 in purple | The original cover rebuilt in HTML/CSS per band (gradient in the band colour, school name, pigment mark 朱/青/靛/黛, big title 启蒙/初级/中级/高级, years bar), with **one child** in an arch-topped picture window as a placeholder image (§6). One band colour runs the whole book: unit numbers, header tabs and rules, exercise numbers, pills, tints, folios (§2, §5). Round-1 numbering, header tabs, tag shapes and running heads are kept as they were, recoloured. Per-unit accents are dropped. |
| 3. Kaiti for everything a student learns; print fonts only for titles and headings | Kai only in some blocks; proofs fell back to Hei (WenQuanYi) because no Kai was installed | Every learnable Chinese string is set in Kaiti (since 28 Dec 2026 LXGW WenKai, §3.2). Song/Hei only for the cover title, unit titles, block-header tabs, section titles, table headers and labels (§3). |
| 4. Rainbow stroke order on all character cards, as in the original | Empty numbered boxes ("to come") | Every core and extension card carries the original rainbow stroke cell, generated as static SVG in Python from `strokes/stroke-data.json`, exactly as `stroke-cell.js` draws it (§7). |
| 5. Pages too sparse, poster-like; organise for more content, smaller pictures | One column, 20 pt body, cards 2.5 pages, exercises 8+ pages, forced verso openers with blank pages; about 30 pages a unit, 265 in the book | Two-column grid, cards two to a row with the rainbow cell (Book 4 trace boxes under the cell), vocabulary in two or three columns, exercises paired in two columns, culture text beside its picture, take-home as one compact table; smaller picture classes (opener ≤ 120 mm high, 课文 scene one column); no blank padding pages. Measured: Book 1 15–20 pages a unit, Book 4 15–18 (§10 gives the numbers and why the first targets of 12–14 and 10–12 are not met). |
| 6. Render Book 1 and Book 4 to compare the two ends | — | Sizes, card grids, picture classes and page targets are specified for both ends (§3.3, §8, §9, §10). |

---

## 0a. Layout round 3 (20 Dec 2026): what changed, and why

John looked at the round-2 render and wrote that the layout looked like "poor html page printing": large blank page bottoms, 拓展 boxes cut open at page breaks, character cards that "take whole page" and feel "disconnected", item numbers sometimes alone and sometimes on a line with a title, a red 听一听 nobody asked for, a "see question 2" chip nobody understood. A publication-layout reviewer (`LAYOUT_REVIEWER.md`, review 1: 143 findings, systemic causes S1–S12) confirmed and extended the list. This round changes the engine, not the content; this file now says what the render does.

| Cause (review 1) | Round 2 | Round 3 (the render now) |
|---|---|---|
| S1 whole-block keeps leave page bottoms blank | Headers kept with 24–70 mm; recite, culture, card rows, exercise pairs pushed whole | A header keeps only its first breakable unit; boxes over 120 mm may break; a **fill planner** (§4.2) lays each unit out, finds every page that ends more than 30 mm short and makes the smallest in-order change that fills it; the unit's last page is filled with its 拓展写作 grid. The render measures and prints the blank at the foot of every page. |
| S2 card anatomies and heights vary | Two cards a row, five variants chosen per card, 82–121 mm | One anatomy per book, one card a row across the full width, **one height for every card of a block**, chosen so that a page of cards holds a whole number of rows and ends within 30 mm of the foot (§7.2). |
| S3 frames on multi-page sections | 拓展 one 1.5 pt ink frame over 2–3 pages; tints run off the page foot | No frame on 拓展: the ink section bar opens it and the running head marks every later page. Boxes under 120 mm never break; longer ones close at the foot and reopen with their own edge (`box-decoration-break: clone`). I-can and 读后 are unframed lists. |
| S4 Speaking + I-can grid | Two columns, I-can starting beside an empty column | Side by side only when both fit a column within 30 mm of each other; otherwise stacked full width, in content order. |
| S5 exercise flow | Column flow mixed with pairs | Rows in reading order: two narrow items side by side (heights within 30 mm, measured), otherwise one item full width. |
| S6 generated titles | `KIND_LABEL` printed 听一听, 说一说 / 读一读 … on some items | No item titles at all (all-or-none rule, §5.3). |
| S7 item head | Number alone on a line, pill at the far margin | Number circle and instruction on one line, hanging indent, tag after the number (§5.3). |
| S8 cross-reference chips | ← 第2题, ← 3 | None printed. |
| S9 per-character ruby | Each character as wide as its pinyin (中 国人) | One ruby per word, natural character spacing, pinyin condensed or overhanging first, space only at word boundaries (§3.3). |
| S10 tags | Three weights, two ends of the head, "Stream L" | 听说 and 读写 one outlined shape; 拓展 a dashed, unfilled ink mark; no jargon. |
| S11 Chinese inside English | At the English size | One step larger: Book 1 at least 10 pt, Book 4 at least 9 pt. |
| S12 near-empty unit ends | The end of the 拓展 panel alone | The 拓展写作 grid fills the last page. |
| Continued pages (L15) | Anonymous | The inside corner of the running head names the block: ▍写一写 · 认一认（续） Write It · Know It by Sight, continued. |

## 0b. Layout round 3, fix round 2 (20 Dec 2026): what changed after layout review 2

The independent re-review (`/home/user/run3/design/layout_review2.md`: 20 L-A, 38 L-B, 7 L-C) confirmed the round's fixes and found three faults any reader sees and a list a typesetter would fix. All changes are in the engine; the engineer's notes against every finding are in `/home/user/run3/design/layout_fixes2.md`.

| Finding (review 2) | Before | Now |
|---|---|---|
| A1 inline answer boxes over the text | The box wrapper inherited the paragraph's hanging `text-indent`, so the 田字格/方格 was drawn one indent to the left, over the character before it | Wrapper and boxes reset `text-indent`; .6 mm clear each side. The render checks every inline answer box against the text before it and prints the count (must be 0). |
| A2 连一连 split over a page turn | A match could break between rows (the planner asked for it) | A match never breaks; at full width it spans the measure, the meanings starting at the right column; rows .9 mm tighter. |
| A3 review 诵读 table row split | Rows could split | Appendix/back-review index rows never split; the last row keeps the one before it. |
| B1 short pages | Planner aimed at 30 mm by the box tree | It aims at 26 mm (the ink measure finds pages 1–3 mm shorter); a drawing box may shrink from 45 to 35 mm; the 拓展阅读 picture may float beside its second paragraph; the opener picture may be cut (§4.2 step 0); the recite panel may break between its parts. |
| B2 opener reviews broke, label alone, stretched tint | One tinted box holding words, prompts and task | A compact **review band** (§8): one tinted panel (characters to read, the cumulative words as compact tiles, the picture) that never breaks; then the 听说 prompts and the 读写 task unframed, the 听说 label kept with its first row. |
| B3 lone 这一课我会 statement | The closing line kept only the last row | The closing line keeps the last row, and a last row of one statement keeps the row before it. |
| B4 keeps | Options at a page foot, sentences overleaf; a vocabulary row alone overleaf | An item that may break keeps its shared options and one sub-item with its head; vocabulary is a grid of rows (no CSS columns) whose last row keeps the one before it. |
| B5 solo 连一连 at 55 % | Narrow table at full width | Spans the measure (A2). |
| B6 ruby word gaps (up to 4.6 mm; 339 over 2 mm) | Space only at the boundary | Condense, overhang, off-centre pinyin (≤ 1.2 mm), then space spread over both words' character gaps (§3.3). Book 1 now (HTML): 646 boundaries carry space, 65 over 1 mm, 6 over 1.5 mm, widest 2.32 mm (was 3,716 / 1,370 / 666 / 4.64 mm); the six are runs of one-character words whose pinyin is nearly twice their width (书上找, 门框上). |
| B7 short last lines, split words | Breaks anywhere between words; plain Kai anywhere between characters | The last line of learner Chinese keeps at least three characters; a quoted or bracketed phrase of up to four characters never breaks; in plain Kai the book's own words never split; a true/false item whose statements would wrap in a half column takes the full width. |
| B8 grid edges, lone boxes | Grids from the sub-item indent; rows filled then a remainder | Every answer grid starts at the item body's indent, so grids in a column end on one right edge; a count that needs two rows is set in equal rows. |
| B9 card slack | Slack below the trace row; justification gaps between cards | The trace row sits at the card's foot (Book 4: under the stroke-cell column), slack between text and trace; the planner grows the cards of a page equally instead of adding gaps between them. |
| B10 tags and star unexplained | Key explained only 拓展 | The front-matter key adds 听说, 读写 (with the pill graphics), the key-character anchor and the must-know star. The anchor card now carries an anchor mark, not a star. |
| B11 nested speech box | The sample-speech bubble could break | Never breaks. |
| B12 back-review picture | Floated across the review header | Inside the review box. |
| L-C | Unit-end grid grew to a whole page; take-home head wrapped | A writing grid lying wholly on the unit's last page grows to at most 10 rows (Book 1) / 14 (Book 4); the 读写 head reads "Read & Write · if asked, or for more". |

## 0c. Layout round 3, fix round 3 (20 Dec 2026): what changed after layout review 3

Layout review 3 (`/home/user/run3/design/layout_review3.md`: 1 L-A, 19 L-B, 6 L-C) confirmed every fix of §0b and found one new fault any reader sees (two pages of bare 田字格 at the end of Book 1 Unit 4) and one larger cause behind most L-B findings (white moved into one mid-page gap). The engineer's notes against every finding: `/home/user/run3/design/layout_fixes3.md`.

| Finding (review 3) | Before | Now |
|---|---|---|
| A1 / B1 unit-end grid over whole pages; task separated from its grid | Rows added to fill the unit's last page even when the grid ran over from the page before | The 拓展写作 task, its frame and the first grid rows (Book 1 2, Book 4 3) are one keep unit, so the grid always starts under its task. The grid's **total** rows (`u{n}-wrows`) are capped (Book 1 10, Book 4 14) wherever they lie, and rows are added only on the page where that unit ends, only as many as fit: growth never starts a page (§4.2 step 7). |
| B2 hidden slack (20–31 mm in one gap) | Justification up to 24 mm after a block, 14 mm after a row | Slack is counted as foot **plus** justification. Levers first (§4.2 step 5): writing grids by whole rows (an answer grid one row more for each sentence), drawing boxes, then an inset picture one size up (to the scene size, 88 × 66 mm). Then justification at most **8 mm** (Book 1) / **6 mm** (Book 4) a gap, spread over every block, row and item gap that ends on the page; the rest stays at the foot and the render names every page whose total white is over 30 mm. |
| B3 unfitted 连一连 (B1 p59, B4 p77) | The match was pushed whole | Book 1 culture glossaries of 8 or more entries go in three columns; Book 1 match rows 7.0 → 6.2 mm. A full-width 连一连 that does not fit tries half width beside the item before it (fitted left column, 12 mm gap) before it is pushed (§4.2 step 2). |
| B4 cut openers kept the uncut size | Placeholder said 2551 × 1417 / 1276 | The placeholder gives the printed slot ("slot 2551 × 1122 px · cropped from 2551 × 1417: keep figures in the central band"); `object-position: 50% 50%`; the manifests record `slot_mm`, `slot_px`, `slot_note` for every slot the planner changed (cut openers, insets one size up), the render checks them, and both prompt packages tell John to keep every opener's figures inside the central band. |
| B5 ☆ meant two things | Star for 这一课我会 and for must-know words | 这一课我会 has a **tick-box** icon (tab and key row); the star means must-know only. |
| B6 half-column 连一连 with wrapping meanings | Paired at half width | A match whose meanings would wrap in a half column goes full width (one line each). |
| B7 back-matter continued pages | No marker | ▍block（续） in the running head of every back-review page a block runs onto (§4.2b). |
| L-C Book 1 grids lack the closing line | Book 4 only | Both books print 写不完的，写在练习本上。 Finish in your exercise book if you need more room. under the unit-end grid (in Book 1 as an English note with the Chinese quoted in Kai, like Book 1's other notes; it is a direction, not text to read aloud, so it has no ruby). |

## 0d. Layout round 3, fix round 4 (20 Dec 2026): what changed after layout review 4

Layout review 4 (`/home/user/run3/design/layout_review4.md`: 2 L-A, 11 L-B, 9 L-C) confirmed every fix of §0c. The engineer's notes against every finding: `/home/user/run3/design/layout_fixes4.md`.

| Finding (review 4) | Before | Now |
|---|---|---|
| A2 doubled brackets （（　）） (B4 U8 item 8) | A choose stem that already wrote （＿＿） got the paren blank's own pair too | A paren blank that sits inside the stem's own （ ） or ( ) takes their place, so one pair prints. The render fails (exit 1, CHECK FAILS) on any （（ or ）） in the printed text. |
| A1 B4 p137 67.5 mm (the U8 writing task cannot start) | U6 and U8 拓展阅读 had no picture | Two new pictures, `b4_u06_ext_reading` and `b4_u08_ext_reading`, at the scene size (88 × 66 mm, 1039 × 780 px), floated beside the reading like the other 拓展阅读 pictures; every 拓展阅读 in Book 4 now has one. B4 p137 now ends 32.5 mm short (the task's keep unit still does not fit; for John). |
| B1 an unbreakable item pushed while two narrow items above it stand one under the other (B1 p28) | Items set apart by an earlier pass stayed apart | Before such an item is pushed, the planner pairs the two narrow items above it again (§4.2 step 2), and keeps the pair only if the pushed item then comes up. On B1 p28 it does not (the 连一连 needs about 80 mm, 66 mm are free once paired), so p28 keeps its layout. |
| B2 picture-card strips at full size while the next item is pushed (B1 pp. 74, 90, 123) | 26 mm cards, six to a row | Before such an item is pushed, a picture-card strip on the page is set smaller, by just enough (26 mm down to an 18 mm floor), its rows balanced (5 + 4, 5 + 5, or one row of 9) with 1.5 mm gaps (1 mm when only that keeps one row above the floor), and kept only if the item comes up (§4.2 step 2). The art and its pixel size do not change. Now: B1 U5, U6, U8 item 1. |
| B3 odd count of review prompts | The last prompt alone in the left column | The last prompt of an odd count spans both columns (opener reviews and the book review). Numbered 读后 lists keep their order and are exempt. |
| B4 separator dot at a line start | 他 · 她 · 我 · / · 您 | The 间隔号 of an option list binds to the word before it (no-break space before ·), so a line breaks after the dot, never before it. |
| B5 appendix table row alone on the book's last page | 7 + 1 | Appendix tables keep their first two and their last two rows together. |
| L-C icon placeholder ids broken mid-word | `b1_u05_ex / 02_icon_ca / t` | Placeholder ids break only after an underscore, and are set small enough that their longest part fits a narrow slot. |
| L-C running head over the book review's title | 第四册 复习 twice on B4 p139 | The first page of the book review and of the appendix carries no running head (as on unit openers). |
| L-C 认一认 strip order | Leads the block in B1 U4 and U7 | Tried: the strip never above the first card. It left B1 p101 61 mm short (L-A), so the strip may still come up before the first card where it fills the opener run-on page (now only B1 U7). Advisory. |
| New: the 拓展写作 keep unit pushed to the unit's last page | No lever | An inset on that page set one size up goes back to its own size when that brings the task up (tried, and set one size up again if not); then the extension cards take their own tallest height (§4.2 step 3). |

## 0e. Run 4 (21 Dec 2026): the layout pass on the upgraded content

The exercises of Books 1 and 4 were rewritten against the VCAA documents (run 4) with new task forms. The engine was signed on the old content; this pass makes the new content meet the same contract (`LAYOUT_REVIEWER.md`). The engineer's notes, with before and after figures: `/home/user/run4/layout_fixes_r4.md`.

| Issue (run 4 render before this pass) | Before | Now |
|---|---|---|
| B4 p81 109 mm short (L-A), p98 52 mm: a read_answer with a text panel and English questions pushed whole | Only Chinese sub-items counted as parts, so an item whose questions are all English (`questions_en`) never broke | English questions and labelled text panels count as parts (`n_parts()`): such an item breaks between panels or between questions, keeping its head with its first panel; a panel never breaks (§4.2a). B4 p81 and p98 now fill. |
| Text panels (`passages`) | Could break, label in accent with a synthesised bold | A panel never breaks (`break-inside: avoid`); its label is Kai in deep, no bold (L11, L17). A card-size picture of such an item (B1 U6 item 8, the cola on the menu) stands at the right inside the panel whose text holds its pinyin word, not alone above the panels. |
| English answer lines (`questions_en`, `answer_lang: "en"`) | 0.25 mm lines in the rule colour: they faded in print and read as blank bands (17 mm) to the fill measure | One weight, 0.3 mm in a mid-grey (#ADA69F), 7 mm apart; a question keeps its lines (`break-before: avoid`), and a block of lines never splits. |
| Open listening questions (`listen_answer` without options) | — | Chinese answers: one grid row per answer (read for length only); English answers: two ruled lines; English questions numbered on after the Chinese ones. Unchanged in this pass; checked on the page. |
| `listen_point` rows (B1 U1 item 2, tone rows) | Full width, seven rows of four tone marks in a 25 mm strip with 150 mm of blank beside them; numbered ① ② in the content | A listen_point with pinyin-only rows, or with at most six short tiles (12 characters in all), is a narrow item and pairs with its neighbour (B1 U1 items 2 and 3 now share a row); its rows take the series' sub-item number (1) (2) (L6), in pinyin at 12 pt. A listen_point with a picture-card strip is full width as before. |
| A scene or inset picture in a full-width exercise (B1 U2 item 6, U3 7, U4 4, U7 7 and 12, U8 2) | The picture alone at half width, blank beside it (an L2 column left empty) | The picture stands at the right of the body (`table.exside`, never breaks), the body set to the narrower measure beside it. Where sub-items carry grids or lines, only the first sub-items that reach about the picture's height stand beside it; the rest follow at the full width. The planner may set such an item back to picture-above-body when that fills a short page (`noside-x…`, kept only if everything that ended on the page still does). |
| B4 U1 culture: English under the picture (L-A, text over a picture) | When the planner opened the box with its Chinese text and floated the picture after it, Book 4's two-column English ran under the float (WeasyPrint does not narrow a multi-column box beside a float) | Beside a floated picture the English is one column; every multi-column glossary clears the float (B1 U7 had the same fault). New render check: **text lines over a picture** (every text line against every figure on its page; must be 0). |
| A framed speaking model broken over a page (B4 U6 item 10: 根 alone at the head of p100) | The planner set "may break" on any item with two or more stems, a speaking model included | A speaking model (`.script`) and an ask bubble never break (L4); the planner never splits a speak item. |
| A two-row answer grid split one row a page (B4 p12/13) | Only grids of three or more rows were kept | A grid of two rows never splits. |
| Ruby word spaces (B1: 3 over 1.5 mm, widest 2.32 mm: 门框上, 包装上找) | The space a run of one-character words with wide pinyin needed piled up at one boundary | A boundary that carries much more space than the next passes part of it on: the word between moves towards the heavier side while its pinyin stays where it is (off its word's centre, never past the word's own edge). Widest now 1.11 mm, 0 over 1.5 mm. |
| B1 p117 60.5 mm (L-A; 65 mm by ink): the U8 culture box runs over onto a page whose next item (two pictures, 170 mm) cannot come up | No lever on a page that only holds a box's tail | New lever (§4.2 step 5): a tinted box that runs over from the page before onto the short page may set its inset there one size up, so more of the box comes over (kept only if everything that ended on the short page still ends there). |
| B1 p59 72 mm (L-A, after the reflow): a split writing item whose rest opens the page, then an activity box that cannot come up | — | New lever (§4.2 step 5): the item is kept whole on the short page (`nosplit-x…`) when its first part fits there and the page before has a drawing box or paragraph grid that grows into the space it leaves (kept only if the item then lies on one page). |
| Drawing boxes | 1 pt dashed ring border: on a grown box (up to 105 mm) the faint dashes read as a blank band | 0.9 pt solid ring border, white inside: one visible frame. |
| Dropped pictures (`dropped_run4: true` in the Book 1 manifest) | Reported as "unplaced" | Never printed; the render reports them apart and fails the line if one prints. |

---

## 0f. Run 6 (22 Dec 2026): the layout pass after the run 5 content and the language review

Run 5 raised Book 1 to 18 exercise items a unit and Book 4 to 16–17 (new items, one new Book 1 picture `b1_u02_ex12_colour_family` with a colouring-task layout); run 6 (the language review) changed wording. This pass brings both books back to the contract (`LAYOUT_REVIEWER.md`). The engineer's notes, with before and after figures: `/home/user/run6/layout_fixes_r6.md`.

| Issue (render before this pass) | Before | Now |
|---|---|---|
| Page measure blind to some short pages (B1 p130: 50 mm white by ink, about 0 to the planner) | The fill measure counted an exercise item's box by its whole height because of its top rule; when a split item's rest moved on, WeasyPrint stretched the item's fragment to the page foot and the page read full. A picture placeholder counted only to its last text line. | A box drawn only by its top rule counts only that rule; a picture (`figure`) counts to its full height. The planner and the render's fill report now see such pages, and the levers below fill them. |
| Book 4 U6 cards at 118 mm (over the 75 mm card limit; four pages of cards 86 mm short) | One long card (侨, 89.9 mm of content) set the whole block's height | A card taller than the book's limit (`CARD_LIMIT`: Books 1–2 82 mm, Books 3–4 75 mm) is measured again with its 字源 text and English note flowing on from one text column into the next (`cc-flow`); it keeps the lower height. If it is still taller than its block, it stands at its own height while the rest keep the block's one height, and the planner sets the other cards of the block on its page to the same height (§7.2), so a page's card rows stay equal. U6 is 20 pages (was 22). |
| B1 U8 item 2 (photos, then place tiles beside a map: 170 mm) pushed whole: a page 114 mm short | — | A wide picture above a picture-beside-body row is a part of its own: an item the planner lets break keeps the wide picture with its head and may break before the row (here on a spread, p130/131). |
| B1 U8 item 11 (排一排: five tiles under a 171 × 76 mm picture, then a grid) pushed whole: a page 105 mm short | — | Lever `wside` (§4.2 step 2): an item whose one wide picture stands above short sub-items sets the picture beside them, same aspect: at two-thirds of the measure for choose, fill-blank, true/false and listening items with short stems, at 100 mm wide for a one-row 排一排 (its tiles beside the picture, the answer grid below at the full width). Kept only if the item then comes up onto the short page; tried again only if that page later has more room. B1 U7 item 5 (desks) and U8 item 11 use it. |
| Answer grids on a short page that cannot take a row more for every sub-item (B4 pp. 15, 16, 143, 146) | All or nothing | Lever `growl` (§4.2 step 5): only the last sub-items get one row (or one ruled line) more, as many as fit. |
| A wide 拓展阅读 picture holding the reading back (B1 U8) | The reading's sub-head and picture moved whole and left the page before short | The picture goes after the reading and its 读后 questions (`rpic`), so the reading opens with its text on the page before. In B1 U8 the picture now heads the unit's last page, above the 拓展写作 task on the same subject. |
| 读后 with three or four questions (B1 p87/88, L3) | The last question could stand alone overleaf | Up to four questions (two rows) never split. |
| Picture option chips that do not fit one row (B1 U8 item 3, L18) | 5 + 1 | The gap closes up to 1.5 mm; if they still do not fit, the rows are balanced (3 + 3). |
| A wide exercise picture fitted to its item (171 × 76 mm) or set beside its sub-items | Labelled with its class size | The placeholder and the manifest (`slot_mm`, `slot_px`, `slot_note`) give the printed size ("printed smaller", same aspect). |
| The opener-picture cut for a review that runs over | Taken back whenever the review still ran over | Kept when the opener page then ends within the 30 mm rule. |
| `noside` (exercise picture back above its body) | Kept whenever the items that ended on the page still did | Also only if the page then ends less than 60 mm short (a picture above its body leaves blank beside it, L2). |

## 0g. Run 6 fix round 2 (22 Dec 2026): what changed after layout review r6

Layout review r6 listed 20 findings outside the run-lead rule, from four causes. Each is fixed once, in the engine. Notes: `/home/user/run6/layout_fixes_r6b.md`.

| Cause (review r6) | Before | Now |
|---|---|---|
| Book 1 card text on the trace row (她, 几, 头, 菜, 包, 岁; L12/L13) | `measure()` laid the cards out without the Kai wrap of Chinese inside English, so a note with 包子 or 頭 in it measured about 1.5 mm short of its print, and the 1.5 mm kept above the trace row was used up. A larger Kai run also opened its English line. | The measure lays every element out as printed (the Kai wrap included); a Kai run inside English keeps its line's leading (`.hzi` line-height 1); card heights round up. The English note sits .3 mm under its Chinese (was .6 mm). Every card's last line box ends at least 1.5 mm above its trace row (render check: `cardgap.py`). |
| Book 4 字源 pushed whole into column 2 (娱, 绸, 适, 简; L12) | The columns balanced with 字源 unbreakable, and four cards put it at the top of column 2 under nothing | `measure()` finds any card whose 字源/记一记 block does not start under the head; that card lets 字源 and its English note break across columns (`cc-flow`), kept with the head (`break-before: avoid`), two lines kept at a break. The 字源 label stands in column 1 on every card. |
| One tile, chip or card alone on a row (B1 U3 item 1, U6 items 1–2, U8 item 2; L18) | Only one picture-chip set was balanced | Every option-tile set, picture-chip set, picture-card strip and Book Review word list splits into balanced rows (`balanced_rows`): one row if it fits, else the fewest rows of equal count (5 + 5, 4 + 3, 3 + 3, 2 + 2). Widths come from the tile's own content (Kai at one em, Latin in its face). |
| Pinyin and English printed in Kai's own Latin (B1 word banks, menu, loan-word and place tiles; B4 names, emails, English words; L10/L11) | Latin inside a learner-Chinese span took the Kai face | `kai_wrap` sets every Latin run whose nearest language is learner Chinese in the pinyin face (`.kpy`, .8 em) when it carries a tone mark or is a short toneless syllable (de, le), else in the English face (`.ken`, .85 em). Ruby, pinyin and English spans are left alone. Render check: no Latin left in Kai. |
| Back-matter recto running head (B4 p159, L14) | The first heading on the page (附录) even when the page opens with the Book Review continued | The head of the section the page opens with (`string(backhead, start)`). |

---

## 1. Ground rules (carried from round 1)

- Content is the JSON (`textbooks/content_bN.json`). Design never edits content, never parses prose for meaning, never adds words a content field does not hold. The only words Design owns are the fixed bilingual block headers (§5.2), the cover and page furniture (§6, §4.3) and labels such as 第N题.
- Block order on the page is the order of `unit.blocks`.
- Pictures carry no text. Any Chinese, pinyin, English or number that goes with a picture is set in type by the layout.
- Every picture has a stable id in `bookN/illustrations/manifest.json` and lives at `bookN/images/<id>.png`; a missing file is drawn as a labelled placeholder (§11).
- Student edition only: `answer`, `answer_note`, `script_zh` (listening scripts), `purpose`, `s_support*` and teacher notes are never printed.
- One accent hue per book (the band colour). Tints and rings of that hue are the only variation. Ink, not a second hue, marks the extension.

---

## 2. Band colours

Taken from the original `assets/textbook.css` (oklch), converted to sRGB hex for print and WeasyPrint. *Accent* is the band colour; *deep* is for any coloured text and for header bars; *tint* is the box ground; *tint2* is the stronger tint for pills and table heads; *ring* is the accent at about 30 % on paper, for hairlines, dashed borders and 田字格 guides.

| Band | Book | Pigment | Accent | Deep | Tint | Tint2 | Ring |
|---|---|---|---|---|---|---|---|
| 1 | 启蒙 Foundation | 朱 zhū Cinnabar | `#C0432B` | `#82210E` | `#FFEBE3` | `#FFD5C5` | `#E9BFB5` |
| 2 | 初级 Elementary | 青 qīng Celadon | `#217969` | `#045248` | `#E1F5F0` | `#C1EAE0` | `#B7D1C9` |
| 3 | 中级 Intermediate | 靛 diàn Indigo | `#2D62AF` | `#183E7D` | `#E6F1FF` | `#CCE1FF` | `#BAC9DF` |
| 4 | 高级 Senior | 黛 dài Aubergine | `#833A7B` | `#5D2255` | `#FAEBF7` | `#F3D5ED` | `#D6BDCF` |

oklch sources: B1 accent 0.555/.165/33, deep 0.405/.135/33, tint 0.958/.028/40, tint2 0.910/.058/40; B2 0.520/.085/178, 0.395/.070/180, 0.955/.022/178, 0.905/.045/178; B3 0.500/.135/258, 0.375/.115/260, 0.955/.024/258, 0.905/.050/258; B4 0.470/.130/332, 0.360/.110/333, 0.955/.022/332, 0.905/.046/332.

**Neutrals (all bands)**

| Token | Hex | Use |
|---|---|---|
| `paper` | `#FDFAF6` | Screen page ground; card cells; the stroke-number halo is `#FFFDF8` (as in `stroke-cell.js`) |
| `paper-2` | `#F7F4EE` | Neutral panels: character cards, speaking card, word banks, recognise row |
| `paper-3` | `#F0ECE5` | Deepest neutral (screen background, zebra in neutral tables) |
| `ink` | `#2A241F` | All body text; the extension frame and 拓展 badge |
| `ink-soft` | `#5C5550` | English, pinyin lines, secondary text |
| `ink-faint` | `#8B8580` | Captions, trace glyphs (at 35 %), metadata |
| `rule` | `#D9D3CC` | Hairlines, item separators |
| `rule-soft` | `#E6E2DC` | Lighter separators |

CSS custom properties (one set per book, on `body[data-band]`): `--ac` accent, `--ad` deep, `--at` tint, `--at2` tint2, `--ar` ring, plus the neutrals. Keep the round-1 names `--ac --ad --at` so existing rules carry over.

**Where the band colour goes**

| Element | Colour |
|---|---|
| Cover ground | gradient deep → accent (§6) |
| Unit number circle (opener), block-header tab, header rule | accent fill / accent rule, white text in the tab |
| Exercise number circles | accent fill, white numeral |
| Running head (recto) | deep; verso in ink-soft |
| Folio | ink numeral in a tint circle |
| Skill pill 听说 | tint2 ground, deep text, ear icon |
| Skill pill 读写 | deep ground, white text, pencil icon |
| 拓展 badge and the extension panel frame and header bar | ink (not accent), as in the original |
| Vocabulary zebra, culture ground, recite panel, I-can panel, review box | tint; borders ring |
| Character-card cell border | accent 1 pt; 田 cross dashed in ring |
| Writing 田字格 (exercises, trace rows) | border deep .75 pt, dashed cross in ring |
| Take-home header bars | 听说 bar accent, 读写 bar deep (original `.track__head`) |
| Table heads (vocabulary, appendix) | tint2 ground, deep text |
| Coloured text of any kind | deep only, except text ≥ 14 pt bold, which may be accent |

**Contrast** (WCAG, checked): deep on white ≥ 9.1 : 1 and deep on tint ≥ 8.0 : 1 for every band; accent on white ≥ 5.1 : 1; white on accent ≥ 5.1 : 1. Book 1 accent on tint is 4.47 : 1, so small coloured text on a tint is always deep.

**Exceptions:** Book 1 Unit 3 teaches colour words; colour swatches beside 红 黄 蓝 绿 白 黑 use the true colours (#D62828, #F2C300, #1F5FBF, #2E9B47, white with an ink outline, #1A1A1A). Pictures use natural colours, never the band colour as a theme.

---

## 3. Typography

### 3.1 The Kaiti rule

**Everything a student reads to learn Chinese is set in Kaiti.** Song or Hei is allowed only for titles and headings that are page furniture.

Kaiti (learnable) — every Chinese string from these content fields, at any size:

- 课文: `line_zh`, `paragraphs_zh`, the 课文 title and setting line, `speaker_zh` in the dialogue rows, `after_tasks`.
- Recite: `title_zh`, `lines`, `follow_along` Chinese, `appreciation_prompt` (Book 4).
- Character cards: the trace glyphs, the 组词 compounds, `example_sentence.zh`, `etymology.zh` (Books 3–4); the 认一认 cards; radical names; radical-corner characters, `explain_zh` (Books 3–4) and family chips. (The big stroke cell is drawn from Make Me a Hanzi outlines, which are themselves Kai shapes from Arphic UKai/UMing, so it matches.)
- Vocabulary words; picture-card labels; 词语 chips in word banks.
- Exercises: `label_zh`, `prompt_zh`, stems, options, word banks, questions, reorder tiles, true/false labels 对/不对, model sentences.
- Culture `body_zh`, `terms`, `glossed`; activity `title_zh`, steps, `say_model`, `minimum`; speaking `model.zh`; I-can statements and `closing_line_zh`; take-home `task_zh`; extension reading title and paragraphs, writing task and scaffold; review `read_chars`, `say_prompts`, `find_task`, `recycle_words`.
- Front matter: dear-student paragraphs, conventions Chinese, the pinyin page's example characters, the instruction-character grid; contents rows' 课文 and recite titles. Back matter: every Chinese character and word in the review and the appendix tables.

Song (headings, production Source Han Serif SC Heavy/Bold): cover title 启蒙…, unit titles on the opener and in running heads, block-header tabs (诵读, 课文, 练习…), front/back-matter section titles (目录, 附录…), the cover's series line.

Hei (labels, production Source Han Sans SC Medium): skill pills 听说/读写, 拓展 badge, stroke-count and 部首 chips, table column heads, small furniture labels (字源, 记一记, 组词, 例句, 读后). These are labels, not learning text.

**Latin inside Kai (run 6b).** Pinyin or English typed inside learner Chinese (a word bank, a menu line, a pinyin option tile, a name or email in a sentence) never prints in the Kai face's own Latin: pinyin takes the pinyin face at .8 em, English the English face at .85 em (§0g).

No faux bold on Kai (one weight is bundled). Emphasis in Kai is colour (deep) or size. `must_know` words are marked by a small star, not by weight.

### 3.2 Font stacks

| Role | Production face | CSS stack (proof fallbacks last) |
|---|---|---|
| KAI — all learnable Chinese | **LXGW WenKai GB** 霞鹜文楷 GB, bundled (`fonts/`, SIL OFL 1.1) | `"CFCSKai", "KaiTi", "STKaiti", serif` (`CFCSKai` is the bundled file) |
| SONG — Chinese titles and headings | Source Han Serif SC Heavy / Bold | `"Source Han Serif SC", "Noto Serif CJK SC", "Songti SC", "WenQuanYi Zen Hei", serif` |
| HEI — Chinese labels | Source Han Sans SC Medium | `"Source Han Sans SC", "Noto Sans CJK SC", "WenQuanYi Zen Hei", sans-serif` |
| PY — pinyin | Andika (single-storey ɑ ɡ, stacked ǖǘǚǜ) | `"Andika", "Andika New Basic", "DejaVu Sans", sans-serif` |
| ENH — English headings, labels, numerals, folios | Nunito ExtraBold/Bold (round 1, kept) | `"Nunito", "Inter", "DejaVu Sans", sans-serif` |
| ENB — English body | Books 1–2 Andika; Books 3–4 Source Serif 4 (the original's body face, more mature for teens) | B1–2 `"Andika", "DejaVu Sans", sans-serif`; B3–4 `"Source Serif 4", "DejaVu Serif", "Liberation Serif", serif` |
| NUM — stroke-order numerals in the stroke cell | Schibsted Grotesk 800 (as `stroke-cell.js`) | `"Schibsted Grotesk", "Inter", sans-serif` (Inter ExtraBold is installed) |

**The CFCS kai font is LXGW WenKai (the bundled file is its GB edition), for all four books, print and reading edition (John, 28 Dec 2026).** It replaces AR PL UKai CN and 方正楷体 everywhere in these documents; no comparison face is kept. The edition is one constant, `KAI_FONT_FILE` in `../render_r5.py`. Stroke cells and trace strokes drawn from `strokes/stroke-data.json` keep their own outlines.

**What the proof machine has (20 Dec 2026), and so what the proof PDF embeds.** The production faces in the table stay the specification for print; the proof uses the first installed face of each stack, honestly, without faking a style it lacks:

| Role | Proof face (installed) |
|---|---|
| KAI | LXGW WenKai (bundled, embedded) |
| SONG, HEI | WenQuanYi Zen Hei (headings and labels only) |
| PY pinyin | **Andika** (installed for round 3; single-storey ɑ ɡ) |
| ENH | Inter (Nunito is not installed). Block-header English is set in capitals with letter-spacing, not `small-caps`, so no small capitals are synthesised. |
| ENB | Books 1–2 Andika; Books 3–4 DejaVu Serif (Source Serif 4 is not installed) |
| NUM | Inter ExtraBold |

Pinyin widths for ruby and table columns are measured with Andika's own metrics.

Chinese punctuation is full-width and obeys 标点禁则 (no 。，、；：？！” at line start, no “ at line end). `＿＿` renders as a 3-character underline, or as one 田字格 box where the answer is one character (Book 1).

### 3.3 Sizes (print, pt) — Book 1 and Book 4

Books 2 and 3 are provisional: Book 2 takes Book 1's sizes less about 1 pt for Kai body; Book 3 takes Book 4's plus about 1 pt. Confirm when they are rendered.

| Element | Book 1 (ages 5–8) | Book 4 (ages 14–16) |
|---|---|---|
| Cover title (Song 900) | 88 pt, pinyin ruby .17 em | 88 pt, pinyin ruby .17 em |
| Unit title zh on opener (Song) | 30 pt, ruby 11 pt where a pinyin field exists | 26 pt |
| Unit title en | 15 pt Nunito ExtraBold | 13 pt |
| Block-header tab zh (Song, white) | 14 pt | 12 pt |
| Block-header en (Nunito small caps) | 9.5 pt | 8.5 pt |
| 课文 / 拓展阅读 Kai | 16 pt, ruby 9 pt, line height 2.15 | 12 pt, line height 1.85, no ruby (rescue pinyin as content gives it, 7.5 pt) |
| 课文 / reading title (Kai, deep) | 18 pt, ruby 9 pt | 14 pt |
| Dialogue speaker name (Kai, deep) | 12 pt, pinyin 8.5 pt below | 10.5 pt |
| Recite lines Kai | 20 pt, ruby 10 pt; steps to 18/16 pt for long lines (line never wraps) | 15 pt, centred, line height 1.9 |
| Character card: stroke cell | 27 mm (30 mm in the first proof; numbers stay 7.5 pt) | 24 mm |
| Card pinyin (Andika bold, deep) / meaning en | 13 pt / 9 pt | 10.5 pt / 8 pt |
| Card etymology zh / en | Kai 10.5 pt / 8 pt | Kai 9.5 pt / 7.5 pt |
| Card compounds / example | Kai 13 pt, pinyin 8.5 pt / Kai 13 pt, ruby 8.5 pt | Kai 11 pt, pinyin 7.5 pt / Kai 11 pt |
| 认一认 card glyph | Kai 24 pt, reading 9 pt above; word 13 pt with 7.5 pt pinyin | Kai 16 pt, reading 7.5 pt above; word 11 pt with 7.5 pt pinyin |
| Vocabulary word / pinyin / en | Kai 15 pt / 9.5 pt / 8.5 pt | Kai 11.5 pt / 8 pt / 8 pt |
| Exercise prompt zh / en | Kai 14 pt, ruby 9 pt / 8.5 pt italic | Kai 11.5 pt / 8 pt italic |
| Exercise stems, options | Kai 15 pt, pinyin 9 pt | Kai 11.5 pt |
| Culture body zh / en | Kai 14 pt, ruby 9 pt / 9 pt | Kai 11.5 pt / 8.5 pt |
| Activity steps, speaking model, I-can | Kai 14 pt, ruby 9 pt; en 8.5 pt | Kai 11.5 pt; en 8 pt |
| Take-home task zh / pinyin / en | Kai 13 pt / 8.5 pt / 8 pt | Kai 11 pt / — / 8 pt |
| English body (front matter, glosses) | 9.5 pt, leading 13 pt | 9 pt, leading 12 pt |
| Labels, pills, chips | 8.5 pt | 7.5 pt |
| Writing boxes | 田字格 14 mm (cards and exercises alike): 12 to an item's full-width row, 5 in a column, 13 across the 拓展写作 width; boxes share a .75 pt border | 方格 9 mm (稿纸): 19 to an item's full-width row, 20 across the 拓展写作 width |
| Minimum anywhere | 8 pt (pinyin over learnable text ≥ 8.5 pt) | 7.5 pt |

**Ruby (layout round 3, L10).** One ruby per pinyin word, as the content's own pinyin spaces mark words (中国 Zhōngguó is one word; 床 前 明 月 光 in a poem is five). The word's characters keep their natural set width, 1 em each, with no space between them; its pinyin is centred over the whole word. Where a word's pinyin is wider than its characters it is first condensed (letter-spacing −.02 then −.04 em, then the size down by .5 and 1 pt, never under 8 pt in Books 1–2), then allowed to overhang into the room its neighbours leave (their own narrower pinyin, or punctuation, which carries none); a pinyin word at least .7 of its word's width may also sit up to 1.2 mm off the word's centre, towards the side with room (layout review 2). Only where two neighbouring pinyin words would still come within .2 em of each other is space added, and then not at the boundary alone: it is spread evenly over every character gap of the two words and the boundary between them (`t = need × 2 / (characters of both words)`), so the setting opens evenly rather than showing a hole between two words. Where a boundary would still take more than about 1.2 mm, the two pinyin words go down to 7.5 pt first. Each run prints the widest word space and how many exceed 1.5 mm (Book 1: 2.32 mm; six spaces in the HTML over 1.5 mm, all in runs of one-character words whose pinyin is nearly twice their width; the run's own counter counts a few paragraphs twice). Recite lines (one syllable a word) take the largest such space at every boundary, so a poem line is evenly open rather than gapped here and there.

**Line breaking (L19, layout review 2).** A paragraph of learner Chinese never ends with a line of one or two characters: its last three characters (with their punctuation; a blank counts as two) go to the last line together. A quoted or bracketed phrase of up to four characters (“不对”) never breaks. A word never splits: in ruby text the content's pinyin marks the words; in plain Kai (no pinyin; all of Book 4) every word of the book's own lists (vocabulary, card compounds, culture terms; two to four characters) is set unbreakable, so a line never breaks inside 中文 or 老师. Punctuation stays with the word before it; an English gloss after a ruby sentence starts on its own line. Each run prints how many word boundaries needed space. Pinyin appears only where content supplies a pinyin field; Book 4's pinyin withdrawal is the content's, not the layout's.

**Chinese inside English (L11).** A Chinese run quoted inside an English line (glosses, notes, `prompt_en`, card notes) is set in Kai one step larger than the English: 1.25 em in Books 1–2 (never under 10 pt), 1.2 em in Books 3–4 (never under 9 pt), on the English baseline.

---

## 4. Page, grid and furniture

### 4.1 Page and grid

| Item | Value (all books) |
|---|---|
| Trim | A4 portrait, 210 × 297 mm; bleed 3 mm (PDF page box 216 × 303 mm with an A4 TrimBox) |
| Margins | top 14 mm · bottom 15 mm · inside 17 mm · outside 13 mm |
| Text block | 180 × 268 mm |
| Columns | **2 × 88 mm**, 4 mm gutter (the default, and character cards in every book); **3 × 57.3 mm**, 4 mm gutters (picture insets, vocabulary in Book 4); 4 × 42 mm (chips, small tables) |
| Vertical rhythm | Block gap 5 mm (B1) / 4 mm (B4); header tab 7 mm high with 4 mm above and 2 mm below; box padding 3 mm (B1) / 2.5 mm (B4) |
| Running head | 7 mm from the top trim, 8.5 pt Hei. Verso: 第一册 · 启蒙 Foundation (ink-soft). Recto: 第 N 课 · `title_zh` `title_en` (deep) |
| Folio | Bottom outside corner, 9 pt Nunito ExtraBold in a 7 mm tint circle, 7 mm above the bottom trim |

### 4.2 Pagination (layout round 3)

- A unit starts on a fresh page, either side. **No forced verso, no blank padding page** inside the book. If the total is not a multiple of 4 for printing, blank pages go at the very end only.
- **Keeps.** A heading keeps only its first breakable unit: one card row, one exercise row or item head, one table row, about three lines (a 24–45 mm keep group: the heading and a spacer that must fit on the page together, whose negative margin then lets the content run up under the heading; WeasyPrint ignores `break-after: avoid` before tables, floats and tinted boxes). A first exercise item that may break carries the 练习 header inside its own head, which never breaks.
- **Breaks** are allowed between card rows, vocabulary grid rows, dialogue turns and prose paragraphs, exercise rows, sub-items of a full-width item (and rows of a picture-card strip, when the planner asks), take-home day rows, I-can rows, 读后 rows, review prompt rows, writing-grid rows, appendix rows, the three parts of the recite panel (poem · appreciation prompt · follow-along steps); and inside any box of 120 mm or more (§4.2a). Never inside a card, a two-item exercise row, a sub-item, a 连一连 (match) item, a recite poem, a take-home row, a writing-grid row, a table row, or a box under 120 mm. A table never leaves its last row alone; the closing line of 这一课我会 keeps its last row (two rows when the last holds one statement); an item that may break keeps its shared options and its first sub-item with its head.
- **Fill (L1).** No body page inside a unit ends more than 30 mm above the text-block foot; a unit's last page ends at least half full. The **fill planner** (`fill_plan()` in the render) does this without ever moving a block out of its content order. It lays every unit out alone (four at a time), finds each page that ends more than 26 mm short (its own target, 4 mm inside the 30 mm rule, since a measure of the ink finds a page 1–3 mm shorter than the box tree does) and, from the first such page on, makes the smallest change that helps, then lays the unit out again, until nothing changes:
  0. the opener page (layout review 2): when the review runs over to the next page, or the block after it is pushed and leaves the opener page short, the opener picture is cut by up to 25 mm (Book 1) / 20 mm (Book 4), cropped equally top and bottom (`object-fit: cover`; keep a picture's subject in its middle band). The cut is kept only if the review then fits, or the pushed block then starts, on the opener page; otherwise it is taken back;
  1. a two-item row pushed to the next page: its items go full width, one under the other;
  2. a full-width item pushed whole: it may break between its sub-items (or rows of picture cards; never a 连一连); a drawing item's box may shrink from 45 to 35 mm when that keeps it on the page; a full-width 连一连 (which never breaks) first tries half width beside the item before it, in reading order, when its meanings fit a half column on one line each (review 3; taken back if that row does not fit either). Then (review 4), before an item that cannot break is pushed: two narrow items above it on the page that an earlier pass set one under the other share a row again; and a picture-card strip on the page is set smaller, by just enough to bring the item up (26 mm down to an 18 mm floor, rows balanced, gaps only between cards). Then (run 6) an item whose one wide picture stands above short sub-items sets the picture beside them, same aspect (`wside`: two-thirds of the measure; 100 mm for a one-row 排一排, whose grid follows at the full width). Each is kept only if the pushed item then ends on that page; otherwise it is taken back (a `wside` is tried again only when the page has more room) and the page is listed for John;
  3. the 课文 picture pushed, or holding the text back: it moves down the text to after the last turn that fits (a figure floated to the top of the next page); the culture or activity picture moves below the box's first text; the 拓展阅读 picture floats beside the reading's second paragraph (a wide one goes after the reading and its 读后, run 6); the 拓展写作 task (its keep unit) pushed to the unit's last page: an inset on the page that an earlier pass set one size up goes back to its own size (kept only if the task comes up), then the extension cards take their own tallest height (review 4);
  4. a card row pushed: the block's cards take their own tallest height; then the 认一认 panel (or the radical corner) moves up into the space before that card, inside its own block;
  5. levers, before any justification (review 3): planned matter that ends on the short page grows into the space, from the last item up: a paragraph grid up to 4 rows more, an answer grid (造句, 排一排, 读后回答 at full width) one row more for every sentence (run 6: where that does not fit, only the last sub-items, one row or ruled line each, as many as fit), a drawing box up to 60 mm more; then an `inset` picture wholly on the page (culture, activity, 拓展阅读) is printed one size up, at the scene size 88 × 66 mm (same 4:3), when 34 mm or more is free (kept only if everything that ended on the page still does). Then (run 4), when 34 mm or more is free: an exercise on the page whose scene or inset picture stands beside its body goes back to picture-above-body; the rest of an item split at the foot of the page before is kept whole on this page, when its first part fits here and the page before has a drawing box or paragraph grid to grow into the space it leaves (kept only if the item then lies on one page); and a tinted box that runs over from the page before onto this page sets its inset there one size up (kept only if everything that ended on this page still does);
  6. on a card page, the cards on the page grow, equally, up to 14 mm each (never over 82 mm in Book 1, 75 mm in Book 4), the slack going between their text and their trace row; then vertical justification, spread over every block, row and item gap that ends on the page, at most **8 mm a gap in Book 1, 6 mm in Book 4** (never after the element that ends the page, never after an item inside a two-item row); what is left stays at the foot;
  7. a unit's last page: the 拓展写作 task, frame and first rows (Book 1 2, Book 4 3) are one keep unit; the grid's total rows are capped at 10 (Book 1) / 14 (Book 4) wherever they lie, and rows are added only on the page where that unit ends, as many as fit, so growth never starts a page; the closing line 写不完的，写在练习本上 follows the last row.
  A structural change (0–4) takes back every space added on that page and the later pages of the unit (justification, grown cards, grids and boxes), which the next pass decides again.
  Before these steps (run 6), a card standing at its own height (§7.2) makes the other cards of its block on its page as tall, when the page holds them (`cardeq-`, `ch-`; tried again if the card moves, three times at most).
  The page measure (run 6): a page ends at its last visible line, picture (to the picture's full height), rule or tinted box; a box drawn only by its top rule (an exercise item) counts only that rule.
  The decisions are saved in `bookN/layout_plan.json`; `--html-only` (and `--from-plan`, which also writes the PDF) reads that file, so the HTML is the same with or without a PDF run. Every full render prints the blank depth at the foot of every unit page and lists each page still more than 30 mm short with what the next page starts with, and (review 3) every page but a unit's last whose white in total, foot plus justification, is over 30 mm.

### 4.2a Boxes across page breaks (L4)

- A tinted or framed box under 120 mm (about half the 268 mm text block) never breaks: it moves whole, with its header. In exercises (run 4) this covers every labelled text panel, speaking model, ask bubble, drawing box and the picture-beside-body row.
- A box of 120 mm or more may break between its parts. Each part is closed at the page foot (bottom edge and radius) and the next opens with its own top edge (`box-decoration-break: clone`); the running head of that page says 续 (§4.4).
- A section that runs over pages is never drawn as one box: 拓展 is opened by its ink section bar and marked on every later page by the running head. I-can, 读后 and a full-width speaking model are unframed (a rule, not a box), so they may run on freely.
- The opener **review band** (layout review 2): only its word panel is tinted, and that panel never breaks; the 听说 prompts (tinted chips) and the 读写 task follow unframed, so the review runs over a page only between whole prompt rows.
- The **recite panel** is one tinted box in three parts that never split (poem with picture and gloss · appreciation prompt · follow-along steps); it may break between parts, each piece closed at the foot and reopened at the head.
- WeasyPrint extends a box that breaks to the page foot (CSS fragmentation), so a breaking box shows empty tint below its last part on that page; breaks are therefore only allowed between parts that leave little room below them.

### 4.2b Continued pages (L15)

The inside corner of the running-head line names the block that runs on to the page: ▍写一写 · 认一认（续） Write It · Know It by Sight, continued (Hei bold 8.5 pt, accent). It is CSS `string(cont, start)`: every block resets the string, a marker after its header sets it, and a marker at its end clears it, so a page that opens with a new block shows nothing and a page that opens inside one shows that block. 拓展 pages carry ▍拓展（续） Going Further, continued as their running marker. The back-matter review uses the same pattern (layout review 3): ▍诵读（续） Read Aloud, continued, ▍词语（续） Words, continued and so on, on the inside corner of every back-review page a block runs onto.

### 4.3 Implementation notes for WeasyPrint

- Card rows are one block each; paired exercise rows, say-prompts, 读后 and I-can rows are tables of two cells with `break-inside: avoid` on each row, so a page breaks between rows. WeasyPrint does not fragment CSS grid or multi-column boxes well across pages, so neither is used for anything that may break.
- Vocabulary: a table of grid rows, two words a row (Book 1) or three (Book 4), reading left to right, the tint every other grid row; a page breaks only between rows and the last row keeps the one before it (layout review 2: CSS columns left one row alone overleaf). Appendix lists: `column-count: 2`, `column-gap: 4mm`, `break-inside: avoid` on each row.
- Pictures beside text: grid cells (fixed picture column) rather than floats where the text holds ruby; a float is fine for the 课文 scene in prose.

---

## 5. Numbering, headings and tags (layout round 3: one style per level)

### 5.1 One numbering style per level (L6, layout round 3)

| Level | Form | Where it sits |
|---|---|---|
| Unit | 第N课 in the 20 mm accent opener roundel (Book 4 18 mm); in the contents and back matter a plain bold accent numeral (Inter 13 pt), no circle | Opener band, contents, running head |
| Block | No number: the block tab (icon + Song + English in spaced capitals) | Block start |
| Exercise item | **7 mm filled accent circle** (Book 4 6 mm), white numeral: the only filled circle in the book | First line of the instruction, hanging indent |
| Sub-item | (1) (2), Inter bold 9 pt, deep | Inline on the first Chinese baseline of its line, 6.5 mm hanging indent; never alone on a line |
| Steps (activity, recite follow-along) and 读后 questions | Plain bold numeral with a full stop (1. 2.), Inter ExtraBold, deep | Inline on the first Chinese baseline, hanging indent |

### 5.2 Block headers
Header tab: rounded-top tab (radius 2.5 mm, 7 mm high) in the accent, holding a 5 mm white icon and the Chinese header (Song, white); the English header beside the tab (Inter/Nunito bold, capitals with .08 em tracking, ink-soft; no synthesised small caps); a 1 pt accent rule under the whole width of the block. Fixed words:

| `type` | zh | en | icon |
|---|---|---|---|
| `review` | 复习 | Review | star-loop |
| `recite` | 诵读 | Read Aloud | seal (accent) |
| `characters_core` | 写一写 · 认一认 | Write It · Know It by Sight | 田 / eye |
| `vocabulary` | 词语 | Words | — |
| `text` | 课文 | Text | open book |
| `culture` | 文化 | Culture | lantern |
| `exercises` | 练习 | Exercises | pencil |
| `activity` | 活动 | Activity | two figures |
| `speaking` | 说一说 | Speaking | speech |
| `i_can` | 这一课我会 | What I Can Do Now | tick box (layout review 3; was a star) |
| `take_home` | 带回家 | Take Home | house |
| `extension` | 拓展 | Going Further | stair (white on the ink bar) |

The extension header is the original's dark **ink** section bar (full width, white text). It opens the section; it is not the top of a frame (§4.2a). Inside 拓展 the sub-heads are 拓展阅读 Reading and 拓展写作 Writing (never 写一写, which is the characters block: L20).

### 5.3 The item head and the tags (L7, L8, L9)

- **One item head for every exercise:** [number circle][skill tag][拓展 mark, optional items only][instruction] on one line; the instruction, its English line and the whole body hang under the instruction (indent = circle + 2 mm), never under the number. A long instruction wraps under itself.
- **No item titles.** Content gives `label_zh` on only about a third of the items, and every one of them is repeated by the instruction itself (听一听，选一选 / 抄写 / 造句 in Book 1; the grammar pattern quoted in the instruction in Book 4). The all-or-none rule therefore gives none: no title line on any item, and never one generated from the exercise kind.
- **No cross-reference chips** (← 第2题, ← 3 are gone): the instruction already names the item it builds on (再听一遍第二题); the take-home `follows` is not printed.
- **Skill tags** 听说 and 读写: one outlined shape (white ground, .6 pt deep outline, deep text, radius 2.5 mm, Hei), told apart by the icon (ear, pencil), right after the number. Equal weight: no tag looks heavier than another. Keyed in the front matter (怎么用这本书) with the same graphics: 听说 "Listen and speak", 读写 "Read and write" (layout review 2).
- **拓展 mark:** ink text and stair icon in a square-cornered box with a dashed ink outline, unfilled; on `stream: "L"` items (once, after the skill tag), `tier: "L"` vocabulary rows, and the appendix word index. Explained in the front-matter key with the same graphic. No "Stream L" on any student page: the take-home 读写 column head reads "Read & Write · if asked, or for more" (one line, as the 听说 head).
- **Answer boxes** (对/不对, tick boxes): at the right edge of the column, reached by a dotted leader from the statement (L13).
- **Card chips:** `N画` and `部首 X` on tint2, Hei 8.5 pt, the radical's name beside it (单人旁; Books 1–2 with its pinyin and English, on a line of its own). `字源` (documented etymology, seal icon) or `记一记` (mnemonic, bulb icon): never one for the other.
- **Key-character mark:** a small accent anchor at the top-left of the unit's anchor card (the character the unit is built around), keyed in the front matter. Not a star: the star means "must know" (vocabulary) and nothing else; 这一课我会 has a tick-box icon, like the boxes of its own statements (layout review 3). Both are keyed in 怎么用这本书.
- **Inline answer boxes** (one-character blanks, the closing line's three boxes): in the text flow after the character before them, .6 mm clear each side; never over a character or a sub-item number (checked on every render).

### 5.4 Icons
Simple two-tone line icons drawn as vector by the layout (never generated), 5 mm in tabs, 4 mm inline, stroke 1 pt, rounded joins, in deep (or white on a filled tab). No icon contains a letter or a character. Tick boxes: 4.5 mm rounded squares, .75 pt ink-soft.

---

## 6. Covers

The original covers (`reference_original/Band N - *.html`, `.cover` in `assets/textbook.css`), rebuilt as editable HTML/CSS, with one addition: **one child** in an arch-topped picture window. Every word is type; the only image is the child (manifest id `bN_cover`, placement `cover`).

Reading of John's "each band has a band color and one character": the original covers each carry one pigment character (朱 青 靛 黛) and the published 中文 series he photographed (`assets/zhongwen-series.png`) carries one child per cover. The cover keeps both: the pigment character in its box at the top right, and one child in the window.

### 6.1 Geometry (A4, measured from the trim; ground bleeds 3 mm)

| Zone | Position | Content and style |
|---|---|---|
| Ground | full bleed | `linear-gradient(160deg, deep 0%, accent 78%)`; overlay of white hairlines every 10 mm at 4.5 % opacity and a soft white radial highlight (16 %) centred at 86 % / 8 %. Print: plain rgba overlays (no blend modes). |
| Padding | 20 mm top and sides, 18 mm bottom | |
| Top row | y 20–42 mm | Left: school name `CASEY FOUNDATION CHINESE SCHOOL`, Nunito 700, 10.5 pt, caps, tracking .06 em, white 92 %; below it the Chinese name `凯西中文学校` (from the original; to confirm) in Hei 500 9.5 pt, tracking .18 em, white 80 %, with pinyin ruby in Books 1–2. Right: **pigment mark**, a 20 × 20 mm box, 1.5 pt white-60 % border, 2 mm radius, the pigment character in Song 900 30 pt white; under it pinyin (Nunito 600 8.5 pt, tracking .14 em) and the English pigment name (Nunito 7.5 pt caps, tracking .22 em, 80 %). |
| Picture window | x 37–173 mm, y 46–182 mm | **136 × 136 mm**, arch top: `border-radius: 68mm 68mm 4mm 4mm`; 1.2 mm white keyline (85 %). The child picture fills it (`object-fit: cover`). Placeholder: tint ground with the usual id/size/brief label. |
| Title block | y 188–252 mm, left aligned | Series line `中文课本　CHINESE  LANGUAGE  SERIES`, Hei 500 10.5 pt, tracking .42 em, 85 %; 4 mm gap; title (启蒙 / 初级 / 中级 / 高级) in Song 900 88 pt, tracking .06 em, with pinyin ruby (Nunito 600, .17 em, 82 %); subtitle `Band N · Name` in Nunito 800 22 pt; English line `Chinese Language Textbook · Simplified · Putonghua` in ENB italic 11.5 pt, 86 %. |
| Bottom bar | rule at y 258 mm; text to y 272 mm | .75 pt white-32 % rule; left: years (Nunito 700 12.5 pt); right: alignment line(s), Nunito 600 8.5 pt, right-aligned, max 62 % width. |

All text is white on the gradient (white on accent ≥ 5.1 : 1 for every band).

### 6.2 Per-band values (from the original covers)

| Band | Pigment | Title + ruby | Subtitle | Years | Alignment line |
|---|---|---|---|---|---|
| 1 | 朱 zhū · Cinnabar | 启蒙 qǐ méng | Band 1 · Foundation | Prep – Year 2 | — (removed in run 4: no curriculum wording in the student book) |
| 2 | 青 qīng · Celadon | 初级 chū jí | Band 2 · Elementary | Year 3 – 4 | — (removed in run 4: no curriculum wording in the student book) |
| 3 | 靛 diàn · Indigo | 中级 zhōng jí | Band 3 · Intermediate | Year 5 – 6 | — (removed in run 4: no curriculum wording in the student book) |
| 4 | 黛 dài · Aubergine | 高级 gāo jí | Band 4 · Senior | Year 9 – 10 | — (removed in run 4: no curriculum wording in the student book) |

Book 4's years follow the current series (ages about 14–16, VCAA 9–10, towards VCE); the original cover said Year 7–10. These strings are series furniture, held in one table in the render script.

### 6.3 The cover child (one per band)
- One child from that book's own cast, the age of the book's readers, alone, three-quarter or full length, centred, waving or doing something that fits the band; head in the upper middle; the top-left and top-right corners plain sky (the arch cuts them).
- Book 1: Mingming (8, the voice of every speaking model) arriving at Saturday Chinese school. Book 4: a teenager (about 15) from Book 4's cast, in a mature register (no waving cartoon pose): e.g. on the school steps with a book, or at a festival or a library. Books 2–3: a child of 9–10 and 11–12.
- Keep large areas of the band colour out of the picture so the figure stands out from the cover around the window. Same illustration style as the rest of that book.
- Placement `cover`: 136 × 136 mm, 1606 × 1606 px, 1:1.

### 6.4 Title page and imprint
Page 2: the original's imprint/colophon in ink on paper (school, series, band, edition, date, ISBN when assigned), with the pigment mark at 12 mm in the band colour. Page 3 starts the front matter.

---

## 7. Character card and the rainbow stroke cell

### 7.1 The stroke cell (exactly as `reference_original/assets/stroke-cell.js`)

Data: `strokes/stroke-data.json` (`{"字": {"s": [path d…], "m": [[[x, y]…]…]}}`, Make Me a Hanzi via hanzi-writer-data, 1024 units, Y up; Arphic Public License — credit it in the imprint).

Rules, unchanged from the original:
1. **Palette:** stroke *i* of *n* gets `hsl(8 + t·282, 70%, 45%)` with `t = i/(n−1)` (t = 0 when n = 1), hue rounded to 0.1. Strokes are filled paths, drawn in order inside `<g transform="translate(0,900) scale(1,-1)">`.
2. **Number placement:** each number starts at its stroke's first median point, `(m[0][0], 900 − m[0][1])`; 90 iterations of pairwise relaxation (push apart by `(R − d)/2` when closer than R = 96), each iteration followed by a 6 % pull back toward the start point; then clamp to 48…976.
3. **Number style:** plain numeral, no circle, filled in its stroke's colour, weight 800, centred on the point, with a round-joined halo of `#FFFDF8`, stroke width 15 (at font size 80).
4. Static inline SVG in every cell (no JS), viewBox `0 0 1024 1024`.

One permitted change, for readability in print: **numbers never print smaller than 7.5 pt (Book 1) or 7 pt (Book 4).** The font size is `max(80, ceil(min_pt · 25.4/72 / cell_mm · 1024))` units, and the halo width, R and the clamp margin scale by the same factor (`k = size/80`), so the layout of numbers is the original's, only larger. Book 1 (27 mm cell, 7.5 pt) gives 101 units; Book 4 (24 mm, 7 pt) gives 106 units.

Two WeasyPrint details (tested in the proof environment, 19 Dec 2026): WeasyPrint ignores `paint-order` and `dominant-baseline`, so draw each number twice — first the halo text (fill and stroke `#FFFDF8`), then the coloured numeral on top — and put y at the point plus 0.35 × font size. Write the colours as hex.

Reference implementation (Python, matches `stroke-cell.js`):

```python
import math, colorsys

def stroke_palette(n):
    out = []
    for i in range(n):
        t = 0 if n <= 1 else i / (n - 1)
        r, g, b = colorsys.hls_to_rgb(round(8 + t * 282, 1) / 360, 0.45, 0.70)
        out.append('#%02x%02x%02x' % (round(r * 255), round(g * 255), round(b * 255)))
    return out

def layout_numbers(medians, R=96, lo=48, hi=976):
    orig = [[m[0][0], 900 - m[0][1]] for m in medians]
    pos = [p[:] for p in orig]
    for _ in range(90):
        for i in range(len(pos)):
            for j in range(i + 1, len(pos)):
                dx, dy = pos[j][0] - pos[i][0], pos[j][1] - pos[i][1]
                d = math.hypot(dx, dy) or 0.01
                if d < R:
                    push = (R - d) / 2; dx /= d; dy /= d
                    pos[i][0] -= dx * push; pos[i][1] -= dy * push
                    pos[j][0] += dx * push; pos[j][1] += dy * push
        for i in range(len(pos)):
            pos[i][0] += (orig[i][0] - pos[i][0]) * 0.06
            pos[i][1] += (orig[i][1] - pos[i][1]) * 0.06
    return [[max(lo, min(hi, x)), max(lo, min(hi, y))] for x, y in pos]

def stroke_cell_svg(ch, data, cell_mm, min_pt):
    fs = max(80, math.ceil(min_pt * 25.4 / 72 / cell_mm * 1024)); k = fs / 80
    cols = stroke_palette(len(data['s']))
    paths = ''.join(f'<path d="{p}" fill="{cols[i]}"/>' for i, p in enumerate(data['s']))
    nums = ''
    for i, (x, y) in enumerate(layout_numbers(data['m'], 96 * k, 48 * k, 1024 - 48 * k)):
        a = (f'x="{x:.0f}" y="{y + 0.35 * fs:.0f}" text-anchor="middle" font-size="{fs}" '
             f'font-weight="800" font-family="Schibsted Grotesk, Inter, sans-serif"')
        nums += (f'<text {a} fill="#fffdf8" stroke="#fffdf8" stroke-width="{15 * k:.0f}" '
                 f'stroke-linejoin="round">{i + 1}</text><text {a} fill="{cols[i]}">{i + 1}</text>')
    return (f'<svg class="strokediagram" viewBox="0 0 1024 1024" xmlns="http://www.w3.org/2000/svg" '
            f'role="img" aria-label="{ch} stroke order"><g transform="translate(0,900) scale(1,-1)">'
            f'{paths}</g><g class="nums">{nums}</g></svg>')
```

Cell: square, paper ground, 1 pt accent border, 1.5 mm radius, the 田 cross dashed in ring (no diagonals); the SVG fills the cell above the cross. Every card character is in `stroke-data.json` (464 characters); if one is ever missing, the cell shows the Kai glyph in ink and the build warns.

### 7.2 Card anatomy (layout round 3, L12)

**One anatomy per book; one card to a row, the full 180 mm width; every card of a block at one height.**

- Shell: paper-2 ground (extension cards white), .75 pt rule border, 2.5 mm radius, padding 2.5 mm (Book 1) / 2.2 mm (Book 4).
- Left: the rainbow stroke cell (Book 1 27 mm, Book 4 24 mm). Book 3–4: one faded trace box and one empty 9 mm 方格 under the cell.
- Right: the text in balanced columns (Books 1–2 two, Books 3–4 three, 5 mm gap): pinyin and meaning with the `N画` · `部首` chips, the 字源/记一记 label and `etymology.zh`, the English note, 组词 (Kai with pinyin and English), 例句 (Kai with ruby in Book 1; English on its own line under it). Longer text flows into the next column instead of making the card taller.
- Books 1–2: a full row of 田字格 across the foot of the card at the book's one writing-box size (14 mm): two faded trace glyphs, then empty boxes to the width (12 boxes). The trace row sits at the card's foot (Books 3–4: the trace and empty box at the foot of the stroke-cell column), so a card taller than its content keeps the slack between its text and its trace row, never below the trace row (layout review 2).
- **Height.** `measure()` lays every card out alone. A block's cards all take one height: at least its tallest card, and enough that the most rows a page can hold fill the page to within 30 mm (a page of cards holds a whole number of rows and ends full). The fill planner may set a block back to its tallest card when that lets the next row fit, and on a page that would end short it grows the cards of that page equally (up to 14 mm each) rather than adding gaps between them, so a page's cards stay one height. Each run prints the heights used. A card's variation is absorbed by its text columns, never by a different trace layout.
- **Text and trace row (run 6b).** The last line of a card's text (its whole line box) ends at least 1.5 mm above the trace row (Books 1–2), and inside the card on Books 3–4. The 字源/记一记 block always starts in the first text column under the head; when balancing would push it whole into the next column, it breaks across the columns instead (`cc-flow`, two lines kept).
- **Card limit (run 6).** No card needs to be taller than 82 mm (Books 1–2) or 75 mm (Books 3–4). A card whose content is taller is laid out again with its 字源 text and English note flowing on from one text column into the next (`cc-flow`; each keeps two lines together at a column break), and keeps that height when it is lower. If it is then still taller than its block's one height, it stands at its own height (the render lists it: "at their own height") while the other cards keep the block's height, as long as a page of cards still holds as many rows; the fill planner then sets the other cards of its block on its page to its height, so the rows of a card page stay equal (Book 4 U6: 侨 with 籍 and 华 at 67.7 mm).
- The 认一认 recognise panel follows the last card row full width (or, where the planner moves it, sits in the space before a card inside the same block); the radical corner follows the extension cards on the same fixed sub-grid (picture 34 mm · radical circle 24 mm · explanation and the family chips four to a row, 27 mm each).

**Extension cards** use the same card at the same anatomy.

No pictures on character cards.

---

## 8. Dense page grid, block by block

Default: two columns. "Full" = full text width (180 mm); "col" = one 88 mm column; "third" = 57.3 mm.

| Block | Book 1 layout | Book 4 layout | Typical height B1 / B4 |
|---|---|---|---|
| **Opener** | `opener` picture 216 × 120 mm bleeding top/left/right; under it a 26 mm band: number circle, `title_zh` (Song 30 pt), `title_en`; then a 12 mm strip: the seven core characters as Kai chips (9 mm tint squares, Kai 18 pt), recite title and 课文 title (Kai). The unit's first blocks follow on the same page. | `opener` 216 × 108 mm; band 22 mm; strip lists core characters (Kai 13 pt chips) and the 课文 and recite titles. | 158 mm / 138 mm (the rest of the page holds content) |
| **复习 Review** | A compact band (layout review 2). Tint panel, full width, never breaks: `read_chars` circles (12 mm, Kai 22 pt), the cumulative `recycle_words` as compact tiles (Kai 13 pt over pinyin 7.5 pt), the review picture at the right. Under it, unframed: the 听说 label with `say_prompts` as tint chips two to a row (the label kept with the first row; an odd last prompt spans both columns, review 4), then the 读写 `find_task` line. It fits the opener page where the planner can make room (§4.2 step 0); a long cumulative list runs on between whole prompt rows. | Same band; tiles Kai 11 / pinyin 7 pt. | Book 1 75–150 mm (grows with the cumulative list) / 50–80 mm |
| **诵读 Recite** | Tint panel, ring border, in three parts that never split and between which it may break (§4.2a). Poem: left two-thirds title (Kai 18 pt, ruby), author · dynasty, lines centred (Kai 20 pt, ruby 10, a thin accent rule at the left for `kind: classical`); right third `inset` picture, under it `gloss_en` (8.5 pt italic). Then the appreciation prompt (white chip), then `follow_along` as three numbered steps in a row. | Same split: lines Kai 15 pt left; right third: `gloss_en`, `appreciation_prompt` (Kai 11.5), follow-along; an `inset` picture only if Book 4's manifest has one. | 95 / 70 mm |
| **写一写 · 认一认 Characters** | One card a row, full width, one height for the block (§7.2); the 认一认 strip full width after the last row (the planner may bring it up between card rows to fill a page; review 4 tried never above the first card and kept the pull-up, §0d). | Same; three text columns, trace boxes under the cell. | 1.7–2.3 pages / 2.5–2.8 pages |
| **词语 Vocabulary** | Grid rows of two words, reading left to right (§4.3); word = [11 mm card thumbnail when a picture card exists (Units 5–8)] word (Kai 15) · pinyin · English; tint every other grid row; ★ for `must_know`; 拓展 badge and ink-soft text for `tier: "L"`; `note_en` as a 7.5 pt line under its word. Unit 4: the `scene` body figure sits at the top of the right column; the first words run beside it in one column. | Grid rows of three; Kai 11.5 · pinyin 8 · English 8; row about 6 mm. | 43 rows ≈ 0.85 page / 50 rows ≈ 0.45 page |
| **课文 Text** | `scene` picture (88 × 66 mm) at the top of the outside column (a busy scene is `wide`, full width above the text, §9); title, setting zh/en and the first lines beside it. Dialogue: rows of [avatar 13 mm + speaker name, 22 mm] [line Kai 16 pt with ruby, in a speech-bubble ground: speaker 1 tint, speaker 2 paper-2, speaker 3 tint2 at 50 %, teacher paper-2 with ring border]. Prose: Kai 16 with ruby, 2-character indent, full width under the scene. `after_tasks` as a "读后" panel, questions in two columns. | `scene` at the top of the outside column (Book 4 may use a photo-style picture); dialogue as the original script: name column 16 mm (Kai 10.5, deep) | speech Kai 12, rows separated by a soft rule, no bubbles; prose Kai 12 with 2-character indent; 读后 questions in two columns. | 1.1 pages / 1.2 pages |
| **文化 Culture** | Tint box, 2 mm accent left edge; text in two-thirds, `inset` picture in the right third (or two equal columns for a `scene`, or an inset the planner prints one size up). Glossary in two columns, three when it has 8 or more entries (layout review 3). A box under 120 mm never breaks; a longer one closes at the foot and reopens (§4.2a); the planner may set the picture below the Chinese text so the box can start on a short page. | Same; body_en in two columns; terms in three. | 0.5–1.1 page |
| **练习 Exercises** | Rows in reading order (§5.3): two narrow items side by side when their measured heights are within 30 mm, otherwise one item full width; wide items full width. Each item: top rule, the one item head (number, tag, instruction on one line, hanging indent), body hanging under the instruction. Picture cards 26 mm, six to a row; the planner may set one strip smaller (18 mm floor, rows balanced) so the next item fits (review 4). Option lists in an instruction keep each separator dot with the word before it (他 · 她 · 我). 田字格 14 mm, 12 to a row full width, 5 in a column. Full-width items with three or more sub-items may break between sub-items (English questions and labelled text panels count as parts, run 4); a framed speaking model never breaks. A scene or inset picture in a full-width item stands at the right of the body, the body at the narrower measure beside it (run 4, §0e). Labelled text panels (`passages`): paper-2 ground, label Kai in deep, never break. English answers: ruled lines, 0.3 mm mid-grey, 7 mm apart. Picture option chips close up to a 1.5 mm gap to stay on one row, else balanced rows (run 6); every tile, chip and picture-card set balances its rows, none alone on a row (run 6b). A wide exercise picture prints at the item's body width (171 × 76 mm), or beside its sub-items where the planner sets it (`wside`, run 6); a wide picture above a picture-beside-body row is a part of its own. A 3–4-question 读后 never splits. | Same. 方格 9 mm, 19 to a row full width. | 3–4.5 pages |
| **活动 Activity** | Tint box: title band; numbered steps (plain numerals) with the `inset` picture at the right; `say_model` bubble; `minimum` strip. Breaks only if 120 mm or more (§4.2a). | Same; steps in two columns. | 0.4–0.55 page |
| **说一说 + 这一课我会** | Side by side only when both fit a column and their measured heights are within 30 mm; otherwise stacked full width in content order: the speaking model unframed (avatar, model Kai with ruby, English), then the I-can checklist unframed, statements two to a row (left, right), the closing line with its 田字格 strip under them. | Same. | 0.6–0.9 page |
| **带回家 Take home** | One table, full width: Day (sun with the number) · 听说 · 读写, header bars in accent and deep; each cell `task_zh` + `task_en` + a tick box; ring rules between rows, no outer frame; rows never split; the header row repeats on a new page. No cross-reference chip. | Same. | 0.6–0.9 page |
| **拓展 Extension** | No frame. The ink section bar, then: extension cards (same anatomy as core), the radical corner panel (§7.2), 拓展阅读 Reading (text two-thirds + `inset`; 读后 unframed, two questions a row), 拓展写作 Writing (task, scaffold and the first two rows of 12 田字格 kept together; up to 10 rows in all where the planner fills the unit's last page; then 写不完的，写在练习本上 as an English note with the Chinese quoted in Kai). Every later page: ▍拓展（续） in the running head. | Same, no radical corner; every 拓展阅读 has a picture (U6 and U8 at the scene size, 88 × 66 mm, review 4); task, scaffold and the first three rows of 方格 kept together; up to 14 rows of 20 in all where the planner fills the last page; then the line about the exercise book. | 2–3 pages |

Kind-specific exercise layouts from round 1 still apply inside these boxes (listen-point tiles, match shuffle from `render_r5.student_pairs`, fill-blank 田字格 for one-character answers, choose with （　　）, true/false 对/不对 boxes, `listen_answer` avatars and icons, `find_radical` tiles + writing row, `translate` with a speech icon and no line in Book 1); see §12.

---

## 9. Illustration size classes

All at 300 dpi (1 mm = 11.811 px). Pixel sizes are minimums; generate in the right aspect and upscale.

| Class | Book 1 print size | Pixels | Aspect | May sit | Book 4 |
|---|---|---|---|---|---|
| `cover` | 136 × 136 mm arch window | 1606 × 1606 | 1:1 | Cover only | same |
| `opener` | 216 × 120 mm, bleeds top/left/right (≤ 40 % of the page; never more than half) | 2551 × 1417 | 9:5 | Top of the unit's first page | 216 × 108 mm, 2551 × 1276, 2:1 |
| `wide` | 180 × 80 mm (full text width) | 2126 × 945 | 9:4 | Exercise pictures a child must point into, big group scenes, the front-matter line-up, and a 课文 scene with more than six people or things to find (Book 1: U2, U8), set full width above the text | same, rarely |
| `scene` | 88 × 66 mm (one column) | 1039 × 780 | 4:3 | 课文 (top of the outside column), culture pictures that carry content, the U4 body figure in vocabulary. A 课文 scene is never more than a third of a page. | same (photo-style allowed) |
| `inset` | 57 × 43 mm (one third) | 673 × 508 | 4:3 | Right third of recite, culture, activity, 拓展阅读; dear student; back-matter review | same |
| `spot` | 30 × 30 mm | 354 × 354 | 1:1 | Radical corner; the review box's right end | not used (no radical corner) |
| `card` | 26 × 26 mm; also an 11 mm thumbnail in vocabulary rows | 307 × 307 | 1:1 | Listen-and-point rows (six to a row), tone cards, vocabulary thumbnails | **none in Book 4** |
| `icon` | 16 × 16 mm | 189 × 189 | 1:1 | Above a listening option | rarely |
| `avatar` | 13 mm circle | 154 × 154 | 1:1 | Dialogue speaker column; name options | Book 4 dialogue uses names only; avatars optional |

Rules:
- **Slots the fill planner changes** (layout review 3): an opener may be cut by up to 25 mm (Book 1) / 20 mm (Book 4), equally top and bottom, so every opener is composed with its figures inside the central band (Book 1 2551 × 1122 px, Book 4 2551 × 1039 px); an `inset` may be printed one size up at 88 × 66 mm (generate at least 1039 × 780 px). Which slots change can differ from render to render (review 4 moved Book 1's enlarged insets), so the prompt packages ask for every culture, activity, recite and 拓展阅读 inset at 1039 × 780 px. A picture-card strip may print smaller (down to 18 mm, review 4); its art stays 307 × 307 px. Each such slot is recorded in the manifest (`slot_mm`, `slot_px`, `slot_note`) and on its placeholder; the render prints the list and warns when the manifest is out of date.
- Every picture an exercise depends on stays (cards, the U2 family picture, review people, option icons, avatars).
- Decorative pictures may be dropped where the denser page has no room; the manifest lists what was dropped (`dropped_in_v2`).
- **Book 4:** fewer, more mature pictures — cover teen, eight openers, a `scene` per 课文 only where it helps (in the series' ink-and-wash style, §12; a licensed photograph only for the two real sites in Unit 4), culture pictures (`inset` or `scene`), optional recite and 拓展阅读 insets; no picture cards, no avatars by default. Its own manifest, cast sheet and prompt package in `book4/`, same placeholder and swap mechanism.

---

## 10. Page-count targets and budget

**First targets (round 2 brief): Book 1 12–14 pages a unit, Book 4 10–12.** Round 1 Book 1 was about 30 a unit and 265 in all. **They are not met, and are revised here to what the content measures** (render of 20 Dec 2026, after the review fixes DB-01 to DB-08):

| | Front | Units 1–8 | Back | Book |
|---|---|---|---|---|
| Book 1 · 启蒙 | 6 | 15, 16, 17, 17, 18, 18, 19, 20 | 10 | 156 (round 1: 265; first round-2 proof: 152, whose cards ran up to 130 mm) |
| Book 4 · 高级 | 5 | 15, 15, 16, 16, 16, 16, 18, 17 | 13 | 147 (first round-2 proof: 151) |

**Revised targets: 15–18 pages a unit in both books.** Measured on the round-2 render: Book 1 150 pages, Book 4 145. **Layout round 3 (20 Dec 2026, every page filled, §4.2): Book 1 145 pages (front 7; units 14, 16, 15, 15, 16, 17, 17, 18; back 10), Book 4 151 (front 5; units 16, 16, 16, 17, 17, 17, 17, 18; back 12).** Mean blank at the foot of a unit page: Book 1 12.8 mm, Book 4 11.7 mm; no unit page more than 60 mm short; two pages in each book between 30 and 42 mm (Book 1: the 拓展阅读 picture held with its sub-head, a drawing box that cannot break; Book 4: a recite poem panel on the Unit 1 opener page, and the cards after the long Unit 8 recite). Book 4 grew by six pages: one card a row puts its 19 cards a unit on about 2.7 pages (every card a full row, three to six rows a page), and each unit's last page is now a full 拓展写作 grid rather than the end of a framed panel.

Where a unit's pages go (measured, Unit 4 of each book, in pages):

| Block | Book 1 U4 (17) | Book 4 U4 (16) | First budget B1 / B4 |
|---|---|---|---|
| Opener + review + recite | 2.1 (+ 0.6 slack: the 187 mm poem panel does not fit under the review) | 1.5 | 1.4 / 1.2 |
| Characters (cards + recognise) | 1.7 | 2.3 | 1.2 / 1.4 |
| Vocabulary | 0.85 | 0.7 | 0.85 / 0.45 |
| 课文 + 读后 | 1.4 | 1.0 | 1.1 / 1.2 |
| Culture | 0.8 | 0.9 | 0.6 / 0.55 |
| Exercises | 4.45 | 4.9 | 3.3 / 2.6 |
| Activity + speaking + I can | 1.3 | 1.1 | 0.65 / 0.45 |
| Take home | 1.0 | 0.9 | 0.55 / 0.35 |
| Extension (cards, radical corner, reading, writing) | 2.45 | 2.55 | 1.5 / 1.6 |

Why the first budget was short, block by block:
- **Exercises** (the largest gap, +1.2 / +2.3 pages): every writing box an item needs is printed at full size — Book 1's 14 mm 田字格 rows for every sentence and paragraph item, Book 4's 9 mm 方格 for sentence items and 120-cell paragraph items. These are the reason for a workbook page and may not shrink (§3.3, "never drop a writing box an item needs").
- **Character cards:** Book 1's cards carry ruby example sentences, three compounds and six trace boxes, so they measure 82–121 mm: three rows a page in Units 1–4, two in the later units, whose etymologies and sentences are longer. Book 4's etymologies run 3–6 lines; with trace boxes under the cell, rows are 55–94 mm, three or four to a page.
- **Extension:** extension cards are full cards (§7.2, John's "rainbow stroke order on all character cards"), plus a reading and a writing grid (Book 4: 200 cells).
- **Take home and I can** in Book 1 carry ruby pinyin over every task line.
- **Page-end slack** is about 1.1 pages a unit in both books (16–17 pages in each book), mostly where an unbreakable card row, poem or exercise item does not fit the space left; headings never end a page.

What was done, in order of yield: front matter flows (8 → 6 pages in Book 1); Book 1 cards in Units 1–4 three rows a page (27 mm cell, 12 mm trace boxes, labels inline, per-card variant by measurement); Book 4 card rows from 75–130 mm to 55–94 mm (trace boxes under the cell, English etymology beside it); recite follow-along may break from its poem; review and follow-along prompts as grids; speaking + I-can may break between statements; the appendix follows the book review without a page break. Kai sizes (§3.3) and writing boxes are unchanged.

To go lower, these are the remaining levers, each a decision for John, not for design: drop the four empty trace boxes on Book 1 cards (keep two trace glyphs), print Book 1 exercise answer rows at 12 mm instead of 14 mm, print extension cards as a compact table without the rainbow cell, or cut Book 4's 200-cell writing grid to 120 cells.

## 11. Front and back matter, placeholders

**Front matter** (layout round 3: the contents is a page of its own straight after the imprint and never splits; then the sections flow, headings kept with their content, the pinyin page before the instruction characters so the pages pack whole: Book 1 7 pages, Book 4 5; the dear-student Kai is set in two columns with its picture beside the English note, not wrapped into the Kai): cover (§6) · imprint · 认识一下 Meet the children (`wide` line-up, names in Kai under each figure) with 亲爱的同学 Dear student on the same spread (`inset` picture; paragraphs Kai 14 with ruby in Book 1) · 怎么用这本书 Conventions (table: icon · zh · pinyin · en; after the content's own rows, four key rows the layout adds for its own marks: the 听说 and 读写 tags with their pill graphics, the key-character anchor and the must-know star) · 拼音和声调 Pinyin and tones (Book 1; four `card` tone pictures in a row plus the neutral-tone cell, tone marks drawn as 20 × 10 mm strokes) · 题目里的字 instruction characters (Kai in a 12-column grid of 13 mm cells, pinyin under each) · 目录 Contents (one row per unit: number circle, titles, core characters as Kai chips). Book 4 omits the pinyin page and the line-up unless its manifest has one.

**Back matter:** 复习 Book review (`inset` picture inside the review box, at its right; read_chars grid, recite index, character recall, vocabulary review, I-can), then 附录 Appendix (`build_backmatter.py` tables: core, extension, recognise characters, vocabulary index, poems, radical corners, totals) in compact two-column tables, Kai 12 (B4 10.5), headers Hei on tint2. `s_support_index` is not printed.

**Placeholders and image swap** (round 1, kept): the renderer looks for `bookN/images/<id>.png`. Found: placed in its box (`object-fit: cover` for cover, opener, wide, scene, inset; `contain` for spot, card, icon, avatar); `alt` = `alt_zh / alt_en`. Missing or unreadable: a box of the exact printed size, tint ground, 1 pt dashed deep border, picture glyph, and the id, pixel size and one-line brief (8 pt; boxes under 40 mm show id and size at 6 pt, the brief in the HTML tooltip). The id breaks only after an underscore, and in a narrow box is set small enough (not under 3.6 pt) that its longest part fits (review 4). The appendix tables keep their first two and last two rows together; the first page of the book review and of the appendix has no running head (review 4). In the HTML an `onerror` swaps in the same placeholder. Reused images (avatars, cards, thumbnails) are one file each.

---

## 12. Illustration style rules (carried from round 1 §5) and implementation notes

**Style** (`global_style` in each manifest is the exact prompt text). **Changed 19 Dec 2026 at John's request** ("too much AI smell … minimalist style, fit arts of chinese textbook with somewhat chinese traditional painting vibes"); the round-1/round-2 gouache picture-book and editorial styles are withdrawn. The page layout, size classes and picture ids do not change with it.
1. One style for the whole series: a minimalist mainland Chinese textbook illustration with the quiet feel of ink-and-wash painting (水墨淡彩, 白描): brush-ink outlines of varying thickness, very few details, flat pale washes of traditional mineral colours (soft indigo, pale ochre, cinnabar red, celadon green, light ink grey) on rice-paper white, a lot of empty space (留白), backgrounds of a few strokes or none. Book 1's exact text:

   ```text
   Minimalist illustration in the style of a mainland Chinese primary-school textbook, with the quiet feel of Chinese ink-and-wash painting (水墨淡彩, 白描): confident brush-ink outlines that vary in thickness, very few details, simple rounded shapes, flat pale washes of traditional mineral colours (soft indigo, pale ochre, cinnabar red, celadon green, light ink grey) on plain rice-paper white, lots of empty space (留白), backgrounds suggested with a few strokes or left blank. Children drawn simply and naturally, about five heads tall, small calm features, dot-like eyes, no blush gradients. Hand-painted, printed-book look; not digital, not glossy.
   ```

   Book 4 uses the same text with one change, "Teenagers drawn simply and naturally, about seven heads tall" in place of "Children drawn simply and naturally, about five heads tall". Books 2–3 take Book 1's text with the age of their readers. Style negative (in every illustration negative prompt; `style_negative` in each manifest):

   ```text
   soft watercolour blur, airbrush, glossy digital painting, smooth gradients, 3D shading, rim light, bokeh, highly detailed background, cute big-eyed cartoon, anime, chibi, pastel kawaii, generic AI illustration look
   ```

   Exceptions, kept on purpose: Book 1's three option icons keep their monochrome line-drawing `icon_style`; Book 4's two real sites (`b4_u04_opener` the Great Wall, `b4_u04_culture` the Terracotta Army) keep `photo_style`, and a licensed photograph is preferred for them.
2. People: simple, natural proportions, small calm faces, no chibi or anime, no big eyes, East Asian features drawn with the same care as every other face, never caricature; varied skin tones as the cast sheet says.
3. Setting: Melbourne, now. Saturday Chinese school in a borrowed primary-school building; ordinary suburban homes; Chinese family life as it is. No stereotype props (conical hats, queues, decorative fans and gongs, Japanese or Korean dress or architecture in Chinese scenes).
4. Spring Festival falls in Melbourne's summer: summer clothes, light evenings, no snow anywhere.
5. Classical poems: period dress and buildings of the poem's dynasty; the poet shown respectfully.
6. No writing in pictures: no letters, numbers, characters, pseudo-characters, logos or signage. Couplets, red packets, blackboards, books and name cards are blank.
7. One clear focus, readable at the printed size (now smaller: compose for the class in §9), faces toward the viewer or each other.
8. Facts: every picture obeys its manifest `must_show` / `must_not_show`; counts, colours, who is present come from the text.
9. Answer safety: a picture never shows the answer to an item whose source is not the printed text beside it (listening scripts, pair work, personal answers, blanks, listen-and-point labels). 课文 and 拓展阅读 scenes illustrate their text faithfully; each such case is listed under `answer_exposure`.
10. Animals accurate and kind; the Chinese dragon long, serpentine, four-legged, wingless.
11. Consistency: recurring people use the fixed descriptors in `bookN/CHARACTERS.md`, generated from reference sheets first.

**Implementation notes from round 1 that still hold** (layout engineer):
1. Ruby (layout round 3): WeasyPrint has no ruby layout. One pinyin word is an inline-block (`span.rw`) of two blocks: the pinyin (`span.rt`, condensed in its own style attribute where needed, negative side margins equal to its overhang so it never widens the word) over the characters (`span.rb`, natural width). Space between words, where neighbouring pinyin would touch, is an empty inline-block `span.rgap` at the word boundary. Words are found from the content's pinyin with `textbooks/pinyin_align.py`; widths from Andika's metrics (§3.3).
2. Match items use `render_r5.student_pairs` order so every student page agrees.
3. `fill_blank` draws one 田字格 for a one-character answer (answer read for length only, never printed), otherwise a 3-character underline.
4. `find_radical` has no typed radical field, so options print as character tiles with a writing row.
5. No item titles (§5.3): `KIND_LABEL` is gone; `label_zh` is not printed as a title line.
6. Recite lines never wrap; size steps with the longest line.
7. An item's head (number, tags, instruction, English) never ends a page. Listen-point, match and draw-label items are kept whole unless the fill planner allows a break (between rows of picture cards or match rows; a match table never leaves its last row alone).
8. Top-position radicals (艹 ⺮ 宀 亠 冖) are lowered .3 em in the radical-corner circle.
9. The paper colour is for screen only; print relies on the stock.
10. Renders are deterministic (byte-identical HTML on a re-run).
11. Line breaks (round 2 fixes, 19 Dec 2026): a closing quote followed by an opening quote or a Chinese character gets a zero-width space after it, so “春”“门” can break there (UAX 14 gives no break around quotation marks) and the quote stays at the line end. In ruby text the characters of one pinyin word (the spaces in the content's own pinyin) stay on one line, with .08 em between words (plus the .03 em each ruby already has), so 中/文 never splits and neighbouring pinyin never runs together.
12. Vocabulary columns are sized from the content: the word column from the longest word (1 em a character) plus star and swatch, the pinyin column from the longest pinyin (measured), wrapping at its spaces so the English keeps at least 26 mm.
13. `measure()` lays out, once per render, every card, every narrow exercise item, the culture, activity, review, speaking and I-can boxes and the recognise and radical panels; the numbers decide card heights, item pairing, box break rules and the planner's moves. Deterministic.
14. The opener's title cell is fixed-width and never wraps; the title steps down from its §3.3 size only when its characters would not fit. The core-character chips wrap under it.
15. Recite: the poem panel never breaks and its header stays with it; the follow-along steps may go to the next page. Anything that may break across pages (review say-prompts, 读后, I-can rows, exercise rows) is a table of two cells a row, never a CSS grid or multi-column box (WeasyPrint fragments those badly).
16. Each run checks the PDF and prints: pages per unit; headings left at a page foot (§4.2); lines or pictures past the bottom margin; lines wider than their box by more than 1 mm (sideways overflow); the tallest character card and every card over its book's limit; card heights and ruby statistics; and the **page fill**: the blank depth at the foot of every unit page, with each page still more than 30 mm short and what the next page starts with.
17. The fill planner (§4.2) runs before every full render and writes `bookN/layout_plan.json`. `--units` skips it (proofing aid).

**Accessibility and print:** contrast as §2; information never by colour alone (except U3 colour words, which also carry the word); `lang="zh-Hans"` on Chinese, `lang="zh-Latn-pinyin"` on pinyin, `lang="en-AU"` on English. CMYK conversion at the printer; 300 dpi images; uncoated 120 gsm warm white inside pages; cover on coated stock with the gradient printed full bleed.

---

## 13. Ages across the series

**John's ruling (19 Dec 2026).** The recurring cast ages about one year per book. Faces, hair and signature colours never change; height, proportions and clothes mature with the reader (Book 1 about five heads tall, Book 4 about seven). Each book has its own reference sheets, derived from Book 1's: attach Book 1's sheet for the same person and ask for "the same person, N years older". **Where a book's text states an age, the text wins**, even where that breaks the one-year step (Book 4's 15 is the text's).

| Book | 明明 Mingming | Where the age comes from | The rest of the cast |
|---|---|---|---|
| 1 · 启蒙 | 8 in Unit 1 → 9 by Unit 8 | Text: 我今年九岁了 (U8 课文, New Year's Eve) | 小红 and 文文 about the same; 哥哥 about 12; 小明 about 3 |
| 2 · 初级 | 10 | Text: 我叫明明，今年十岁 (Book 2 课文 and speaking model) | Book 1's cast plus one year |
| 3 · 中级 | about 12–13 | Text silent: one year a book, rounded up for a Year 5–6 reader | Book 2's cast plus one to two years |
| 4 · 高级 | 15 | Text: 我叫明明，今年十五岁 (U5 课文, the bookshop letter) | 小红 15, in the same class (design decision, see the question below); 哥哥 about 19; 小明 about 10; adults Book 1's plus seven years |

Content questions for John (the pictures change nothing until he answers):

- **Book 4 Unit 5, 小红 13 or 15?** The U5 课文 has 明明 say 今年十五岁, and the cast sheet puts 小红 in his class; the U5 activity's model line has 小红 say 我叫小红，今年十三岁. By the rule above the text wins, but the text says two things. Book 4's pictures draw her at 15 for now (her descriptors say 15). If John keeps her at 15, the activity line becomes 十五岁 (a content edit, his to make); if he makes her 13, her descriptors and `ref_b4_xiaohong` are redrawn younger (no picture id or size changes).
- **Book 1 Unit 8, 小红 10?** An extension card's example sentence says 明明今年九岁，小红今年十岁, which makes 小红 a year older than 明明; Book 1's cast sheet has her about 8–9 and a little shorter than him. The pictures keep her at 8–9 unless John says the sentence is canon.
