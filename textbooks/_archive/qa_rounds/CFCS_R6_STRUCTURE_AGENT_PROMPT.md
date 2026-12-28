# Prompt for the structural agent — Round 6 re-verification and hand-off

You are the **structure agent** for the CFCS textbook series. The language agent has finished
the Round 6 language work. Your job is to re-verify the structure side on the current content,
re-sign the structure verdicts on the same hashes, and prepare the hand-off to John.

## Context and authority

- Repository: `/home/zni/projects/caseychinese-website`; work in `textbooks/`.
- `AGENTS.md` governs. `content_b1..b4.json` are the only authority for what is printed.
  **Never edit `CFCS_QA_Decisions_Ledger.json`** — only John writes ledger entries.
- `CFCS_R6_Joint_Gate_Proposal.md` is still a **proposal** awaiting John's signature. Do not
  treat it as a governing rule and do not create `CFCS_R6_Gate_Status.json` unless John signs it.
- The language agent's edits are **provisional until John signs** (AGENTS.md rule 3). Record
  findings; do not claim they are signed.
- John delegated decisions to the agents. The structure decisions already recorded are in
  `CFCS_R5_DECISIONS_OPEN.md` (Round 6, "delegated decisions" section): student/teacher reader
  split, stale PDFs removed, L07 not adopted, M1 optional-to-write/all-read, M4 `must_know` is
  the teaching list.

## What the language agent changed (read these diffs first)

Commit after `e31df9b` contains the language work. Changes are in `content_b1..b4.json`,
`support_pinyin.json` and regenerated `_r5_reader/`:

1. **B3 culture rewrites** — B3U1/U2/U3/U4/U7/U8 `culture.body_zh` + `body_en`: single-pass
   rewrites replacing the two-pass duplication (R3, R4, R5). All remain >=230 Han, same terms.
2. **B4U1 课文** — L46 `哪一个会是我的将来`, L47 `这对你们来说是一个挑战`, with the equal cut
   `王老师看了看，说` -> `王老师说`; the 课文 is still exactly 550 Han.
3. **B4 core-character gaps** — missing core characters written into the readings:
   U1/U6 in 拓展阅读, U2/U5/U7/U8 in 课文. Extension readings stay <=418 Han; 课文 <=550 Han.
4. **B2U6 radical corner** — repeated 亻 replaced with 宀 (家 / 室 / 字 / 宜).
5. **B2 wording** — B2U3#10 stem now `秋天风不大，＿＿不太冷。`; B2U5#10 and B2U7#10 prompts now
   state that an option may be used twice.
6. **M1 wording** — B1/B2 `dear_student` and the 拓展 / 核心与拓展 conventions in all four books
   say everyone reads the 拓展 card and reading; writing the extra characters is optional.
7. Patch-list statuses updated: R3/R4/L46/L47 applied (provisional); L07/L07b closed; L03/L03b
   superseded by S02/S02d; R5 marked done.

## Current verified state (language session, 2026-12-17)

Run with `/home/zni/.venv/bin/python3` (pypinyin 0.55.0 is installed there):

- `validate_governance.py content_b1..b4.json`: 0 errors / 0 warnings each.
- `r5_check.py`: 0 failures.
- `r6_structure_check.py`: 0 failures / **0 notes** (the previous B4 coverage notes are gone).
- `pinyin_sync.py content_b1..b4.json` report-only: 0 sandhi / 0 drift each.
- `build_backmatter.py` and `render_r5.py --teacher`: idempotent.
- Student editions contain 0 answer/script strings; each teacher key has 96 entries.

Hashes the language verdict was signed on:

| Book | content_sha256 | reader_sha256 |
|---|---|---|
| B1 | `40b7e9bb3c5d43eb819e18fb6dd380aaccc482554c011c9166dedb98321668ed` | `158d34c90c504c6d49ffd010c895290b14cc847d2eb860b3b5b89f91544ba005` |
| B2 | `f6f0b8d55ecd23d8cf633dddc2d72d47aff644a12cab278692b2f8bdacc0a433` | `5810388de8bb1155f4cda4c15a2e1a6b3fee7d8e1831179f16fe097dde507f15` |
| B3 | `63e1afc65598569639732bf007ec219a89e1c5687f7d3f636e1ee1ea63d177d9` | `aa2ff35c126dbb99c767ed5db9033119bf16b6bc07b524c9cf0e1d06857a9ff4` |
| B4 | `521fff935bc9d44c0c9d3fd96e456e700d9e245d84c7b7e8e443fc3821724dd2` | `3470c293327fbfcc6879f4cd2eec9fe0e61cd86cfd3b7ed5afd71e704618369b` |

