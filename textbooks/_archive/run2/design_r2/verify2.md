# Design round 2 · independent verification of the fixes (Books 1 and 4)

**Checker:** independent; I wrote none of this work. **Date:** 20 Dec 2026.

**Scope:** read only. Nothing in the repository was changed and no git write was run. The only git command used was `git show HEAD:…` to read the HEAD manifest.

**Material read:**
- `DESIGN2_BRIEF.md`
- `review2.md`
- `fixes2.md`
- `textbooks/design/`, as it now stands: `render_design.py`, `DESIGN_SYSTEM.md`, `README.md`, and `book1/` and `book4/` (manifests, `prompts.csv`, CHARACTERS, the PDFs and the HTML)
- The Gemini sheet pack in `/mnt/project-files/textbooks-design/book1-gemini-sheets/`
- `content_b1.json` to `content_b4.json`, for the ages

**How I checked:**
- **Paging.** I rendered pages with pdftoppm into `/tmp/v2` and looked at every page of:
  - Book 1 front matter (pp. 1–6), Unit 1 (pp. 7–21) and Unit 6 (pp. 90–107);
  - Book 4 front matter (pp. 1–5), Unit 1 (pp. 6–20), Unit 7's last pages (pp. 115–117), Unit 8 (pp. 118–134) and the back matter (pp. 135–147).
  - I then went back to every page the fix log names.
  - I also scanned all pages of both books at 30 dpi to see how far down each page the content reaches.
- **Root causes.** Where a defect had a cause I could test, I laid out small extracts of the real HTML in WeasyPrint under `/tmp`. I also made two full test renders of the existing HTML with a CSS override added: `/tmp/v2/b1_both.pdf` and `/tmp/v2/b4_olfix.pdf`. Every fix below that says "tested" was checked this way.

---

## 1. DB-01 to DB-08: are they resolved?

| # | Finding | Status | Where I checked |
|---|---|---|---|
| DB-01 | Text out of its box after quotes | **Resolved** | B1 p. 8 (你 / 好 cards); B1 p. 129 (recite step 2, 诗里有“春”“门”“新”“岁”, now wraps); B4 p. 38 (解 card). The fix log gives p. 124 for the recite step; it is now p. 129 (DC-V7). |
| DB-02 | Vocabulary word runs into its pinyin | **Resolved** | B4 p. 56 (丝绸之路); B1 p. 131 (新年快乐, 4 characters + ★); B1 p. 9 (Zhōngguórén). No collisions. |
| DB-03 | Headings left at a page foot | **Resolved** on every page I paged | No block header, 拓展阅读 or 写一写 sub-header, activity band or 说一说 card sits at a page foot. |
| DB-04 | 部首 radical set in Hei | **Resolved** | 300 dpi crops, B1 p. 8 and B4 p. 8: the radical (巾 and the others) is in UKai; 部首 and N画 stay Hei labels. |
| DB-05 | Ruby splits words; pinyin runs together | **Resolved as asked, but it caused V-01** | Word groups hold together (B1 pp. 3, 8, 129) and neighbouring pinyin words no longer touch. But there is now no line-break opportunity between word groups, so Book 1 ruby text can no longer flow beside a floated picture (V-01). |
| DB-06 | Page budget | **Partly** | Targets were revised as asked, but two layout bugs still cost pages (V-01, V-02). The case the fix log says it fixed (B1 U4 recite) is not fixed: B1 p. 56 is still 63 % empty. "Units 1–4 now three card rows a page" holds only for Unit 4 (p. 58); Units 1–3 still set two rows (pp. 8, 24, 40, which are 28–38 % empty). See V-02 and V-05. |
| DB-07 | Near-empty page | **Resolved** where named | B4 pp. 137–138: the closing line now stays with the last I-can row. B1 p. 18: the I-can closing line and its 田字格 sit with the last statement. A new near-empty page has appeared: B4 p. 117 (V-03). |
| DB-08 | Unit titles wrap mid-word | **Resolved** | B4 p. 21 (媒体和流行文化) and p. 84 (跨文化身份) are one line each. |

---

## 2. Findings

### D-A
None.

### D-B: fix before delivery

#### V-01 · Book 1 ruby text cannot sit beside a floated picture: empty bubbles, empty framed boxes, text pushed past pictures
Since DB-05, `zh()` emits each pinyin word as a `nw pw` span. The spans follow each other with no character between them, so WeasyPrint finds no break point between words when it shortens a line to clear a float. The whole line is pushed below the picture.

