# S-Tier Policy — closed vocabulary, all bands
**2026-08-23 · formalises Textbook Standard v2 §4.2. Applies to every band.**
**Amended 2026-08-23 (Band 1 closed) — density ceiling is band-scaled; the metric is occurrence-based.**
**Amended 2026-12-28 (round 10) — support is not for ever: a character used enough is taught; where a reading prints follows John's ruling of that day.**

Standard §4.2: *"Every character in any exercise, 课文 or activity is W, R or S status by that point in the series, or carries pinyin support (S). S-tier density ≤ 20% per unit."*

That sentence was implemented differently by every session until Band 3 close. This document is the implementation, and `validate_governance.py`, `promotion_check.py` and `page_reading_check.py` enforce it. **The 20% figure in that quote is superseded — see "The density ceiling is band-scaled" below.**

## The three tiers
- **W** — Write. Taught as a character card, per `character_progression_v2.json`. Taught exactly once, ever.
- **R** — Recognise. Taught in a `recognise_row`, which comes only from `recognise_schedule.json`. Read, not written.
- **S** — Supported. Not taught by this unit; appears with a reading so the student can say it and keep going. S is a waiting place, not a tier to settle in: see the next section.

## When a supported character must be taught (round 10)
In one book, a character must be W or R when any of these is true:

1. it is used in 3 units, or 15 times, in lesson text, word list, titles and exercise items (names, speaker and role labels, task instructions, notes, culture boxes, poems and extension pages do not count);
2. it is in a unit title;
3. it is a theme word: the unit lists it and then asks the student to read it;
4. it completes a closed set (colours).

It also counts across the series: a character used in 4 units of the four books together (3 if it is on the VCE Second Language list) and taught in none of them needs a place (P14). Names, sounds in foreign names and instruction words are listed as exceptions in `promotion_check.py`. A must-know word may not hold a character that is taught only in a later book (P13).

Such a character needs a place in `recognise_schedule.json`: a unit of that book, or a named later unit in `late_outcomes`. Until that unit it stays supported, and no exercise may require reading it unaided. Any other supported character must be listed in `support_approved.json` with a reason; the generator reports support but cannot approve it. `promotion_check.py` enforces all of this (P2, P4, P13, P14).

## Where a reading is printed (John, 28 Dec 2026)
- **Books 1 and 2:** on every occurrence of a character not yet taught, on every student page.
- **Books 3 and 4:** at its first occurrence in each unit, and wherever it appears in an exercise answer.
- A character taught at or before the unit (W or R) prints without one. LEDGER-0318 stands: Books 3 and 4 print no pinyin line under the 课文.
- **Books 1 and 2** print 字源, 记一记 and 偏旁 notes in English only.
- A glyph that is only a character part (亻, 氵) is named (单人旁, `radical_names.json`), never given a reading, and is never a supported character.

`page_reading_check.py` reads the rendered pages and must report 0. The ledger still holds the older wording (LEDGER-0323, P7); the replacement text is ready to paste in `CFCS_R5_DECISIONS_OPEN.md`.

## Strict contexts — must be W or R cumulatively by this unit, or declared S
Unit title · `review` (read_chars, say_prompts) · `text` (all paragraphs/turns/setting/after_tasks) · every `character_card` example_sentence and compound · `vocabulary` rows and must_know · `culture` body and terms · `exercises` (stem_zh, options, answer, questions_zh, pairs) · `activity` (title, steps, say_model, minimum) · `speaking` model · `i_can` · `take_home` tasks · `extension` reading, writing_task and radical_corner family.

## S-by-construction contexts — outside the strict scan
Every character in these is glossed or ruby-ed on the page, so support is structural rather than declared:

- `recite.lines` (full pinyin ruby is mandatory), `recite.title_zh`, `recite.author`
- `character_card.etymology.zh` — 字源 prose, which must name components the student has not met (Books 3–4; not printed in Books 1–2)
- `extension.radical_corner.explain_zh` (Book 3; not printed in Books 1–2)
- `exercises[].prompt_zh` — the fixed instruction register
- `review.find_task.zh`

**This exemption is why the old 20–24% readings were wrong.** They counted the fixed rubric register against the cap.

## The metric is occurrence-based
*Added at Band 1 close.* Density is `S occurrences ÷ total 汉字 occurrences` across strict contexts — not distinct glyphs over distinct glyphs. The two diverge sharply at Band 1, where a handful of unavoidable support characters recur constantly. Every figure in this document and every number in `S_CAP` is an occurrence figure, as `validate_governance.py` measures it.

