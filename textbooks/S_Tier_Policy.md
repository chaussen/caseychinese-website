# S-Tier Policy — closed vocabulary, all bands
**2026-08-23 · formalises Textbook Standard v2 §4.2. Applies to every band.**
**Amended 2026-08-23 (Band 1 closed) — density ceiling is band-scaled; the metric is occurrence-based; Band 1 lexicon trimmed and final.**

Standard §4.2: *"Every character in any exercise, 课文 or activity is W, R or S status by that point in the series, or carries pinyin support (S). S-tier density ≤ 20% per unit."*

That sentence was implemented differently by every session until Band 3 close. This document is the implementation, and `validate.py` enforces it. **The 20% figure in that quote is superseded — see "The density ceiling is band-scaled" below.**

## The three tiers
- **W** — Write. Taught as a character card, per `character_progression_v2.json`. Taught exactly once, ever.
- **R** — Recognise. Taught in a `recognise_row`. Read, not written.
- **S** — Supported. Not taught at all; appears on the page with pinyin so the student can say it and keep going.

## Strict contexts — must be W or R cumulatively by this unit, or declared S
Unit title · `review` (read_chars, say_prompts) · `text` (all paragraphs/turns/setting/after_tasks) · every `character_card` example_sentence and compound · `vocabulary` rows and must_know · `culture` body and terms · `exercises` (stem_zh, options, answer, questions_zh, pairs) · `activity` (title, steps, say_model, minimum) · `speaking` model · `i_can` · `take_home` tasks · `extension` reading, writing_task and radical_corner family.

## S-by-construction contexts — outside the strict scan
Every character in these is glossed or ruby-ed on the page, so support is structural rather than declared:

- `recite.lines` (full pinyin ruby is mandatory), `recite.title_zh`, `recite.author`
- `character_card.etymology.zh` — 字源 prose, which must name components the student has not met
- `extension.radical_corner.explain_zh`
- `exercises[].prompt_zh` — the fixed instruction register
- `review.find_task.zh`

**This exemption is why the old 20–24% readings were wrong.** They counted the fixed rubric register against the cap. With the register correctly classified, Band 3 measures **1.3–4.1%**.

## The metric is occurrence-based
*Added at Band 1 close.* Density is `S occurrences ÷ total 汉字 occurrences` across strict contexts — not distinct glyphs over distinct glyphs. The two readings diverge sharply at Band 1, where a handful of unavoidable support characters recur constantly: B1U1 reads **55.3%** by occurrence and 83.2% by distinct glyph. Every recorded figure in this document and every number in `S_CAP` is an occurrence figure. `validate.py` implements it this way and carries a comment saying so.

## The density ceiling is band-scaled
A unit can only be written out of the characters the student already owns. That base grows across the series:

| | B1U1 | B1U2 | B1U8 | B2U8 | B3U1 | B4U8 |
|---|---|---|---|---|---|---|
| cumulative W + R available | 18 | 36 | 144 | 312 | 326 | ~672 |

(W taught to that point plus every R row to that point; Band 3 onwards counts the `assumed_prior_recognise` backbone, and rows not yet authored are modelled at 8 per unit.)

At eighteen characters a 20% ceiling is arithmetically impossible: four-fifths of every page would have to be built from eighteen glyphs. The 20% figure was calibrated on Band 3, which opens on a base eighteen times larger. It is therefore a Band 3 number, not a series number.

**Ceiling by band (`S_CAP` in `validate.py`):**

| Band | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| S ≤ | 60% | 35% | 20% | 20% |

**Band 1 measured, all eight units:** U1 55.3% · U2 28.4% · U3 38.9% · U4 33.2% · U5 37.2% · U6 29.3% · U7 32.4% · U8 25.9%. The curve falls steeply after U1 and then flattens in the low thirties, ending at its lowest reading in the band. Bands 3 and 4 keep the original 20% and Band 3 re-validates unchanged.

**Setting the Band 2 ceiling.** 35% is provisional and was extrapolated, not measured. Band 2 opens on a base of 144 — four times Band 1's opening base and under half of Band 3's — so the expectation is readings in the high teens to mid twenties. If Band 2 units come in comfortably under 35%, leave the cap where it is: it is a drift alarm, and lowering a tolerance mid-band is how you turn an alarm into a target.

