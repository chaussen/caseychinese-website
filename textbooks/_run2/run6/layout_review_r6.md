# Layout review r6 · Books 1 and 4 after the language review and the run 6 layout pass

Reviewer: publication-layout reviewer (`textbooks/design/LAYOUT_REVIEWER.md`). I did not make these pages and I am independent of the layout engineer and the run lead. The review was read-only: no repo edits, no git, no renders. Model: Opus 5.5. Date: 22 Dec 2026.

Reviewed:
- `textbooks/design/book1/book1_design.pdf`: 150 pp, 22 Dec 02:20.
- `textbooks/design/book4/book4_design.pdf`: 167 pp, 22 Dec 02:18.
- The HTML beside each PDF.

For comparison: the last signed review, `run4/layout_review_r4c.md`, and the engineer's self-check, `run6/layout_fixes_r6.md`.

**Verdict: NOT SIGNED.** 0 L-A. 29 L-B: 9 are page fill inside the run-lead rule, and 20 are outside it, from 4 systemic causes. 10 L-C.

## Method

- **Every page looked at.** All 317 pages were rendered at 40 dpi and read as 12-up contact sheets. All pages were also rendered at 100 dpi, and the card pages, the new and changed items, and every page with a finding were read at 60–100 % scale. Details were checked at 200–600 dpi.
- **Ink measure (§6), on every page.** This covers foot white, the widest internal paper-white band, last ink per column, and text-block edges.
- **Extra scans:**
  - The gap between card text and the trace-row rule.
  - The x position of every 字源/记一记 label (`pdftotext -bbox`).
  - Lone tiles and cards on a row.
  - Latin or pinyin runs set in a Kai span (HTML).
- **Text checks.** `pdftotext` for curriculum wording and `（（`, and `pdffonts`.

## What the engineer's self-check claims, verified

- **Page counts and unit lengths.** These match: B1 is 14/17/16/17/17/17/17/18 pages a unit, and B4 is 18/17/19/18/19/20/19/20.
- **No page over 60 mm short mid-unit, in either book.** The former L-A pages are cleared: B1 p80, p131/133 and p140 (old numbering), and the B4 U6 card pages.
- **Remaining 30–60 mm pages.** They are exactly the engineer's list:
  - B1 p27 and p69.
  - B4 p24, p30, p41, p58, p107, p123 and p147.
  - Each ends at a block or item boundary before a unit that cannot split.
  - The widest internal white band on any unit page is 14.6 mm (B1 p27 and p63), so none reaches 16 mm.
  - The levers tried are as the engineer states.
  - All 9 are accepted under the run-lead rule.
- **Unit last pages.** All are at least 63 % full: B1 p38 is 65 %, B4 p23 is 63 % and B4 p59 is 65 %.
- **Opener pages.** These end within 31 mm.
- **B1 U2 item 12, the colouring task (p31).** It is correct:
  - The number, tag and instruction share one line, with the English under them.
  - The picture is 171 × 76 mm at body width, under the instruction.
  - The three steps are sub-items (1)–(3) with pinyin.
  - There is no writing row, and the item is whole on its page.
- **The extra items** (B1, 18 a unit; B4, 16–17):
  - No item head is left at a page foot.
  - Labelled panels never break (B4 p108).
  - English question lines are one weight.
- **Pictures printed smaller beside tiles** (B1 p113 desks, 109.7 × 48.8 mm; B1 p133 sequence, 100 × 44.4 mm):
  - Each makes one unbreakable row.
  - No text runs over a picture.
  - The "printed smaller" label is on the placeholders.
- **Equal card heights.**
  - Every card page has equal rows.
  - B4 p101 has three 67.7 mm cards (籍, 华, 侨).
  - The cc-flow card 侨 is the only one of its kind (L-C below).
- **Clean:**
  - No VCAA, VCE, "Level", "aligned", "F–10" or "study design" anywhere. The only hits for "level" are B4 glosses of 平.
  - No `（（`.
  - All fonts are embedded: 13 in B1 and 15 in B4. Kai is AR PL UKai CN and pinyin is Andika.

## L-A

None.

## L-B outside the run-lead rule (blocks the sign-off)

The causes below are in priority order. Each is one engine fix. None of the four is new matter from run 6, and most of the pages show the same thing in the run 5 render (`run6/before/`). The engineer's checks did not look for them, and r4c did not see them on the earlier content.

1. **Card text runs onto the trace row (B1, 6 cards; L12/L13).**
   - Affected: 她 p20, 几 p25, 头 p56, 菜 p92, 包 p104 and 岁 p139.
   - The last line of the card text column sits on the trace row's top rule, with a gap of 0.08 mm (one pixel at 300 dpi). On p104, "and 面包 encloses air." visibly rides the rule; at 600 dpi the letter feet merge with it.
   - **Rule:** keep at least 1.5 mm between the last line's full line box (descent included) and the trace row. A card that needs more grows the block's one height, or flows as cc-flow does.
   - Card 中 (p109) has 0.76 mm, so it passes.