Visible damage:
- **B1 p. 10.** The first 课文 bubble (王老师) is a 45 mm-tall empty tinted box beside the scene, with its text at the bottom.
- **B1 p. 11.** 小红's bubble has an empty band at the top.
- **B1 p. 11, culture.** The 文化 box at the foot of the page holds only the floated picture and an empty left column (about a quarter page). All of its text starts on p. 12.
- **B1 p. 94.** The same empty bubble (小红妈妈).
- **B1 p. 96.** Culture text starts only below the picture.
- **B1 pp. 21, 106, 125.** 拓展阅读 text starts below the inset picture, leaving 25–35 mm empty beside it.

Book 4 has no ruby and wraps correctly (B4 pp. 10, 11, 123, 124).

*Fix (render_design.py, `zh()`).* Join the word groups with a zero-width space, so each word boundary is a break opportunity. Words still never split inside, because each group stays `nowrap`.

```python
html = '\u200b'.join(word_group_spans)   # i.e. '…</span>\u200b<span class="nw pw">…'
```

Do not put a ZWSP before a group that starts with closing punctuation. Punctuation is already inside the preceding group, so the 标点禁则 still hold.

*Tested:*
- The U1 课文 extract wraps beside the scene, and the empty bubble is gone.
- With V-02 also applied, the existing Book 1 HTML lays out in **150 pages instead of 156**.
- Unit lengths become 15, 17, 16, 17, 16, 17, 18, 18 (was 15, 16, 17, 17, 18, 18, 19, 20).
- B1 p. 11's culture text now sits beside its picture.

Re-run `layout_report`'s overflow check after the change.

#### V-02 · Recite follow-along steps cannot leave the poem: WeasyPrint's default list rule blocks the break
WeasyPrint's built-in stylesheet has `ol, ul { break-before: avoid }`. `ol.steps.follow` is the first child of `.rp-foot`, so that avoid passes up to the boundary between the poem panel and its steps. The whole recite block then moves to the next page, although the poem panel alone (130 mm) fits.

This is the exact case DB-06 item 3 was meant to fix, and it is still open:
- B1 p. 56 is 63 % empty (only the end of the review).
- The recite sits whole on p. 57.

The same rule affects every block whose first content is an `ol` or `ul` (I-can lists, activity steps, stem lists).

I reproduced it with only a spacer in front: the recite is pushed at 100 mm of prior content, where 135 mm of space was free.

*Fix (CSS in render_design.py).* Near the top of the stylesheet, add:

```css
ol, ul { break-before: auto; page-break-before: auto; }
```

*Tested:* the poem panel stays on the first page and the steps move on. Alone this saves 1 page in each book (B1 155, B4 146). Together with V-01, Book 1 is 150.

#### V-03 · New near-empty page: B4 p. 117
Page 117 holds only the last two rows of the Unit 7 拓展 writing grid and the frame's foot, about 7 % of the page. The grid runs 11 rows on p. 116 and 2 on p. 117. The near-empty page is still there after V-02 (`b4_olfix.pdf`).

*Fix (render_design.py).*
1. Add a check to `layout_report`: flag any page whose only content is writing-box rows, or that is less than 15 % filled, and print the page and unit.
2. For the unit-final 拓展 写一写 (`b_extension`, where `nbox = math.ceil(200 / per) * per`), on a second pass trim the grid by the spilled rows (here 2 × `per`).
3. Add one line under the grid:

```text
写不完的，写在练习本上。 Finish in your exercise book if you need more room.
```

Alternative: keep all 13 rows by gaining 17 mm on p. 116. Set the two scaffold lines as one flowing paragraph, and the 读后 questions in one column at 8 pt English. The trim is the safer, deterministic fix.

#### V-04 · Front-matter table rows split across pages
- **B1 pp. 4 → 5.** The "How to use" row 核心与拓展 héxīn yǔ tuòzhǎn sits alone at the foot of p. 4 with an empty description cell. Its description starts p. 5 with no label.
- **B4 pp. 4 → 5.** Contents row 6 (跨文化身份) is split: the poem line 九月九日忆山东兄弟 stands alone at the top of p. 5, without its unit number or title.

*Fix (CSS).*

```css
table.conv-t tr, table.toc tr { break-inside: avoid; page-break-inside: avoid; }
```

The take-home table (`table.home tr`) already uses this rule.

