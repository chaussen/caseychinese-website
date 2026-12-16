# CFCS Round 6 — structure, progression and consistency review

Date: 15 December 2026. Reviewer: Claude Code (Sonnet 5.5). Scope set by John: architecture, content progression, series consistency and other systematic aspects of the books. **Chinese idiomaticity was deliberately not reviewed.** Nothing in `content_b1..b4.json`, the ledger or any rule file was edited. This file is a set of findings, not patches; every Chinese-text or pinyin item below needs John's sign-off before anyone touches it.

Method: independent scripts over the four content files and `character_progression_v2.json`, not a re-run of the two gates (both are at zero and stay at zero — they test legality, not fit). Ledger checked first; items touching a ruled locator are marked **observation** with the new evidence.

## 0. What held up (checked, clean)

- Progression: 464 W, no duplicate character, 10/13/16/19 per unit as budgeted, content cards match progression in all 32 units. R rows: 64 per book, no duplicate within or across books, no R row that is also W in the same or an earlier unit.
- Review chain: `review.read_chars` equals the previous unit's core+extension in all 31 unit transitions, including across book boundaries.
- Take-home: two tracks × five days in all 32 units; day 4 of read_write names the 拓展 reading in all 32.
- Exercises: 12 per unit, stream L counts 2/3/4/4 as ruled, every item keyed.
- No word is a vocabulary row twice inside one book (P2 holds). Cast ages run 9 → 10 → 13 consistently. 元日 (B1U8/B3U8) is a ruled repeat (LEDGER-0308).

## 1. High — contradicts a printed promise or breaks a series invariant

**H1. "If this is your first book of the series, that is fine: everything this book needs, this book teaches" (B2, B3, B4 `dear_student`) is false by the design's own numbers.**
Share of each 课文's characters that were taught in *earlier books* (W or R) and not again in this book so far:
B2 43–61% · B3 66–82% · B4 84–92%. B3 and B4 print no pinyin under the text. A newcomer to B3 cannot read ~three quarters of any lesson. The sentence is not in the ledger. Needs a ruling: drop it (and say the series is cumulative), or state a placement rule and add the bridge material it implies. Related: B3U1/U2 carry a Book-2 recap (LEDGER-0322) but B2U1 and B4U1 carry none, although B4U1's text is 92% earlier-book characters.

**H2. B1 `一` tone sandhi is inverted in the F2 pinyin pass (68 places, all eight units).**
Standard: 一 → yí before a 4th-tone syllable, yì before 1st/2nd/3rd. B1 prints the opposite in 68 non-reduplicated cases, e.g. B1U1 *zhè yì kè* (这一课, should be yí), *shuō chéng yì jù huà*, *zì xiě yí xíng* (should be yì). B2 has none of these and B3/B4 one stray case each. Cause is in `pinyin_gen.py` (~line 165): `with_tone('yi', 4 if nxt == 4 else 2)` assigns yì before tone 4 and yí otherwise, and the comment says "exactly as the authored data does", which the authored data contradicts. The Oracle reserves sandhi for John, so this is reported, not fixed. Also inconsistent within a book: V一V is written `yí` (124×), `yi` (28×) and `yì` (14×) in B1, while B2–B4 use `yi`; B2 has `bù dà` ×5 beside `bú dà` ×5, and `bù yídìng` (B2) against `bú yídìng` (B4).

**H3. B4 breaks the "new characters live in the unit's reading" invariant that B1–B3 keep.**
Core characters found in their own unit's 课文+拓展阅读: B1 100% · B2 99% · B3 100% · **B4 69%** (in the 课文 alone 61%). B4U7 5/13, B4U6 7/13, B4U2 7/13. Six core characters of B4U6 (跨 认 识 属 移 民) occur only in vocabulary and exercises. B4 is a retained draft (LEDGER-0320), so this is a "before it is reopened" item.

**H4. "Words seen again" lists (B1/B2) print bare characters with no reading, and many contain S characters.**
`review.recycle_words` has no reading field and the reader prints chips with `esc(w)` only. In B1U2–U8, 23–45% of the recycled words contain a character that is neither W nor R at that point (B1U8: 32 of 115 words, 37 distinct characters). That breaks LEDGER-0323 P14 ("every supported character carries a printed reading"). The B1U8 list is also 115 chips with no grouping — a wall for a seven-year-old.

## 2. Medium — needs a decision or a generator/validator change

