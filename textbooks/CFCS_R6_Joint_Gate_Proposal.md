# CFCS Round 6 — Joint PDF-publish gate (PROPOSAL, needs John's signature)

Status: **PROPOSAL, not yet a governing rule.** Per `AGENTS.md` rule 7 it is listed in `CFCS_R5_DECISIONS_OPEN.md` (Round 6, item 6) and changes no validator, build script, ledger, schema or content file.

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

**Current structure state (2026-12-16, after the exercise audit; not a signed verdict).** Machine checks pass for all four books. The D2 exercise audit has now been run on all 384 items: `CFCS_R6_Exercise_Findings.md`. All raw S-A findings were fixed or recoded as OPEN with a marking guide; zero open S-A remain after the patches.

| Book | Open S-A | Open S-B | State |
|---|---|---|---|
| B1 | 0 | 0 — M1 resolved (optional to **write**, all students read the 拓展 card and reading) | `PASS` on the structure side |
| B2 | 0 | 2 waived — must-know words 过节 (U7), 老朋友/小朋友/友好/很高/长高/很矮/我和你 (U8) unexercised; 2 advisory S-C prompt-honesty notes | `PASS_WITH_WAIVERS` on the structure side, both waivers written in `CFCS_R6_Exercise_Findings.md` |
| B3 | 0 | 0 — M1 resolved; B3U8#3 key corrected and three listening word banks made script-faithful | `PASS` on the structure side |
| B4 | 0 | six units short of core characters; several must-know words unexercised | retained draft (LEDGER-0320): not published, no verdict needed |

The reader now separates student and teacher editions; hashes for both sides of the gate are in `CFCS_R6_Exercise_Findings.md`. The language side has not re-counted since the patches. **No book can be published today** until the language verdict exists on the same `content_sha256` and `reader_sha256`.
