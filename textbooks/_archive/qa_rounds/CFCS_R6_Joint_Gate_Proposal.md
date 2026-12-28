# CFCS Round 6 — Joint PDF-publish gate (SIGNED by John, 2026-12-18)

Status: **SIGNED by John on 2026-12-18 (in session, all five hand-off items); governing from that date.** Sections 1-8 stand as written, including the section 8 convergence rule and its proposed diff band (at most 5 strings in at most 2 units). The text below was written as a proposal; where it says "proposal" or "unsigned" it is historical. Originally: **PROPOSAL, not yet a governing rule.** Per `AGENTS.md` rule 7 it is listed in `CFCS_R5_DECISIONS_OPEN.md` (Round 6, item 6) and changes no validator, build script, ledger, schema or content file.

## 1. The rule

A book may be published to PDF only when **both** reviewers have signed a `PASS` or `PASS_WITH_WAIVERS` verdict on the **same content revision**:

- **language gate** (language agent) — Chinese idiom, pinyin sync, review coverage.
- **structure gate** (structure agent) — architecture, progression, consistency, balance, generated blocks.

Neither verdict alone is enough. A `BLOCK` from either side blocks that book's PDF. LEDGER-0320 still governs what "published" means: B1–B3 are the shipped series; B4 may be rendered only as a retained draft and must not be published as part of the series.

## 2. Shared record

File: `textbooks/CFCS_R6_Gate_Status.json` — created only after this proposal is signed. One entry per book:

```json
{
  "book": "b1",
  "content_sha256": "…",
  "language": {
    "verdict": "PASS | PASS_WITH_WAIVERS | BLOCK",
    "open_A": 0, "open_B": 0, "open_C": 0,
    "waivers": [], "reviewer": "language agent", "date": "…"
  },
  "structure": {
    "verdict": "PASS | PASS_WITH_WAIVERS | BLOCK",
    "reviewer": "structure agent", "date": "…"
  }
}
```

Any edit to `content_bN.json` changes the hash and **resets both verdicts to `BLOCK`** until re-signed. The PDF build step must refuse to run when a verdict is missing, stale (hash mismatch), or `BLOCK`, or when the two sides signed different hashes.

## 3. Language gate — severity

- **A (hard, zero tolerance).** Ungrammatical sentence, wrong word meaning, wrong character, wrong pinyin on a taught character, factual/time/relationship error, same-block duplication. Any open A ⇒ language `BLOCK`.
- **B (idiom defect).** Translationese, unnatural collocation, measure-word or quantifier slip, English syntax carried into Chinese; the reader still understands. This is the tolerance zone.
- **C (style).** More natural but not wrong. Never blocks; recorded for the next revision.

## 4. Language gate — thresholds

Counts are **unresolved findings after signed patches have been applied**, per book.

| Zone | open A | open B | open B in any one unit | open C | Pinyin report-only | Review coverage | Verdict |
|---|---|---|---|---|---|---|---|
| Green | 0 | 0 | 0 | any | 0 sandhi / 0 drift / exit 0 | all student-visible blocks reviewed | `PASS` |
| Amber (tolerance) | 0 | 1–3 | ≤ 1 | any | 0 sandhi / 0 drift / exit 0 | all reviewed | `PASS_WITH_WAIVERS` |
| Red | ≥ 1 | ≥ 4 | ≥ 2 | any | any change | any unreviewed block | `BLOCK` |

Amber conditions: every open B needs a written waiver (finding ID, why it is acceptable, owner, next-review date no later than the next content revision). Two amber verdicts may publish if both reviewers sign — perfection is not required, but a hard error is. C findings are advisory only and do not consume the B allowance.

**Current language state (2026-12-17).** The language agent applied the held wording (R3, R4, R5, L46, L47), the contract's B4 reading insertions, the B2 radical/wording fixes and the M1 wording. Re-count: **0 open A, 0 open B, 1 open C** (L07, accepted, never blocks), pinyin 0 sandhi / 0 drift, all student-visible blocks reviewed. **Language gate: PASS for B1–B4** on the hashes recorded in `CFCS_R6_Language_Review.md`; the language-side edits remain provisional until John signs them. The structure verdicts in section 7 predate these edits and must be re-signed on the same hashes before publication.

## 5. What the language reviewer runs for a verdict

1. `pypinyin` available; `python3 pinyin_sync.py content_bN.json` (report-only) exits 0 with 0 sandhi and 0 drift.
2. Re-check the signed patch list from `CFCS_R6_Language_Review.md` against the final content; count open A/B/C per book and per unit.
3. Write the language section of `CFCS_R6_Gate_Status.json` against the exact content hash reviewed.
4. Do not change content while holding a PASS; any change invalidates it.