**M1. 拓展 is "optional" in the student-facing text, but later books treat its characters as known.**
B1/B2 `dear_student` and conventions: extension characters are for those who "go further"; LEDGER-0298 describes a Stream S child as "core only"; Stream S "may skip the 拓展 ones"; the read_write take-home track (which carries the 拓展 reading on day 4) is for Stream L "and anyone who wants more". Yet progression, validator and every later unit count all 144 ext characters as W. Earlier-unit ext characters make up 0–6.5% (B1), 0.4–11.2% (B2), 1–7% (B3) and 5.6–9.9% (B4) of each 课文. High-use examples: 他 她 见 (B1U1 ext, but 再 is core), 都, 面, 话, 写 (B1U7 ext, 53 later uses). Needs a ruling on what "optional" means: optional to *write* (then say every student must still *read* the extension card and reading), or optional to *know* (then the later units need support for them).

**M2. B3/B4 S characters have a reading only in a back-of-book index.**
B3 课文+拓展阅读 carry 88 S occurrences and B4 184; only 29 and 54 are characters that also sit in the unit's vocabulary or culture terms. The other 35 (B3) and 38 (B4) distinct characters are read off `appendix.s_support_index`, at the back. The front-matter page tells the student to "read them off the pinyin", but the reader prints no ruby (zero `<ruby>` in book3.html) and the content model has no field for an inline reading. LEDGER-0323 says "a reading printed wherever a supported character first appears". Needs Design's answer, or an inline-gloss field.

**M3. B3 grandparent continuity.** B3U3: 爷爷奶奶 "前年搬回中国住了". B3U4: "爷爷奶奶在中国，我们在澳洲". B3U8 (除夕, "在澳洲…我们家一样过"): 奶奶 cooks the 团圆饭, 爷爷 hands out 红包, and the family separately greets "中国的家人". The grandparents are in two countries inside one book. B1 (they live here) and B3U3 (they moved back) are consistent.

**M4. `vocabulary.rows` is doing two jobs, and the curve is non-monotonic.**
New rows per unit: B1 31–42 · B2 46–63 · **B3 28–31** · B4 44–61, against `must_know` 12/14/16/18. The validator's 词语 column adds `recycle_words`, so B1U8 shows 155 and B3U1 shows 29. Rows are part teaching list, part legalisation list (S_Tier_Policy "add a vocabulary row"), and `tier: core/L` does not separate the two (core is 74–84% of rows in every book). The scaffolding curve generally peaks at B2: culture terms 8–13 (B2) vs 6–7 (B3/B4), i_can 7–9 (B2) vs 5–7 / 5–6. Suggest deciding whether the book's teaching list is `must_know` and the rest is gloss, and saying so in the schema.
Cross-book repeats (142 words appear as a row in more than one book, which P2 allows) drift: tier flips (认识 L→core), gloss wording, and one pinyin conflict (记住 *jìzhu* B2U6 vs *jìzhù* B3U5). English glosses: article-led rows 7% (B1) / 30% (B2) / 11% (B3) / 22% (B4); compounds per card 2.8 / 3.0 / 2.6 / 2.0.