The language verdict is **PASS for B1–B4, 0 open A / 0 open B / 1 accepted C (L07)**, recorded
in `CFCS_R6_Language_Review.md`.

## What you must do

1. **Pull the latest commit and read the diff** for `content_b1..b4.json`,
   `CFCS_R6_Language_Review.md`, `CFCS_R6_Patch_List.json`, `CFCS_R5_DECISIONS_OPEN.md`,
   `CFCS_R6_Joint_Gate_Proposal.md`, `CFCS_R6_Exercise_Findings.md` and the regenerated reader.
2. **Re-run the contract section 3 sequence yourself** (do not trust the language agent's run):
   ```
   cd textbooks
   /home/zni/.venv/bin/python3 pinyin_sync.py content_bN.json --fix
   python3 build_backmatter.py content_bN.json        # twice
   /home/zni/.venv/bin/python3 pinyin_gen.py --support content_b1.json content_b2.json content_b3.json content_b4.json
   python3 build_backmatter.py content_bN.json        # twice
   /home/zni/.venv/bin/python3 validate_governance.py content_bN.json
   /home/zni/.venv/bin/python3 r5_check.py
   /home/zni/.venv/bin/python3 r6_structure_check.py --table
   python3 render_r5.py --teacher
   ```
   Confirm no byte changes on a second run. If any check fails, report it; do not paper over it.
3. **Re-verify the exercise audit is still valid.** The language edits touched B2U3#10 (stem),
   B2U5#10 and B2U7#10 (prompts). Check the stored answers still match the edited stems
   (`B2U3#10` answer stays 因为/所以/但是/非常; the reuse statements do not change keys). The
   B3 culture rewrites and B4 reading insertions do not touch exercise items. If you agree,
   record that no exercise key changed. The audit record is `CFCS_R6_Exercise_Findings.md`.
4. **Check the structure constraints on the new text:**
   - B4 课文 <=550 Han; B4 拓展阅读 300–418 Han; B3/B4 culture body >=230 Han; terms >=6.
   - Every B4 core character is now in its own unit's 课文 or 拓展阅读 (`r6_structure_check.py`
     should show 0 notes).
   - B2U6 radical is 宀 and does not repeat a radical corner used in B1–B2.
   - M1 wording says everyone reads the 拓展 card/reading; writing is optional. M4 remains a
     recorded decision (`must_know` is the teaching list) with no schema edit.
5. **Update the structure half of `CFCS_R6_Joint_Gate_Proposal.md` section 7** on the new
   hashes: state your verdicts (B1/B2/B3/B4) and the S-A/S-B/S-C counts. B2 still has the two
   S-B coverage waivers (B2U7 `过节`, B2U8 `老朋友/小朋友/友好/很高/长高/很矮/我和你`) and the
   two S-C prompt-honesty notes are now resolved by the language edits. B4 remains a retained
   draft (LEDGER-0320) with no publication verdict.
6. **Update `CFCS_R6_Exercise_Findings.md` and `CFCS_R5_DECISIONS_OPEN.md`** only where the
   structure record needs the new hashes or the re-signed verdicts. Do not rewrite the language
   findings; do not write to the ledger; do not edit schema/validator/progression silently.
7. **Prepare the hand-off to John** (not a publication): list what John must sign — the
   gate proposal, the provisional language edits, the provisional structure verdicts — and
   confirm that **no PDF is built or published while either side is unsigned or stale**.
   If John has signed the gate proposal, create `CFCS_R6_Gate_Status.json` with both verdicts
   and both hashes per book; otherwise leave it absent.

## Hard rules

- One source per fact; never hand-edit generated blocks (`front_matter.contents`,
  `back_matter.*`, `unit.s_support`, `review.recycle_words`, `review.recycle_pinyin`,
  `read_chars`, `assumed_prior_recognise`).
- Every content edit changes the hashes and resets both verdicts to BLOCK until re-signed.
- A disagreement between ledger and content is a finding to report, not a patch to apply.
- Do not publish a PDF of any book while a verdict is missing, stale, or BLOCK.