#### V-05 · The revised page targets rest on a wrong cause; the README and DESIGN_SYSTEM §10 should state the real numbers
The fix log and DS §10 revise the targets to Book 1 15–20 a unit (about 155) and Book 4 15–18 (about 147). They give the reason as "done as far as the Kai sizes allow", with writing boxes and long cards named as the causes.

That is not yet true:
- V-01 and V-02 are layout bugs, not content. Fixing them alone brings Book 1 to **150** and Book 4 to **146**, with no size change.
- After those fixes there is a further measurable lever: **Book 1 card rows in Units 1–3.**
  - The rows are 85–87 mm. With the 13 mm header, three rows need each row ≤ 83.5 mm.
  - So pp. 8, 24 and 40 carry two rows and are 28–38 % empty. That is about 0.3 page a unit, or about 1 page in the book.
  - Unit 4 already gets three rows (p. 58).
- The fix log's "Units 1–4 now three rows a page" is wrong for Units 1–3.

*Fix:*
1. Apply V-01 and V-02 and re-render.
2. In Units 1–3, take 3 mm off each card row, so all four card rows of a unit fit on one page:
   - set the trace boxes to 11.5 mm in cards only;
   - or set the 组词 English inline at 7.5 pt;
   - keep the cell at 27 mm and the numbers at 7.5 pt.
3. Make `layout_report` warn when a Book 1 card row is over 83.5 mm.
4. Restate DS §10 and the README from the measured result. I expect Book 1 to land at about 149–150 pages (15–18 a unit) and Book 4 at about 146 (15–18).
5. Keep the block-by-block breakdown. Name the writing boxes (about 4.5 pages a unit) as the main content-driven cost, and list the remaining layout slack (§3 below) as decisions for John.

#### V-06 · John's Gemini sheet pack no longer matches the Book 1 manifest (ids and aspects)
Against git HEAD (267c492, round 1), the current Book 1 manifest:
- drops 2 ids (`b1_u05_text_spot_birds`, `b1_u05_text_spot_fish_bug`);
- changes the pixel aspect of 22 of 113 pictures;
- changes the print size of nearly all of them.

These are round 2's documented density changes (`changes_v2`, `dropped_in_v2`), not the style fix. The style fix itself changed no id, size or aspect. Book 4's manifest is new and has no HEAD to compare with.

The 22 aspect changes:

| From | To | Pictures |
|---|---|---|
| 4:3 | 9:5 | 8 (the openers) |
| 5:3 | 4:3 | 6 |
| 5:3 | 9:4 | 5 |
| 4:3 | 1:1 | 2 |
| 1:1.40 | 1:1 | 1 (the cover) |

The problem: the Gemini pack John is generating from now (`sheets.json`, `SHEET_PROMPTS.md`) was built from the HEAD manifest.
- It asks for 4:3 opener panels and 5:3 scene panels.
- It includes the two dropped spot pictures.
- `crop_sheets.py` centre-crops to whatever manifest it is given. Against the current manifest it would:
  - cut about 26 % of the height off every 4:3 opener (to 9:5);
  - cut about 20 % of the width off the 5:3 scenes (to 4:3).

  Heads and hands near the edges could be lost.

*Fix (outside `textbooks/design/`; for the channel to do).*
1. Rebuild the pack from the round-2 manifest: `build_sheets.py book1/illustrations/manifest.json OUT`.
2. Take each sheet's panel shape from each id's `pixel_size`: openers 9:5, scenes 4:3, wide 9:4, cards and avatars 1:1.
3. Drop the two spot ids.
4. Tell John which sheets he has already generated can be cropped safely and which should be redone.

---

### D-C: suggestions

- **DC-V1 · The Book 4 I-can closing line has no writing space.** "我最喜欢这一课的：" (B4 pp. 17, 131) and "这一册，我最喜欢的是：" (p. 138) end at the colon. Book 1 gives a 田字格 strip there. Add a 70 mm write line (`<span class="wline" style="width:70mm">`) or a 10-box strip.
- **DC-V2 · Remaining slack: decisions for John, not bugs.**
  - Book 1 exercise pages are 20–35 % empty at the foot: pp. 14, 16, 99 (35 %), and p. 100, where the left column is half empty because item 11's three answer grids cannot break. Fix: let `.ex` break between sub-items when an item is taller than 80 mm.
  - Book 4 p. 6 is 30 % empty after the opener and review, because the recite cannot follow.
  - B4 pp. 119–120 are about 30 % empty each, because the recite is then followed by a card row that misses by about 3 mm.