2. **Four Book 4 cards with a different anatomy (L12).**
   - Affected: 娱 p38, 绸 p63, 适 p82 and 简 p94.
   - On these cards the head stands alone in column 1, and the 字源 block starts at the top of column 2. On p63 that leaves about 25 mm of white under the head.
   - On the other 148 cards, 字源 sits under the head in column 1. The label x positions show it: 34–35 mm against 85–86 mm.
   - **Rule:** 字源 always starts in column 1 and may break into column 2 with two lines kept. It is never pushed whole.

3. **Lone tile or card on a row (L18; B1, 4 items).**
   - p45, item 1: 一–九 and then 十 alone. Make it 5 + 5.
   - p95, item 1: seven picture cards, 6 + 1. Make it 4 + 3.
   - p95, item 2: six picture option chips, 5 + 1. Make it 3 + 3. The engineer's change 3 says such sets are balanced, but this one is not.
   - p131, item 2: four place tiles beside the map, 3 + 1. Make it 2 + 2.
   - **Rule:** row balancing covers every tile, chip and card set.

4. **Pinyin set in Kai's Latin (L10/L11; B1 pp. 32, 66, 95, 99, 117 and 131).**
   - Pinyin typed inside learner-Chinese spans prints in AR PL UKai's typewriter-like Latin, not in Andika. These spans are:
     - the draw-and-label word banks (pp. 32, 66, 117);
     - the loan-word options pīsà … hànbǎobāo (p95);
     - the menu (p99), whose drinks list ends with a bare "kělè";
     - the place tiles Běijīng, Box Hill, Mò'ěrběn and Xīnjiāpō (p131).
   - These are the only pinyin in the book not in the pinyin face.
   - **Rule:** Latin and pinyin runs inside a Kai span take the PY face (Andika) or, for English, ENB.

## L-B inside the run-lead rule (accepted)

| Book | Page | Short (ink) | Next page starts with |
|---|---|---|---|
| 1 | 27 | 44.7 mm | item 1 + family photo (123 mm) |
| 1 | 69 | 30.1 mm | 拓展 bar + 63 mm card |
| 4 | 24 (opener) | 30.7 mm | recite panel (poem, about 70 mm) |
| 4 | 30 | 32.6 mm | 练习 item 1 (about 45 mm) |
| 4 | 41 (opener) | 30.1 mm | recite panel |
| 4 | 58 | 52.9 mm | 拓展写作 keep unit (about 75 mm) |
| 4 | 107 | 33.9 mm | item 9 head + first labelled panel (about 60 mm) |
| 4 | 123 | 33.3 mm | 练习 item 1 |
| 4 | 147 | 34.5 mm | item 9 instruction + first grid |

## L-C (advisory)

- **B1 p140.** The U8 拓展阅读 picture heads p140, overleaf from its reading, above the 拓展写作 task. With real art it will read as the writing task's picture. A caption would tie it to the reading.
- **B4 p101, the 侨 cc-flow card.** It has its own anatomy, and its English note breaks mid-sentence from column 2 to column 3. It is readable; keep cc-flow rare.
- **B1 p113.** The A/B/C tiles leave about 40 × 60 mm of white under them, beside the smaller desks picture.
- **Carried: pinyin overhang.** Line-initial pinyin overhangs the text edge on B1 p4 (1.0 mm) and p77 (0.8 mm).
- **B4 p159.** The recto running head reads 附录 although the page opens with the Book Review continued.
- **Carried: short front and back matter.** B1 p7 is 41 % full, B4 p5 is 65 % full, and B1 p150 is 21 % full.
- **B1 p142.** 您好 is alone on a third row of the review word list.
- **B4 English words in Kai Latin.** Short English words inside Chinese sentences print in Kai Latin: pp. 11, 28, 30, 49, 52, 72 and 85.
- **Production: prompt sizes.** PROMPT_PACKAGE.md and prompts.csv still give the class size for the two smaller-printed pictures.
- **Production: fonts.** DejaVu is the proof fallback for the ENB/ENH faces. Install the specified faces before the print render.

## Sign-off

Reviewer: publication-layout reviewer (independent). Model: Opus 5.5. Date: 22 Dec 2026.

PDFs reviewed:
- `book1_design.pdf`: 150 pp, 02:20.
- `book4_design.pdf`: 167 pp, 02:18.

No commit id is available (no git). The findings are in `layout_review_r6.jsonl`.

To sign, the four systemic causes above must be fixed and re-checked. Those are 20 findings: 6 card-text pages, 4 card-anatomy pages, 4 lone-tile items and 6 Kai-Latin pinyin pages.

**NOT SIGNED: 0 L-A; 29 L-B (9 page-fill inside the run-lead rule, 20 outside it: B1 16, B4 4); 10 L-C.**