## The density ceiling is band-scaled
A unit can only be written out of the characters the student already owns. That base grows across the series:

| | B1U1 | B1U2 | B1U8 | B2U8 | B3U1 | B4U8 |
|---|---|---|---|---|---|---|
| distinct characters taught, W + R | 26 | 52 | 203 | 391 | 421 | 832 |

(Write cards plus the frozen recognise schedule, cumulative.)

At twenty-six characters a 20% ceiling is arithmetically impossible: four-fifths of every page would have to be built from twenty-six glyphs. The 20% figure was calibrated on Band 3, which opens on a base sixteen times larger. It is therefore a Band 3 number, not a series number.

**Ceiling by band (`S_CAP` in `validate_governance.py`):**

| Band | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| S ≤ | 60% | 35% | 20% | 20% |

Measured figures are not kept here: `validate_governance.py content_bN.json` prints each unit's density. After round 10 every unit is well inside its ceiling. Leave the caps where they are: a ceiling is a drift alarm, and lowering it turns an alarm into a target.

**What the ceiling is not.** It is not the readability guarantee. That job belongs to the closed-vocabulary breach check, which is zero-tolerance in every band and is unaffected by this amendment: nothing reaches the page unless it is W, R, or S *and declared*. Nor does a low density excuse a character that should be taught: that is the promotion rule above. The ceiling is a drift alarm — it catches an author leaning on support instead of on the progression — and an alarm calibrated for Band 3 simply does not fire meaningfully at Band 1.

## The S set for a unit
`instruction_lexicon` (top-level `s_tier_policy`) ∪ this unit's `vocabulary.rows` characters ∪ this unit's `culture.terms` characters ∪ this unit's own poem title/author ∪ this unit's declared `s_support`.

The unit's own poem title is included because the poem is introduced with full ruby in the same unit, which makes it nameable in `i_can`, `take_home` and `activity`.

## `unit.s_support` — the declaration field
An explicit sorted array of every character reaching the student in a strict context without W/R backing. Nothing may be unsupported *and* undeclared. Two consequences:

1. **It is a report, not a teaching list.** It also holds characters from task instructions and answer notes. It lists only what the unit adds: S is cumulative within a band, so a character declared in an earlier unit is not listed again. What the page prints a reading for is worked out from what has been taught (`page_readings.py`), not from this field.
2. **The count is auditable.** `back_matter.appendix.totals.s_support_declared` gives the band figure.

**Never hand-edit.** `build_backmatter.py` recomputes it. Existing values must be stripped before recomputing, or `s_set()` reads them back in and the result is always zero. Being in this field does not approve a character: `support_approved.json` does.

## Authoring guidance, in preference order
1. **Use W/R.** The palette is larger than it feels.
2. **Add a vocabulary row.** If a word is worth using in the text, it is usually worth a row — this legalises it. If the character is then used enough to meet the promotion rule, it needs a scheduled place as well.
3. **Approve it in `support_approved.json`**, with a reason. For proper nouns (place names, festival names, character names) and genuine one-offs.
4. **Rewrite the sentence.** Almost always better than a fourth supported character.

*Declared-count figures are not kept in this file (rule 1: one source per fact). The measured per-unit `s_support` sizes and the totals are in each content file (`back_matter.appendix.totals.s_support_declared`, regenerated by `build_backmatter.py`); the shape to aim for is a tail that falls toward zero.*

## Standing instruction lexicons

Each book's lexicon is `s_tier_policy.instruction_lexicon` in its content file; it is not copied here. It is printed on the page 题目里的字 at the front of the book.

Band 1's is longer than Band 3's, not shorter, and that is the correct result: a Band 3 student has already been taught most of what the rubric says to them. A Band 1 student starts with nothing, so the whole apparatus — 说一说, 写一行, 圈出来, 带回家, 跟着读 — has to be declared.

**The trim rule.** At band close, drop the entries that never reach a strict context, not the entries that become W later. Band 1 dropped six — 连 填 选 试 分 钟 — because each occurs only inside `exercises[].prompt_zh`, which is S-by-construction and outside the scan. Entries that become W or R inside the book stay, because the earlier units still need them. Trimming on "is it W by band end" would silently break B1U1–U6.

**The size** of each lexicon is printed on that book's conventions page and kept in step by `build_backmatter.py` and `r6_structure_check.py`.

**Captions.** Some instruction characters become write or recognise characters in a later book. Students have been *reading* them with pinyin until then (认写分流), so no card may be captioned as a character the student has never seen.