- **DC-V3 · Extension frames end half empty.** B1 p. 20 (about 25 %) and p. 124 (about 50 %): one card row, then the radical corner or the next card does not fit. Set the radical corner in the free cell of the last card row (it already does this on p. 20) and let the 拓展阅读 sub-header follow in the frame.
- **DC-V4 · DC-02 still open.** B1 p. 13: item 5's seventh 田字格 sits alone on a second line, and item 8 splits across pp. 13–14.
- **DC-V5 · DC-03 persists in a smaller form after V-01.** The bubble ground of the first 课文 turn still runs under the scene picture (tested render).
- **DC-V6 · B1 p. 15, item 12.** In (2)–(4) the speech icon sits on its own line with the sentence below; in (1) the sentence sits beside it. Give `.stem` icons `float: left`, or set the ruby line inline with the icon.
- **DC-V7 · The fix log's Book 1 page numbers are stale after p. 120.** It says p. 124 for the recite step and p. 127 for the U8 vocabulary; these are now pp. 129 and 131. Refresh them after the V-01/V-02 re-render.
- **DC-V8 · Content notes for John, not design.**
  - `content_b4.json` U4 extension vocabulary: 金 is glossed "gold; metal metal" (printed on B4 p. 56).
  - Cast: Book 2 has a new classmate 小文 aged 8, while Book 4 CHARACTERS names 小红's older sister 小文.
  - Book 3 has 爷爷 at 七十岁 (U2 reading) and 八十岁 (U3 reading). These are unnamed narrators' grandfathers, so this is only a consistency note.
- **DC-V9 · Book 4 PDF timestamp.** The Book 4 PDF (00:39) is older than its HTML (00:44). That matches the fix log's `--html-only` idempotence re-run. My WeasyPrint layout of the HTML with only the V-02 CSS added gives 146 pages against the PDF's 147, consistent with that override. A final full render after the fixes will settle it.

---

## 3. Density (point 5): textbook or poster, and is the remaining length needed?

**It reads as a textbook.** A Book 1 page carries:
- two card rows with stroke cells, etymology, 组词, 例句 and trace boxes;
- or a two-column zebra vocabulary table;
- or two columns of exercises with 田字格.

The openers are 120 mm. Pictures are small insets (57 × 43 mm) or 26 mm cards. Book 4 is denser still: three-column vocabulary, script-style dialogue and full-width prose. Neither book looks like a poster.

**Where space is still wasted** (current PDFs, measured):

- **Book 1:**
  - p. 10 and p. 94: empty first bubbles (V-01).
  - p. 11: empty quarter-page culture frame (V-01).
  - pp. 21, 106, 125: empty space beside 拓展阅读 pictures (V-01).
  - p. 56: 63 % empty (V-02).
  - pp. 8, 24, 40: card pages 28–38 % empty (V-05).
  - p. 17: the left column is empty under the activity, because the speaking card could not start there (fixed in the V-01 + V-02 test render).
  - pp. 14, 16, 99, 100: 20–35 % empty at exercise page feet (DC-V2).
  - p. 124: extension frame 50 % empty (DC-V3).
- **Book 4:**
  - p. 117: 93 % empty (V-03).
  - pp. 6, 119, 120: about 30 % empty each.
  - p. 5: front matter 79 % empty.
- **Unit-end pages** are 45–55 % empty in most units (B1 pp. 54, 71, 89, 107, 126; B4 p. 20). That follows from every unit starting on a fresh page with a full-bleed opener, which is a reasonable rule to keep.

**The revised targets.** The writing space is real and right for the learners:
- 田字格 at 12–14 mm in Book 1 and 10 mm boxes in Book 4;
- Book 4 extended writing of 10–16 sentences.

That space explains why Book 1 cannot reach 12–14 pages a unit: about 4.5 pages a unit are exercise and writing space. But the current numbers (Book 1 156, Book 4 147) still include layout waste:

| Change | Book 1 | Book 4 |
|---|---|---|
| Current PDF | 156 | 147 |
| V-01 + V-02 (tested) | **150** (−6) | **146** (−1; V-01 does not apply to Book 4) |
| V-05 card rows ≤ 83.5 mm | about −1 | — |
| DC-V2 / DC-V3 slack, if John accepts the changes | about −2 to −3 | about −2 |

The honest targets are:
- **Book 1: 15–18 pages a unit, about 147–150 pages.**
- **Book 4: 15–18 pages a unit, about 144–146 pages.**

The present "Book 1 15–20, about 155" is set by bugs, not by content.

---

## 4. Manifests, prompts.csv and ages (point 3 of the brief)