**What the ceiling is not.** It is not the readability guarantee. That job belongs to the closed-vocabulary breach check, which is zero-tolerance in every band and is unaffected by this amendment: nothing reaches the page unless it is W, R, or S *and declared*. Every S character is printed with pinyin. The ceiling is a drift alarm — it catches an author leaning on support instead of on the progression — and an alarm calibrated for Band 3 simply does not fire meaningfully at Band 1.

## The S set for a unit
`instruction_lexicon` (top-level `s_tier_policy`) ∪ this unit's `vocabulary.rows` characters ∪ this unit's `culture.terms` characters ∪ this unit's own poem title/author ∪ this unit's declared `s_support`.

The unit's own poem title is included because the poem is introduced with full ruby in the same unit, which makes it nameable in `i_can`, `take_home` and `activity`.

## `unit.s_support` — the declaration field
An explicit sorted array of every character reaching the student in a strict context without W/R backing. Nothing may be unsupported *and* undeclared. Two consequences:

1. **Design must print pinyin** for every character in this array.
2. **The count is auditable.** `back_matter.appendix.totals.s_support_declared` gives the band figure.

**Never hand-edit.** `build_backmatter.py` recomputes it. Existing values must be stripped before recomputing, or `s_set()` reads them back in and the result is always zero. Hand-declared values also go stale: recomputing Band 1 at close dropped one character from U1, two from U4 and one from U5 that later vocabulary rows had quietly legalised.

## Authoring guidance, in preference order
1. **Use W/R.** The palette is larger than it feels.
2. **Add a vocabulary row.** If a word is worth using in the text, it is usually worth a row — this legalises it *and* raises the row count toward target. Most of Band 3's remediation was this, and it is why Band 1 runs 41–52 rows against a doc figure of 16.
3. **Declare in `s_support`.** For proper nouns (place names, festival names, character names) and genuine one-offs.
4. **Rewrite the sentence.** Almost always better than a fourth character in `s_support`.

*Declared-count figures are not kept in this file (rule 1: one source per fact). The measured per-unit `s_support` sizes and the totals are in each content file (`back_matter.appendix.totals.s_support_declared`, regenerated by `build_backmatter.py`); the shape to aim for is a tail that falls toward zero, with residual declarations limited to character names and the fixed `i_can` closing line, all of which resolve to W or R later in the same or the next book.*

## Standing instruction lexicons

**Band 3 (lexicon as printed in `content_b3.json`; the count is not kept here).** `亚利句各圈展录或拓拼数段着组者背至英解遍释钟镜阅音题介绍方法找选词难换案至全快成正度`

**Band 1 (lexicon as printed in `content_b1.json`).** `说读写听画圈找遍拼音次出来给用每张卡片声跟着回答问题记住上下课家里同学老师中文带请一在走要会到录行拓展阅自己校前后面`

Band 1's is longer than Band 3's, not shorter, and that is the correct result: a Band 3 student can already *write* most of what the rubric says to them, so those characters are W and never enter the lexicon. A Band 1 student can write seven characters, so the whole apparatus — 说一说, 写一行, 圈出来, 带回家, 跟着读 — has to be declared.

**The trim rule.** At band close, drop the entries that never reach a strict context, not the entries that become W later. Band 1 dropped six — 连 填 选 试 分 钟 — because each occurs only inside `exercises[].prompt_zh`, which is S-by-construction and outside the scan. Fifteen entries (一 上 下 中 家 面 写 后 前 来 到 给 用 每 里) *do* become W or R inside Band 1 itself: S before their unit, W or R after. Those stay, because the earlier units still need them. Trimming on "is it W by band end" would silently break B1U1–U6.

**Bands 2 and 4 are trimmed (Round 6).** Each book's `s_tier_policy.instruction_lexicon` is the measured set; its size is printed in that book's conventions page and checked against the lexicon by `build_backmatter.py` and `r6_structure_check.py`. Each book declares only what it still needs under pinyin; whatever the book teaches as W or R is dropped from the lexicon by the generator, not by hand.

**Note for whoever authors Band 4:** twelve characters in the Band 3 lexicon (题 解 段 句 词 音 找 选 展 法 …) are Band 4 W-slots. Students will have been *reading* them under pinyin support since Band 3. That is 认写分流 working as designed — but no Band 4 card should be captioned as a character the student has never seen. The same warning now applies to Band 2 against the Band 1 lexicon.
