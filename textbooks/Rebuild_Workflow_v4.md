# CFCS Textbook Workflow and Budgets (v4)
**2026-08-23, amended 2026-12-28 (round 10).** All four books are built. This file holds the budgets and the way a change is made. `AGENTS.md` comes first where the two overlap. Content and design are separate jobs.

## Governance precedence (locked)
The **built content is the source of truth**, not the governing documents. Where a doc figure and delivered content disagree, the content wins and the doc gets amended. When reconciling any count or density target, **prefer whichever number is higher**. One exception: which characters are recognise-taught, and where, is fixed by `recognise_schedule.json`; the content follows it.

`validate_governance.py` encodes this as three dicts — `DOC` (the standard), `ACTUAL` (measured from built units), `EFF` (the governing effective target). Update `ACTUAL` as a band's actuals settle; never lower `EFF`. A fourth dict, `S_CAP`, holds the per-band S-tier ceiling (see `S_Tier_Policy.md`); it is a tolerance, not a target, so the *higher* number is the looser one and it is set from measured actuals.

`ACTUAL` is the **floor** across a band, not its mean. Units that run above it are the S-Tier Policy's preferred remediation working, not drift.

## Per-band budgets (Standard §2, subject to the precedence rule above)
| | B1 | B2 | B3 | B4 |
|---|---|---|---|---|
| Core W | 7 | 9 | 11 | 13 |
| Ext W | 3 | 4 | 5 | 6 |
| 认一认 R (by schedule) | 11–16, average 15 | 12 | 14 | 12 |
| 词语 rows (floor) | 41 | 51 | 27 | 24 |
| 课文 汉字 | 120–160 | 180–240 | 280–350 | 400–500 |
| 拓展阅读 | 60–80 | 120–160 | 200–260 | 300–380 |
| 练习 items (floor) | 22 | 20 | 21 | 18 |
| Recycled W in 课文 | ≥10 | ≥15 | ≥20 | ≥25 |
| S-tier ceiling | 60% | 35% | 20% | 20% |

词语 is counted as `vocabulary.rows` plus the generated `review.recycle_words`; a unit's own rows can be fewer (Book 1 Unit 2 has 36). The vocabulary runs high on purpose: adding a row is the S-Tier Policy's own preferred way to legalise a word.

**Band-specific rules that catch people out:**
- `paragraphs_pinyin` is **populated in Bands 1–2** (in both `text` and `extension.reading`), `null` in Bands 3–4.
- 诵读 pinyin mandatory Bands 1–3, and on all classical poems in Band 4.
- Bands 1–2 **chant only** — no `appreciation_prompt`. Band 4 adds one per poem.
- Band 4 Stream L adds extended-response tasks pitched at Years 9–10 (letter, report, speech, review). Band 3 does not.
- Exercise items: the floors above come from John's J3 (2026-12-19) plus the items added in round 10 that use the recognise characters. Open items (`ask_answer`, `write_sentence`, `write_paragraph`) are at least 33% of a unit's items in B1–B3 and 44% in B4, and the open share does not fall from one band to the next (J5).
- Pacing: 36 teaching weeks a year is a guideline, not a rule. Units may be paced across more or fewer weeks and a book may continue across school years. (John, J8, 2026-12-19.)
- **B1U1 has no prior W.** The recycling quota clamps to what exists, so U1 needs 0 and U2 needs all ten of U1's characters. B1U1 has no `review` block (Oracle D14).
- **Band 1 has no 吗.** It is W at B2U7, so B1 questions run on 是不是 / 有没有 / 呢 / 谁 / 什么 / 几 / V-not-V.
- **B1U2 does not teach counting.** Numbers are B1U3. U2 teaches 几/口 as the question frame; its text answers once (五口人) with pinyin over 五, and U3 teaches the numbers.

## How a change is made
1. Write the fix as a field patch: unit, block, current text, wanted text.
2. Edit `content_bN.json`. Recognise rows, review lists, contents and appendix are generated, so leave them.
3. Run `pinyin_sync.py --fix`, then `build_backmatter.py` for Books 1 to 4, twice.
4. Run every check in `AGENTS.md`, "Checks in one line". All that are marked 0 must be 0 for all four books.
5. Render the reader and run `page_reading_check.py`.

A change that needs a character no book teaches, or that uses a supported character often enough to meet the promotion rule, stops here: either reword, or ask John for a place in the schedule. The schedule is one plan for four books, so a move in one book is checked against the others before anything is written.

## Rules that keep sessions on-rails
- **One source of truth per band: `content_bN.json` in this repository.** Never reconstruct content from conversation memory, and never keep a second copy.
- **Content work raises content problems only.** A rendering question gets one line and goes to design.
- **A unit is not done until the checks pass.**
- **Names are series-wide.** 明明 · 小红 · 王老师 carry through all four books. 王老师 is Ms Wang in English. Check a new name against the existing cast before using it.
- `character_progression_v2.json` is the master for write characters and is not hand-edited. A change to it needs John's word.
- **Trim the instruction lexicon at band close, not band open.** The correct trim is *dead entries* — characters that never reach a strict context because they appear only in exempt registers — not characters that become W later. Band 1 dropped 连 填 选 试 分 钟 on exactly this test.

## Band 1 诵读 allocation (delivered)
U1 问好歌 (original) · U2 静夜思 · U3 山村咏怀 · U4 身体歌 (original) · U5 咏鹅 · U6 悯农（其二） · U7 上课歌 (original) · U8 元日 (王安石).

## Known traps
- `build_backmatter.py` recomputes `s_support`, and `s_set()` reads `s_support` back into the legal set. Existing values **must be stripped before recomputing** or the result is always zero. The script does this; any hand-rolled recompute must too.
- **S density is measured over character *occurrences*, not distinct glyphs.** The `S_CAP` table is calibrated on occurrences. Counting glyphs makes Band 1 units look like a breach.
- `build_backmatter.py` takes the band file as `argv[1]` and reads `band_number` off the band object. With no argument it does Book 1 only. Its authored review prose lives in a per-band `REVIEW` dict.