## 6. Not in this proposal

- No change to `validate_governance.py`, `r5_check.py`, `render_r5.py`, `build_backmatter.py`, the ledger, schema or progression table.
- Structural thresholds are stated by the structure agent in section 7.
- No new ruling on series size; LEDGER-0320 stands (three shipped books, Book 4 a retained draft).

## 7. Structure gate — severity and thresholds (structure agent)

**Machine checks, all required, zero tolerance.** Any one failing is `BLOCK`.

| Check | Pass condition |
|---|---|
| `validate_governance.py content_bN.json` | 0 errors, 0 warnings |
| `r5_check.py` | 0 failures |
| `r6_structure_check.py` | 0 failures (notes are counted as S-B below) |
| `pinyin_sync.py content_bN.json`, report only | 0 sandhi, 0 drift |
| `build_backmatter.py content_bN.json` | changes no byte (generated blocks are current) |
| `render_r5.py` | changes no byte of the reader HTML the PDF is printed from |

**Findings.**

- **S-A (hard).** A printed promise the book breaks, a broken series invariant, a wrong or missing answer key, an exercise a student cannot do, or a student-visible character with no reading where one is required. Any open S-A ⇒ `BLOCK`.
- **S-B (coverage or consistency gap the student still gets through).** Includes each unit with a core character absent from its own 课文 and 拓展阅读.
- **S-C (balance, advisory).** Vocabulary rows, culture terms, `i_can` counts, text length inside the printed limits, gloss style. Never blocks until John sets bands for them.

| Zone | machine checks | open S-A | open S-B | core characters missing in any one unit | Verdict |
|---|---|---|---|---|---|
| Green | all pass | 0 | 0 | 0 | `PASS` |
| Amber | all pass | 0 | 1–2, each waived in writing | ≤ 1 | `PASS_WITH_WAIVERS` |
| Red | any fails | ≥ 1 | ≥ 3 | ≥ 2 | `BLOCK` |

A decision John has not yet ruled, where the books are legal under either answer, is listed as one S-B waiver.

**What the hash must cover.** `content_sha256` alone does not protect the PDF: a change to `render_r5.py`, `build_backmatter.py` or `support_pinyin.json` alters the page without altering the content file. The record should also carry `reader_sha256` (the `_r5_reader/bookN.html` that was reviewed), and a mismatch on either hash is `BLOCK`.

**No publication while blocked.** The structure agent will not build or publish a PDF of a book while either side is `BLOCK` or unsigned. Nothing in the tooling enforces this yet. The four stale `_r5_reader/book*_R5v1.pdf` files (commit `bd811f9`) have been **removed** in Round 6 under the delegated decision recorded in `CFCS_R5_DECISIONS_OPEN.md`; PDFs are now ignored build artifacts, and the reader index no longer links them.

**Structure verdicts re-verified 2026-12-18 on the hashes below (provisional; not signed by John).** The structure agent re-ran the contract section 3 sequence itself (pinyin repair, `pinyin_gen.py --support`, `build_backmatter.py` twice, `validate_governance.py`, `r5_check.py`, `r6_structure_check.py --table`, `render_r5.py --teacher` twice) and every machine check is green for all four books:

