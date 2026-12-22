# Layout review r6b · Books 1 and 4, re-check after fix round 2

Reviewer: publication-layout reviewer (`textbooks/design/LAYOUT_REVIEWER.md`), independent of the layout engineer and the run lead. Read-only: no repo edits, no git, no renders of the books (only `pdftoppm`/`pdftotext` on the PDFs). Model: Opus 5.5. Date: 22 Dec 2026.

Reviewed:
- `textbooks/design/book1/book1_design.pdf`: 150 pp, 22 Dec 03:14.
- `textbooks/design/book4/book4_design.pdf`: 166 pp, 22 Dec 03:13.
- The HTML beside each (for the Latin-in-Kai scan only).

Against: `run6/layout_review_r6.md` / `.jsonl` (first review, NOT SIGNED) and the engineer's notes `run6/layout_fixes_r6b.md` (a self-check).

**Verdict: NOT SIGNED.** 0 L-A. All 20 L-B from r6 are fixed. 8 page-fill L-B are inside the run-lead rule. 1 L-B outside the rule, from one systemic cause that is not new in this round (short Kai lines before an opening quote, mostly Book 4 character cards). 9 L-C open; 3 of r6's L-C fixed.

## Method

- All 316 pages rendered at 40 dpi and read as 12-up contact sheets; all pages also at 100 dpi, with the changed pages, every page from r6 and every page with a finding read at 100 dpi; details at 200–300 dpi.
- Ink measure (§6) on every page at 40 and 100 dpi: foot white, widest internal band, last ink per column; foot/head tint scan for cut boxes (L4).
- Card-text gap: every trace-row top rule in Book 1 found by pixel scan at 200 dpi (80 rules), gap to the lowest ink above it; the six r6 cards re-measured at 300 dpi.
- 字源/记一记 label x positions from `pdftotext -bbox` (all 80 Book 1 and 152 Book 4 cards).
- Latin inside learner-Chinese spans: my own HTML scan (nearest `lang` ancestor zh, not ruby or a pinyin/English class), then the hits looked at in print.
- Ragged Kai lines: `pdftotext -bbox-layout` line ends against each block's measure, then looked at.
- `pdffonts`; `pdftotext` for curriculum wording and `（（`.

## The 20 L-B from r6, re-checked (found by content)

1. **Card text on the trace row (B1, 6 cards): fixed.** Ink gap from the last text line to the trace-row rule at 300 dpi: 她 p20 1.52 mm, 几 p25 1.52, 头 p56 1.61, 菜 p92 1.61, 包 p104 2.29 ("and 面包 encloses air." now stands clear), 岁 p139 1.52. Scan of all 80 Book 1 trace rows at 200 dpi: none under 1.4 mm (p25, 1.52 at 300 dpi); 中 p109 now 1.9–2.0. Card heights unchanged, rows equal.
2. **字源 starting in column 2 (B4: 娱 p38, 绸 p63, 适 p82, 简 p94): fixed.** All 152 Book 4 字源/记一记 labels sit at one x per side (50.5 mm verso, 54.5 mm recto), under the card head; Book 1's 80 at 54/58 mm. 绸, 适 and 简 run 字源 on from column 1 into column 2 (cc-flow); 娱 now fits column 1. The cards on each page are equal height (p38, p63, p94, p101 checked).
3. **Lone tile/chip/card on a row (B1): fixed.** p45 item 1: 5 + 5. p95 item 1: 4 + 3; item 2: 3 + 3. p131 item 2: 2 + 2 beside the map. Also p96 item 5 (4 + 3), p130 item 1 (3 + 3), p142 review word lists (no word alone).
4. **Pinyin in Kai's Latin (B1 pp. 32, 66, 95, 99, 117, 131): fixed.** All print in Andika: word banks (p32 bàba māma wǒ, p66 tóu … tóufa, p117 mén … bǐ), loan-word options p95, the menu p99 (kělè line included), place tiles p131 (Box Hill in the English face). My scan finds no other Latin run left in a Kai span in either book (remaining hits are appendix table columns that CSS sets in Andika, checked in print on B1 p143).

## Page fill (L1)

| Book | Page | Short (ink, 40 dpi) | Next page opens with | Status |
|---|---|---|---|---|
| 1 | 27 | 46.0 mm | item 1 + family photo (about 123 mm) | inside rule (as r6) |
| 1 | 69 | 33.3 mm | 拓展 bar + 63 mm card | inside rule (as r6) |
| 4 | 24 (opener) | 30.7 mm | recite panel | inside rule (as r6) |
| 4 | 30 | 32.6 mm | 练习 item 1 | inside rule (as r6) |
| 4 | 41 (opener) | 30.1 mm | recite panel | inside rule (as r6) |
| 4 | 58 | 52.9 mm | 拓展写作 keep unit | inside rule (as r6) |
| 4 | 131 | 32.6 mm | 拓展 bar + 散 card (about 60 mm) | **new**, inside rule: U7 take-home ends at a block boundary; internal band 11.4 mm |
| 4 | 146 | 35.2 mm | item 9 instruction + first grid | inside rule (was r6 p147) |

