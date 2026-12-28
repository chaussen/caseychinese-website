# Run 6 · layout fix round 2 (Books 1 and 4)

Layout engineer, 22 Dec 2026 (model: Opus). Input: layout review r6 (`layout_review_r6.md`, `.jsonl`): NOT SIGNED, 0 L-A, 20 L-B outside the run-lead rule from four causes. Each cause is fixed once, in the renderer. Files changed, all under `textbooks/design/`: `render_design.py`, `DESIGN_SYSTEM.md` (v2.7: new §0g, §3.1 Latin inside Kai, §7.2 text and trace row, §8 row balancing), `README.md` (status), `book1/` and `book4/` `layout_plan.json` and the rendered HTML and PDF (full renders), `illustrations/manifest.json` (slot fields only: `b1_u08_culture` and `b4_u07_culture` cleared, both now print at their class size). Renderer before this round: `/home/user/run6/render_design.r6.py`. No content, checker, vcaa, progression or ledger file was touched; git was not run.

Final full renders (planner + HTML + PDF): logs `/home/user/run6/render/b1.i.log`, `b4.i.log`. `python3 textbooks/vcaa_check.py 1 4`: 0 fail, 0 advisory. New checks in `/home/user/run6/tools/`: `cardgap.py` (box tree of the printed HTML: each card's last line box to its trace row, and the x of each 字源/记一记 block against the card head) and `kailatin.py` (Latin text whose nearest font class is Kai).

This is a self-check by the engineer. The independent re-sign is still to come.

## Figures, before (r6, reviewed) and after

| | Book 1 r6 | Book 1 now | Book 4 r6 | Book 4 now |
|---|---|---|---|---|
| Pages | 150 | 150 | 167 | 166 |
| Pages per unit | 14, 17, 16, 17, 17, 17, 17, 18 | same | 18, 17, 19, 18, 19, 20, 19, 20 | 18, 17, 19, 18, 19, 19, 19, 20 |
| Mid-unit pages over 60 mm (box and ink) | 0 | 0 | 0 | 0 |
| Mid-unit pages 30–60 mm (ink) | p27 44.7, p69 30.1 | p27 46.0, p69 33.3 | p24 30.7, p30 32.6, p41 30.1, p58 52.9, p107 33.9, p123 33.3, p147 34.5 | p24 30.7, p30 32.6, p41 30.1, p58 52.9, p131 32.6, p146 35.2 |
| Unit last pages (ink) | ≥ 65 % | ≥ 64 % (p38) | ≥ 63 % | ≥ 62 % (p23) |
| White bands ≥ 16 mm inside a unit page | none | none | none | none |
| Card text to trace row (B1) / text inside card (B4) | 6 cards at 0.08 mm | min 1.51 mm, 80 cards, 0 under 1.5 | – | 152 cards, none clipped |
| 字源/记一记 not under the card head | 0 | 0 | 4 | 0 |
| Latin runs printed in Kai's Latin (`kailatin.py`) | B1 word banks, menu, tiles | 0 | names, emails, English words | 0 |
| Kaiti scan / doubled brackets / text over a picture / overflow / heading at a foot | 0 / 0 / 0 / none / none | same | same | same |
| Ruby word spaces | widest 1.11 mm | same | no ruby | no ruby |

Remaining 30–60 mm pages (each ends at a block or item boundary; the next unit cannot split; no internal white band of 16 mm or more; planner levers tried):
- B1 p27 (46.0) and p69 (33.3): as accepted in r6 (culture box ends before item 1 + family photo, 123 mm; take-home ends before the 拓展 bar + 63 mm card). Their figures moved 1–3 mm because the measure now matches print.
- B4 p24, p30, p41, p58: as accepted in r6.
- B4 p131 (32.6, new number): U7 take-home ends; p132 opens 拓展 with its section bar and first card (58 mm), which cannot split. Same case as B1 p69.
- B4 p146 (35.2): the r6 p147 (item 8 ends; item 9 needs its instruction and first grid), one page earlier.
- Gone: r6 B4 p107 (U6 is a page shorter: its cards are lower now that the English note sits closer) and r6 p123.

## The four causes

### 1. Card text on the trace row (B1: 她, 几, 头, 菜, 包, 岁; L12/L13)

**Cause.** `measure()` laid the cards out without `kai_wrap`, so the Chinese inside each English note (包子, 書包, 頭 …) was measured in a fallback face at the English size and with the English line height; in print it is Kai at 1.25 em and opened its line. Every card with Chinese in its note printed taller than measured by up to about 1.5 mm, which used up the 1.5 mm the CSS keeps between the text and the trace row (`card_trace` padding). Heights were also rounded to the nearest 0.1 mm, not up.

**Change.** (a) `measure()` lays everything out through `kai_wrap`, as printed. (b) `.hzi` (Kai inside English) has line-height 1, so a Kai run keeps its line's leading (even spacing in every English note, and no surprise height). (c) Card heights round up. (d) The English note sits .3 mm under the Chinese 字源 text (was .6 mm); this keeps 头 at 65.5 mm, so the U4 block still takes four cards a page (65.8 mm would have dropped it to three and cost a page).

**Now.** `cardgap.py` on the printed HTML: every Book 1 card's last line box ends at least 1.51 mm above its trace row (她 p20 1.56, 几 p25 1.52, 头 p56 1.51, 菜 p92 1.51, 岁 p139 1.51; 包 p104: at 300 dpi the descenders of "and 面包 encloses air." stand clear of the rule by about 2.5 mm of paper). Same pages as in r6.

### 2. 字源 starting in column 2 (B4: 娱, 绸, 适, 简; L12)

**Cause.** Book 3–4 cards balance their text over three columns with each block unbreakable. Where 字源 was long, the balancer put the head alone in column 1 and 字源 whole at the top of column 2.

**Change.** `measure()` reads the x of each card's head and of its 字源/记一记 block from the box tree. A card whose 字源 does not start under its head gets `cc-flow` (字源 and English note may break across columns, two lines kept) and `.cc-flow .ety { break-before: avoid }` (kept with the head), and is measured again. It keeps its block's height unless it was also over the card limit (only 侨).

**Now.** 娱 p38, 绸 p63, 适 p82, 简 p94 (same pages): the 字源 label sits in column 1 under the chips and the text runs on into column 2; the English note, 组词 and 例句 follow. The rule also caught 将 (U1) and 迹 (U4), whose 字源 moved after change 1(d); they flow the same way. `cardgap.py`: 0 of 152 cards with 字源 away from the head (0 of 80 in Book 1). 侨 (p101) flows as before; it and its page-mates 籍 and 华 are 68.4 mm.

### 3. One tile, chip or card alone on a row (B1 U3 item 1, U6 items 1 and 2, U8 item 2; L18)

**Cause.** Only one picture-chip path (U8 item 3) balanced its rows, and it took the picture's width as the chip's width, while 'sānmíngzhì' made its chip wider. Option tiles, picture-card strips at full size and tiles beside a picture wrapped freely.

**Change.** `balanced_rows()`: from each element's outer width (its own content: Kai at one em, Latin in its face via `label_mm()`, pinyin line, minimum width, padding, border, margin), one row if the set fits the item's body, else the fewest rows with equal counts (the last at most one fewer). Used by option tiles (all kinds, including tiles beside a picture), picture-option chips (width = picture or label, whichever is wider; the 1.5 mm close-up kept for picture sets that then fit one row), full-size picture-card strips, and the Book Review word lists.

**Now.**
- B1 p45, U3 item 1: 一–五 / 六–十, 5 + 5.
- B1 p95, U6 item 1: seven picture cards 4 + 3.
- B1 p95, U6 item 2: six loan-word chips 3 + 3 (pīsà kāfēi qiǎokèlì / kělè sānmíngzhì hànbǎobāo).
- B1 p131, U8 item 2: Běijīng Box Hill / Mò'ěrběn Xīnjiāpō, 2 + 2 beside the map.
- Also: B1 p130 U8 item 1 picture cards 3 + 3; B1 p142 Book Review word list (L-C) U1 now three rows of four (您好 no longer alone).

### 4. Pinyin in Kai's Latin (B1 pp. 32, 66, 95, 99, 117, 131; L10/L11)

**Cause.** Latin typed inside a learner-Chinese span (word banks, menu lines, pinyin and English option tiles) inherited the Kai face, and UKai's Latin glyphs printed.

**Change.** `kai_wrap` now also walks Latin: a Latin run whose nearest language is learner Chinese (not ruby, not a pinyin or English span, not furniture) is wrapped `.kpy` (pinyin face, .8 em) when it has a tone mark or is a short toneless syllable (de, le), else `.ken` (English face, .85 em). Entities pass through untouched. `kailatin.py`: 0 Latin runs left in Kai in either book (B1: 44 pinyin and 18 English runs re-faced; B4: 4 and 33).

**Now.** Same pages: p32 (bàba māma wǒ), p66 (tóu shǒu yǎnjing ěrduo zuǐ tóufa), p95 (loan-word chips), p99 (menu; the bare 'kělè' line is Andika), p117 (mén hēibǎn zhuōzi shū bǐ), p131 (place tiles; Box Hill in the English face) all print the pinyin in Andika at the size of the Kai x-height. The B4 L-C (Hope/Grace p11, fans p28/30, emails p49/85, Mrs Brown p52, old/visit/sign/try p72) is fixed by the same rule.

## L-C findings

Taken: B4 p159 running head (the recto head is now `string(backhead, start)`, the section the page opens with; in this render the Book Review continuation falls on verso p158 and the appendix opens recto p159 under 附录); B1 p142 word list; B4 English words in Kai.
Not taken: B1 p140 caption (would add wording; content is outside this pass), B1 p113 tiles beside the desks picture, line-initial pinyin overhang (p4, p77), short front and back matter, prompt sizes in PROMPT_PACKAGE.md / prompts.csv (outside the files this pass may edit), production fonts.

## Checked on the new render

All 20 locations were found by content and looked at (cards at 80 dpi, p104 at 300 dpi; tiles and pinyin pages at 55 dpi). Contact sheets of all 150 Book 1 pages read at 40 dpi; Book 4 card pages p22, p38, p63, p82, p94, p101 and p130–132 at 45–80 dpi. Nothing the review cleared has come back: no page over 60 mm, no new 30–60 mm page outside the rule, no band of 16 mm, no heading at a foot, no overflow.