| Check | Result |
|---|---|
| `validate_governance.py content_b{1,2,3,4}.json` | 0 errors / 0 warnings each |
| `r5_check.py` | 0 failures |
| `r6_structure_check.py` | 0 failures / 0 notes (every core character is in its own unit's 课文 or 拓展阅读, B1-B4) |
| `pinyin_sync.py` report only | 0 sandhi / 0 drift, all four books |
| `build_backmatter.py` | no byte change on a second run |
| `render_r5.py --teacher` | no byte change on a second run; student editions carry no answer element, each teacher key has 96 entries |

**One new S-A was found and fixed in this pass.** The language edit `B2U3#10` stem 3 (`秋天风不大，＿＿不太冷。`) made the stored key `但是` illogical: a light wind leading to "not too cold" is cause and effect, so `所以` fits better, and a student who put `所以` there and `但是` in stem 2 was marked wrong for the more logical answer. Field patch: B2U3, `exercises` item 10, `stem_zh[2]`, `秋天风不大，＿＿不太冷。` -> `春天风很大，＿＿不太冷。` (both clauses are already in the printed 课文: `春天不冷也不热。春天风很大`). `但是` is now the only fit for stem 3, which forces `所以` into stem 2; the answer key `因为 / 所以 / 但是 / 非常` is unchanged. No Chinese was added. Provisional until John signs.

| Book | Open S-A | Open S-B | S-C (advisory) | Structure verdict |
|---|---|---|---|---|
| B1 | 0 | 0 | none recorded | `PASS` |
| B2 | 0 | 2 waived (过节 in U7; 老朋友/小朋友/友好/很高/长高/很矮/我和你 in U8, unexercised must-know words; waivers in `CFCS_R6_Exercise_Findings.md`) | 1: B2U7#10 now allows reuse, so `这一日` is also acceptable beside the keyed `这一天` (teacher note: accept both). The two earlier prompt-honesty notes are resolved by the language edits. | `PASS_WITH_WAIVERS` |
| B3 | 0 | 0 | 3: culture bodies sit exactly on the 230-Han floor in U2, U4, U8 (inside the limit) | `PASS` |
| B4 | 0 | not counted | not counted | retained draft (LEDGER-0320); no publication verdict. Machine checks green, 0 coverage notes, 课文 <= 550 and 拓展阅读 <= 418 Han in every unit. |

Hashes (the structure verdicts, and the language verdicts where unchanged, are on exactly these):

| Book | `content_sha256` | `reader_sha256` (`bookN.html`, student) | teacher key (`bookN_teacher.html`) |
|---|---|---|---|
| B1 | `40b7e9bb3c5d43eb819e18fb6dd380aaccc482554c011c9166dedb98321668ed` | `158d34c90c504c6d49ffd010c895290b14cc847d2eb860b3b5b89f91544ba005` | `9515d6d880e548d40021fd71e61b0e143e01350bcc75ad2055555f90946e9136` |
| B2 | `66a8b699b898019d25c55e4930d343a3e33d41f2e006a833bb97d97021d288f2` | `3460287ed12a565117fc61a2892d71fbcd829c6c3bf9026a79da42592a323f84` | `feabea8c675d97fbe71cd44a79fa725f30bd64bfb5a8653ba788e5a283345b7d` |
| B3 | `63e1afc65598569639732bf007ec219a89e1c5687f7d3f636e1ee1ea63d177d9` | `aa2ff35c126dbb99c767ed5db9033119bf16b6bc07b524c9cf0e1d06857a9ff4` | `db8733af9a9df74827ca4e5406116fab37ffd2d672682b07b68d3746065249f9` |
| B4 | `521fff935bc9d44c0c9d3fd96e456e700d9e245d84c7b7e8e443fc3821724dd2` | `3470c293327fbfcc6879f4cd2eec9fe0e61cd86cfd3b7ed5afd71e704618369b` | `bb38d37706ba59d08fdf9b39aa78e58abb7c1e255be0b007775ea7edc0b2a79a` |

**B2 is the one book where the two sides no longer share a hash.** B1, B3 and B4 hashes are identical to those the language verdict was signed on, so the language `PASS` stands for them. B2 content moved from `f6f0b8d5...` to `66a8b699...` because of the single stem above, so the language `PASS` on B2 is **stale** until the language side re-confirms that one stem on the new hash (the only changed string is `春天风很大`, taken from the printed 课文). This answers the note in section 4 that the structure verdicts predate the language edits: they no longer do.

**No publication while blocked.** No PDF of any book has been built, and none exists in `_r5_reader/`. `CFCS_R6_Gate_Status.json` was created on 2026-12-18 after John signed (B2's language side is recorded as stale there). Nothing in the tooling enforces the gate yet.

## 8. Convergence rule — how the two sides stop chasing each other (structure agent proposal, for John)

**The problem.** Section 2 resets both verdicts on any content change. With two agents that each may edit, a "you first" loop is possible: a structure patch makes the language verdict stale, a language re-edit makes the structure verdict stale, and so on. This section bounds the loop. It is a proposal; it changes no validator, script, schema or ledger, and it is not in force until John signs.

**8.1 Only a hard break reopens anything.** A late edit is judged against the same amber thresholds as any other content (sections 4 and 7), not against green. So:

| What the edit causes | Effect |
|---|---|
| New open **S-A** or **A** | Blocks. Must be fixed or ruled by John. |
| New **B** / **S-B** that stays inside the amber band | Does not block. Record it, waive it in writing, fix it in the next revision. |
| **C** / **S-C** | Advisory. Never reopens the other side's verdict. |

A side may not hold the book back for a break that is B/C-level on its own scale. It records the finding and signs.

**8.2 Delta confirmation instead of a full re-review.** When the other side's hash is stale only because of a late edit, that side may **carry its verdict forward** by confirming the delta, provided all of these hold:

1. The diff touches at most **5 student-visible strings in at most 2 units** of the book (proposed band, John to set).
2. No generated block is edited by hand, and no new vocabulary row is added.
3. The full machine suite (section 7 table, plus `pinyin_sync.py` report-only) is green on the new hash.
4. The reviewer reads **only the changed strings** and the items that depend on them (for a stem: its key and the other stems that share the options).

A larger diff needs a full re-review. A delta confirmation writes the new hash into that side's record with the note "carried forward by delta, strings: …".

**8.3 Structure patches may not introduce new Chinese.** A structure patch is limited to (a) recombining Chinese already printed in the same unit, or (b) changing a key to match the stem. The B2U3#10 patch above is of this kind. This is what makes the language side's delta check cheap: a patch built only from already-reviewed text cannot create a new idiom defect. If a structure fix would need new Chinese, the structure agent records it as a finding and the language agent writes it.

**8.4 Language edits carry a structure-impact line.** Every language edit that touches an exercise stem, an option list or a prompt must be handed over with the unit, the item number, the old string, the new string, and "key unchanged / key now …". The structure side then checks that item, not the whole book. This is the check that would have caught B2U3#10 on the day of the edit.

**8.5 Round cap.** At most **two delta rounds** after a side first signs (hash H1, then H2). If a hard break (S-A or A) is still open after round 2, neither agent keeps editing: the finding goes to John with both sides' preferred fix and he rules or waives. John's ruling closes the round.

**8.6 One last hash.** The hash John signs is the final one for that book. After John signs, any further edit is a new revision and follows section 2 in full. This keeps the cap from being a licence to keep re-opening a signed book.

**8.7 Applied now to B2.** B2 is at round 1: the structure patch produced H1 (`66a8b699…`), one string, from already-printed 课文 text, inside 8.2 and 8.3. Delta request to the language side: confirm that `春天风很大，＿＿不太冷。` (B2U3 `exercises` item 10, stem 3) is not an A-level defect, with key `因为 / 所以 / 但是 / 非常` unchanged. If it is not A-level, the B2 language `PASS` carries to H1. A B/C remark on the stem is recorded, not patched, and does not reopen the loop.

**8.8 What this does not change.** No PDF is built while either verdict is missing, stale, or `BLOCK`. Nothing here weakens section 1: both sides still sign the same hash. It only fixes *how* a stale verdict is brought current.


## 9. Pedagogy gate — the third side (added 2026-12-19, run 2, under John's delegation; unsigned)

John asked for a reviewer that owns text form and level after the B1U1 text passed both sides twice. From this date a book is publishable only when **three** verdicts are `PASS` or `PASS_WITH_WAIVERS` on the same content hash: language (§3–5), structure (§7) and **pedagogy** (this section). §1 is read with three sides wherever it says two.

- **Who:** the pedagogy reviewer, `CFCS_Pedagogy_Reviewer.md`. Never the session that wrote the change. A verdict written by the author's own session is recorded with `"independent": false` and does not make a book publishable.
- **What:** Oracle D11 (text form), D13 (level, both directions), D14 (sequence logic: nothing before it exists; no review in the first unit).
- **Machine checks, zero tolerance:** `pedagogy_check.py` prints no unwaived location; `r5_check.py` 0 failures (it now enforces D14); `cfcs_ladder_check.py` 0 FAIL.
- **Severity and thresholds:** P-A / P-B / P-C and the zones in the reviewer contract §5.
- **Precedence:** on wording, the language agent's naturalness verdict outranks the pedagogy reviewer (John, 19 Dec). On form, level and sequence, the pedagogy reviewer rules; a disagreement goes to John with both views.
- **John's observations:** the pedagogy side cannot sign `PASS` while an observation in its lane is open in `CFCS_John_Observations.md`.
- **Record:** `CFCS_R6_Gate_Status.json` carries a `pedagogy` object per book beside `language` and `structure`.

## 10. Exercise-design gate — the fourth side (added 2026-12-19, run 3, under John's delegation; unsigned)

John, 19 Dec 2026 (observations O7, O9, O10): exercise sets repeated their own questions (B1U1 items 10 and 16 identical, items 9 and 16 similar; the same pattern in later units and books) and no reviewer read the set as a design. Run 3 adds a fourth side.

- **Owner:** the exercise-design reviewer, `CFCS_Exercise_Design_Reviewer.md`, run with `exercise_check.py` (locate-only; codes ED1–ED12). Never the session that wrote the change (§2 of that contract).
- **Verdict:** `PASS` for a book when `exercise_check.py` reports 0 fails for it, every advisory (ED8, ED9, ED10, ED12) has a reader verdict in `exercise_design_waivers.json`, and an independent reader has no open `E-A` or `E-B`.
- **Record:** `CFCS_R6_Gate_Status.json` gains `exercise_design` per book, on the same `content_sha256` as the other three sides.
- **Publishable:** language, structure, pedagogy and exercise design all pass on the same hash.
- **Lanes:** the language agent still outranks this side on wording; the pedagogy reviewer keeps text form and level. Convergence follows §8 (delta confirmation; at most two delta rounds before the remainder goes to John).