- r6 B4 p107 and p123 are gone (U6 is a page shorter: 18/17/19/18/19/19/19/20; Book 1 unchanged at 14/17/16/17/17/17/17/18).
- No mid-unit page over 60 mm. B1 p44 is 29.5 mm (under the line).
- Widest internal white band on a unit page: 14.6 mm (B1 p27). None reaches 16 mm.
- Unit last pages all at least 62 % full (B4 p23 62 %, B1 p38 64 %, B4 p59 65 %).
- No box cut open at a foot or head: the tint hits are boxes that close with their radius and reopen under a 续 head (e.g. B1 p94–95 culture), and grid/table rows.

## L-A

None.

## L-B outside the run-lead rule (blocks the sign-off)

**1. Short Kai lines before an opening quote (L19/L13; systemic; mostly Book 4 cards).**
- In learner Chinese the line never breaks between a character and an opening quote, so a unit like 是“亻”（人）， moves whole to the next line and the line above stops 2–3 characters short of the measure (up to 5–6 on a line that starts with the 字源 label). In a 12-character card column that is a visibly ragged right edge.
- Clearest cases (line → next line): B4 p82 份 「字源 左边」→「是“亻”（人），右边」→「是“分”…」 (two short lines in a row); p101 籍 「字源 上面」→「是“⺮”（竹）…」; p132 篇 「字源 上面」, 律 「…那一条，就」→「是“律”。」; p28 众, p56, p57 反, p62 展 and 代, p75 唐, p79, p82 合, p118, p119 景, p120 句, p139. Book 1 has it too, milder (about 1.5 characters): p104 蛋 「…用了“虫”。上面」, p139. Script count about 15 lines short by 2 or more characters (B4 13, B1 2), more at 1–2.
- Not caused by this round: the run 5 render (`run6/before/book4_design.pdf` p136, 律) shows the same lines. r4c and r6 did not list it.
- **Rule:** in learner-Chinese text, a line may break before an opening quote or bracket (“ 「 《 （), as 禁则 only forbids them at a line end (closing punctuation keeps its no-break-before rule). For example, a zero-width break opportunity before every opening quote that follows a CJK character, as the renderer already puts after closing quotes. Then every line of a Kai paragraph but the last ends within one character of the measure, in cards, readings and instructions alike. Re-check with a line-end scan.

## L-C (advisory)

- **B1 p140 (carried, open).** The U8 拓展阅读 picture heads p140, overleaf from its reading; a caption would tie it to 《学校里的舞龙》.
- **cc-flow cards (was B4 p101 侨 only).** Now on a handful of cards (绸 p63, 适 p82, 简 p94, 侨 p101, and the engineer's 将, 迹). Readable; on 适 the English note breaks from column 2 to 3 mid-sentence. Keep it the over-limit treatment only.
- **B1 p113 (carried, open).** A/B/C tiles beside the smaller desks picture leave about 40 × 60 mm of white under them.
- **B1 p131 (new, same kind).** Item 2's 2 + 2 place tiles beside the map leave about 85 × 45 mm of white under them inside the item. Tiles under the map's left edge, or centred on it, as for p113.
- **B1 p95 item 2 (new, minor).** The two balanced chip rows do not share column x positions (sānmíngzhì and hànbǎobāo are wider), so the rows step by 2–9 mm. A fixed chip width per set would align them.
- **Pinyin overhang (carried, not re-measured).** B1 p4 (1.0 mm), p77 (0.8 mm).
- **B4 p159 running head: fixed.** The appendix now opens on verso p158 and p159 is all appendix under 附录.
- **Short front and back matter (carried).** B1 p7 41 %, B4 p5 65 %, B1 p150 22 % full.
- **B1 p142 word list: fixed.**
- **B4 English words in Kai Latin: fixed.** Hope/Grace p11, fans p28/p30, emails p49/p85, Mrs Brown p52, old/visit/sign/try p72 now print in the English face.
- **Production: prompt sizes (carried).** PROMPT_PACKAGE.md and prompts.csv still give the class size for b1_u07_ex05_desks and b1_u08_ex07_sequence.
- **Production: fonts (carried).** All fonts embedded (B1 13, B4 15; Kai AR PL UKai CN, pinyin Andika). DejaVu Sans/Serif are the proof fallbacks for ENB/ENH; install the specified faces before the print render.

## Clean

- No VCAA, VCE, "Level", "aligned", "F–10" or "study design" anywhere (B4 "level" hits are glosses of 平). No `（（`. No printed placeholder strings beyond the picture slots.
- Openers, running heads, folios, continued heads and the numbering hierarchy as in r6; nothing at a glance (L21) on any page.

## Sign-off

Reviewer: publication-layout reviewer (independent). Model: Opus 5.5. Date: 22 Dec 2026. PDFs: `book1_design.pdf` 150 pp (03:14), `book4_design.pdf` 166 pp (03:13). No commit id (no git). Findings: `layout_review_r6b.jsonl`.

To sign: fix the one systemic cause above in the renderer and re-check the line ends; nothing else from r6 is open.

**NOT SIGNED: 0 L-A; L-B: 20 from r6 all fixed, 8 page-fill inside the run-lead rule, 1 systemic outside it (short Kai lines before opening quotes: about 13 lines in B4, 2 in B1); 9 L-C open.**