**M5. Prior-recognise lists are stale (observation — LEDGER-0304 already calls B3's note stale and left it).**
New evidence: B1∪B2 delivered 128 R characters, but B3's `assumed_prior_recognise` is the provisional 118; ten delivered R characters (件 共 双 咸 找 样 玩 笑 笼 舟) are not in it. B3 therefore re-declares four of them as S (件 B3U2, 样 B3U2, 玩 B3U1, 舟 B3U3) although the student met them as R in B2. B4's measured list (190) predates the R5 R-row changes: B3's rows now include 拿 and 锻, absent from it, and its note still describes 奶 and 舟 as duplicated across bands. `validate_governance.py` never compares the prior list with the delivered rows, so neither drift can fail the gate.

**M6. Rule 1 ("one source per fact") is broken inside the tooling.** Budgets exist in `Rebuild_Workflow_v4.md`, in the `DOC/ACTUAL/S_CAP` dicts of `validate_governance.py` (no B4 entry in `ACTUAL`), and in `progression.targets_per_unit`. Stale prose against the measured books:
- `S_Tier_Policy.md`: "Band 1 ships 62" declared S (measured 288), "Band 3 ships 43" (211), "Bands 2 and 4 still to trim" (both trimmed), B1 S% figures slightly out (U1 now 56.2%); the 20% cap sits at 2–6% measured in B3/B4, so it no longer works as the "drift alarm" it is described as.
- `Rebuild_Workflow_v4.md`: still a four-book plan, order "B3 → B1 → B2 → B4", "54 characters Band 2 must place" (done), recognise rows "must be drawn from" the B3 list (they were not: M5).
- Authored counts against generated lists: B2 and B4 conventions say the instruction set is **38**; the generated page lists **41** and **40**. B1 `band_1_note` says the printed set is **63**; it is 61. B2's "twenty shorter" matches 41, so the "38" is the stale one.
- B3's `s_tier_policy.note` omits the cumulative-S and own-poem clauses that B1/B2/B4 carry (LEDGER-0304 only established that the object exists).

**M7. Payload and convention drift between books.**
- `reorder`: B1–B2 keep scrambled words in `options` and a single ordered answer; B3–B4 keep a list of scrambled lists in `stem_zh` and a list of sentences. Same `kind`, two shapes, against the schema's "typed payloads".
- `true_false` keys: 对/不对 in B1–B2, ✓/✗ in B3–B4. B3U3#5 `choose` answers are `"快 / 慢"` strings that are not in `options`.
- B4 conventions use a different set and vocabulary (会写 (W), 会认 (R), 核心, 五天家庭练习) from B1–B3 (写一写, 认一认); order differs per book; B4 has no 拼音 entry (it has no 部首 entry by ruling).
- "Stream S" / "Stream L" collide with S-tier / L-tier vocabulary rows, and nothing in the books says who decides a child's stream.
- 课文 `form`: 24 of 24 units in B1, B2 and B4 are prose; only B3 has dialogues (4 of 8). The schema's own example is a dialogue.

## 3. Low

- Unit titles: seven content titles differ from `progression.unit_themes` (与 → 和 in B2U3, B2U4, B4U2/4/5/7/8; B4 English uses "and", B1–B3 "&").
- Radical corner 亻 repeats (B1U1, B2U6) although R5 replaced repeated radicals.
- B1 `dear_student`: the Chinese mentions the extra 24 optional characters, the English does not.
- Poem fit: 金缕衣 (B2U6, 购物). A theme-fit question for John, not a language judgement.

## 4. Decisions only John can take

1. H1: remove the "first book" sentence, or define a placement path.
2. M1: what "optional" means for 拓展 characters.
3. H2: confirm the intended sandhi convention, then regenerate B1's pinyin pass with the rule corrected (pinyin is authored data, per R5 F2).
4. M2: whether back-of-book readings are enough for B3/B4, or the content model needs an inline gloss.
5. M4: which list is the teaching list.
6. H3: whether B4's reading must carry its core characters before it is reopened.

## 5. Not covered

Chinese idiom and naturalness (excluded by instruction), character stroke counts and radicals (no reference data here), per-syllable pinyin correctness beyond 一/不 (pypinyin is not installed in this environment), and the PDFs.


## Status after the fix pass

| Finding | Status |
|---|---|
| H1 false "first book" claim | **Fixed** (B2-B4 sentence removed; B1 English completed). Recap units for B2U1/B4U1 not added: a design choice for John. |
| H2 sandhi / pinyin consistency | **Fixed** by `pinyin_gen.py` + `pinyin_sync.py`; 27 drifted strings rebuilt; checked by `r6_structure_check.py`. |
| H3 B4 core characters missing from own reading | **Handed to the language agent** with exact lists (`CFCS_R6_Language_Agent_Contract.md`); reported live as NOTEs by the checker. |
| H4 recycle lists without readings | **Fixed** (`recycle_pinyin`, rendered under each chip). |
| M1 拓展 optional but met later | Open: wording decision (optional to write, read by all), see DECISIONS_OPEN. |
| M2 S characters unreadable in B3/B4 | **Fixed in the reader** (inline ruby from `support_pinyin.json`); the content model still has no inline field. |
| M3 B3U8 grandparents | **Downgraded to an observation**: B3's narrators change by unit, so U8 is not a clear contradiction. Not edited. |
| M4 balance of rows/culture/i_can | Open: table printed by the checker; decision for John. |
| M5 stale `assumed_prior_recognise` | **Fixed** (derived by `build_backmatter.py`). |
| M6 stale numbers and docs | **Fixed** for conventions, `band_1_note`, `S_Tier_Policy.md`; `Rebuild_Workflow_v4.md` left as history. |
| M7 payload drift | `reorder` **unified**; B3U6 #7 token **fixed**; the B3U3#5 pair-answer **is intentional** (two blanks per stem); true_false shape differs by band by design, now checked per band. Stream S/L naming and B4 convention labels remain open. |
| Low | B4 titles `&` fixed; B2U6 亻 radical handed to the language agent; English gloss articles left. |

Gates after the pass: `validate_governance.py` 0 errors for B1-B4; `r5_check.py` 0 failures; `build_backmatter.py` idempotent; `r6_structure_check.py` 0 failures (7 notes, all B4/B2 reading coverage for the language agent).