**Style string.** Checked against `STYLE` / `STYLE_NEG` in the pack's `build_sheets.py`:
- **Book 1.** `global_style` is the exact string and `style_negative` is exact. `global_negative_prompt` contains `STYLE_NEG`.
  - All 110 picture prompts and all 8 reference-sheet prompts contain the exact style string. The 8 reference sheets start with it.
  - The 3 exceptions are the option icons (`b1_u05_ex02_icon_cat`, `…_puppy`, `…_fish`), which keep `icon_style` as documented.
  - All 121 negative prompts contain `STYLE_NEG`. No old style terms remain (gouache, picture-book, editorial, photorealistic, toddler proportions, manga, CGI and the rest).
- **Book 4.** `global_style` is the exact string with the teenager wording ("Teenagers drawn simply and naturally, about seven heads tall"), and "Children drawn" appears nowhere.
  - `style_negative` is exact. The 30 illustration prompts and the 5 reference sheets carry the style; the reference sheets start with it.
  - The 2 exceptions are `b4_u04_opener` and `b4_u04_culture`. They keep `photo_style` and `photo_negative_prompt`, as documented, so the old cartoon terms in their negatives are deliberate.

**prompts.csv.** Both files are QUOTE_ALL with CRLF line ends and the columns `id, size, prompt, negative_prompt`. Book 1 has 121 rows and Book 4 has 37. Every row's prompt equals the manifest prompt, and every id is in the manifest.

**Ids, sizes and aspects.**
- The style change itself altered none; the fix log's claim against the pre-change round-2 manifest is consistent with what I see.
- Against git HEAD, Book 1 differs by design in round 2: 2 ids dropped, 22 aspects changed, sizes reduced (see V-06).
- Book 4's manifest is not in HEAD. Count 32 plus 5 reference sheets, and every id is placed.

**Ages.** DS §13 and both CHARACTERS files agree with the content:
- Book 1 U8 我今年九岁了;
- Book 2 U1 今年十岁;
- Book 4 U5 我叫明明，今年十五岁.

The two open questions are correctly stated and left to John:
- Book 4 U5 activity: 小红 今年十三岁;
- Book 1 U8 extension example: 明明今年九岁，小红今年十岁.

Book 4's grandparents in extension readings are correctly marked as unnamed narrators'. Book 4's 小红's little brother at 10 comes from the U1 listening script (今年十岁). Consistent. See DC-V8 for two cross-book cast notes.

---

## 5. John's six points

| # | Point | Verdict | Evidence |
|---|---|---|---|
| 1 | Look at the original design | **PASS** | The cover, band colours, rainbow cell, ink extension frame and take-home track bars all come from the original (B1 p. 1, 18, 20; B4 p. 1, 17, 18). |
| 2 | Old cover, editable; band colour and one character; round-1 furniture kept | **PASS** | B1 p. 1 (朱, cinnabar, arch child placeholder `b1_cover`), B4 p. 1 (黛, aubergine). The band colour runs through circles, tabs, pills, zebra rows and folios. 第N课 circles, tags and follow chips are kept. |
| 3 | Kaiti for everything learnable; print faces only in titles and headings | **PASS** | 部首 radical now Kai (DB-04). 课文, cards, vocabulary, exercises, recite, take-home and I-can are all UKai (B1 pp. 7–21, B4 pp. 6–20). Hei appears only in tabs, labels, titles and running heads. |
| 4 | Rainbow stroke order on all cards, following the original | **PASS** | Every core and extension card in the pages checked (B1 U1, U6; B4 U1, U8) has the red-to-purple sweep with plain haloed numbers. |
| 5 | Pages too sparse; denser, smaller pictures | **PARTLY** | It now reads as a textbook. V-01 to V-05 still waste about 6–7 pages in Book 1 and 1–2 in Book 4. The revised targets are set above what the layout can reach. |
| 6 | Render Book 1 and Book 4 to compare | **PASS** | Both rendered as HTML and A4 PDF (156 and 147 pages); the comparison between the two ends is clear. |

---

## Result

**FAIL: 0 D-A, 6 D-B (V-01 to V-06), 9 D-C (DC-V1 to DC-V9).**

- DB-01, 02, 03, 04, 07 and 08 are resolved.
- DB-05 is resolved but caused V-01.
- DB-06 is partly resolved (V-02, V-05).

**Six verdicts:**
1. PASS
2. PASS
3. PASS
4. PASS
5. PARTLY
6. PASS
