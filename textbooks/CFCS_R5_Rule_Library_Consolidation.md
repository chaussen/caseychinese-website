# CFCS rule library — consolidation and governing files

Date: 14 December 2026. Scope: reconcile `textbooks/library-rules/` against the copies actually used by this repository, decide which version governs, and record what still diverges. From this commit the repository is the only source of truth: future sessions read these files, not a packaged folder handed round between chats.

---

## 1. What the library is, and how exact it claims to be

`library-rules/` was packaged 14 Dec 2026. Its own README states the provenance of each file:

| File | Library copy | Claim |
|---|---|---|
| `character_progression_v2.json` | 48,011 B | Byte-exact copy of the original master |
| `validate.py` | 20,193 B | **Written out again by Claude from the library text**, tested 0/0 on the pre-R3 books |
| `build_backmatter.py` | 20,736 B | Rebuilt from the repo copy | 
| `CFCS_QA_Oracle_v1_3.md` | 30,983 B | **Written out again** from the library text |
| `Content_Schema_v2_1.md`, `S_Tier_Policy.md`, `Rebuild_Workflow_v4.md` | — | **Not byte-checked** |

So only one of the seven files is authoritative by construction, two are reconstructions, and three are unchecked. That is the gap this consolidation closes.

---

## 2. Finding: the repo's progression file was a derived index, not the master

| | repo (before) | library |
|---|---|---|
| Bytes | 56,702 | 48,011 |
| Top-level keys | `_note`, `characters` | `version`, `date`, `purpose`, `targets_per_unit`, `totals`, `unit_themes`, `characters` |
| Entry shape | `{character, tier, band, unit, pinyin, meaning_en: null}` | `{character, pinyin, band, unit, tier}` |
| `_note` | "Reconstructed from CFCS_QA_Reference_Pack.json first_taught.W" | — |

The repo copy said of itself that it was **reconstructed from the reference pack**, and the reference pack says of itself "DERIVED INDEX — NOT AUTHORITY". The master → derived index → used as master chain is exactly the drift you suspected. No content disagreement was found: all 464 entries are the same characters in the same order with the same band, unit, tier and pinyin; only `meaning_en: null` and the metadata were added.

**Action taken:** the library master replaces `textbooks/character_progression_v2.json` byte-for-byte, because the library calls it the master and it carries the version, date, targets and per-unit themes that the repo copy had lost.

---

## 3. Finding: the library validator is the better engine

| | repo `validate.py` (11,592 B) | library `validate.py` (20,193 B) |
|---|---|---|
| Budgets | `BUDGET` dict, warns outside printed ±10 | `DOC` / `ACTUAL` / `EFF` / `S_CAP`, ceilings = DOC + 10%, floors at measured actuals |
| Strict contexts | walks every field of every block, one skips | mirrors `S_Tier_Policy.md` exactly, with the S-by-construction exemption list |
| Culture | counts `glossed` as pale-legal, no enforcement | requires `glossed` with pinyin **and** English, fails otherwise |
| Recycling quota | not checked | checked |
| S-density cap | not checked | checked, per band, occurrence-based |
| Back-matter currency | not checked | regenerates the generated blocks in a temp copy and diffs |
| Exercise kinds | partial | checks `find_radical` only in Bands 1–3 |
| CWD | any | expects `build_backmatter.py` in the content's directory |

Both were run on the current content. The library one gives **0 warnings** and reports the same three classes of error the R5 review found (culture body not glossed, never-taught characters in strict contexts, length over ceiling) in every book — i.e. it is stricter, not wrong. Its one shortcoming is the CWD assumption and the fact that the governance precedence ("content wins") is implemented as numbers, not as a policy.

**Action taken:** the library validator becomes `textbooks/validate_governance.py`, with the CWD assumption removed (it resolves the generator and the progression next to the content file, not the working directory).

**Action for you:** the repo's reduced `validate.py` is kept until we agree to retire it. It is what the last two rounds' warning counts came from. Say the word and it goes, with its checks folded into `validate_governance.py`.

---

## 4. Disagreement: `kind: "listening"` is not in the canonical list

Schema v2.1 lists `kind ∈ listen_point | match | fill_blank | ask_answer | find_radical | reorder | read_answer | write_sentence | translate | draw_label | true_false | choose`, and then its own Amendment §3 adds `listening`. The library validator accepts whatever the content carries; it does not enforce a kind list. Your P15 answer asks for one canonical list enforced by the validator.

**Consolidated list adopted** (schema), replacing the union of v2.1 and the amendment:

`listen_point | listen_answer | match | fill_blank | choose | reorder | true_false | read_answer | ask_answer | write_sentence | write_paragraph | translate | draw_label | find_radical`

`listening` is renamed to `listen_answer` (the amendment's rename), `write_paragraph` added (P9/P15), `listen_point` retired after Band 2 and `find_radical` / `draw_label` retired in Band 4 (the retirements are content rules, not kind rules — a unit in the wrong band is a finding, not an invalid kind).

---

## 5. Disagreement: the validator reads the instruction lexicon per file

`validate_governance.py` takes `s_tier_policy.instruction_lexicon` from **the file being validated**. Each book carries its own. That is the right model for a book sealed and validated on its own band, but it makes the series inconsistent:

- B1's lexicon has 61 characters; B2, B3 and B4 have 38, 41 and 38.
- 说, 读, 写, 听, 画, 圈 and other B1 instruction words are in B1's list and **not** in B2/B3/B4's.
- B3's list carries 亚 利 英 数 各 段 难 换 案 全 快 成 正 度 钟 镜, which are content-shaped additions, not instructions.
- 字 is in no book's lexicon and is taught as W only at B2U2; 指, 花, 属 and 色 are in no lexicon at all. That is the R5-S03 defect, seen from the file side rather than the find side.

The books are written in one instruction register; three different lexicons is three different treatments of the same words. **Recommendation:** one series instruction lexicon stored once (a single `instruction_lexicon` entry in the reference pack or a `series_constants` field), printed on the front-matter page, with band-specific additions kept as a separate documented list. That is the practical form of your P11 and P14 answers. I have not merged them yet: merging changes what every book's S list contains, hence every `s_support`, hence the appendix, so it needs your sign-off first.

**Side effect to report now:** because B2/B3/B4 do not list 说 读 写 听 画 圈, the governance validator flags them as never-taught breaches when they sit in an exercise stem, an answer or a take-home task. The 明 breaches are the same thing for a name (明明). These are not content errors; they are lexicon errors, and they should be settled by the lexicon merge, not by editing the books.

---

## 6. Finding: the back-matter generator has two versions

The repo `build_backmatter.py` (23,405 B) is newer than the library's (20,736 B), and running each on a copy produces the same result on the current content — both leave all four books unchanged, and each book's front matter, appendix, review and `s_support` are current. The repo copy also imports nothing from the library, so the two are compatible.

**Action:** the repo copy governs. It is the one that has been run against the delivered books, and the currency check tests it, not the library copy.

---

## 7. Where the answers and the library still disagree

These need your ruling, because both documents were written by you and they now say different things:

| Item | Library says | Your R5 answer says |
|---|---|---|
| Exercise kinds | schema list plus `listening` | P15: one canonical list, no `listening`, `listen_answer` carries `script_zh` |
| Vocabulary rows | `ACTUAL` floor 41/51/27/24, rows cumulative: B2 has a floor of 51 and B2U7 ships 82 | P2: rows = new words only, floor applies to rows + `review_rows` |
| Culture ceilings | B2 culture body has no floor; `S_CAP` 35% | P4: B3/B4 culture body ≥ 230, terms ≥ 6 |
| Length | ceiling = printed + 10% | P3: same, but trim what exceeds (B4U1 551 > 550) |
| Recycling | `recycle_prior_W` ≥ 10/15/20/25 per unit | not restated in R5; P2 implies `review_rows` |
| `recycle_words` | schema v2.1 §4: optional in Bands 3–4; the delivered data already has it (B3U2–U8 and B4U2–U8 carry 12–14 words each, U1 empty) | P2 does not mention it, but it is the obvious carrier for "review rows" |

My reading: the library is the engine and the R5 answers are the rules, so the engine gets updated to serve the rules — except where the R5 answer is silent (`recycle_words`, recycling quota), where the library stands.

---

## 8. The drift that has no file to blame: the policy regressions

Three R3 answers never reached the content (P2(a) radical tasks in Band 4, P3 mechanical classes, P4 Saturday = Chinese school). That is not a library-versus-repo divergence — both copies of every file agree that the content should have changed — it is a missing build check. The consolidation therefore ships a check for the classes of defect that fell through, rather than relying on the next reviewer to re-read 384 blocks.

---

## 9. What is now in the repository

| File | Status |
|---|---|
| `character_progression_v2.json` | **Replaced** by the library master (byte-exact: `cmp` clean, version 2.0, dated 2026-08-22) |
| `validate_governance.py` | **New**: the library validator, CWD assumption removed |
| `Content_Schema_v2_1.md`, `S_Tier_Policy.md`, `CFCS_QA_Oracle_v1_3.md`, `Rebuild_Workflow_v4.md` | **Copied** to the repo root; previously only inside `library-rules/` |
| `CFCS_QA_Decisions_Ledger.json` | **v2.4**: `LEDGER-0266` superseded, `LEDGER-0319` drafted, provenance note added |
| `r5_check.py` | **New**: the Round 5 decisions no tool enforced — canonical kinds (P15), no `optional` (P13), family-task scan (P8), vocabulary rows/floor/must_know (P2), review scope (P5), culture and speaking floors (P4), plus the currency check |
| `library-rules/` | **Deleted after consolidation**; what each of its files became is tabulated in `CFCS_R5_DECISIONS_OPEN.md` |

`r5_check.py` currently reports **752 failures** across the series. That is the fix list, not a surprise:

| Class | Count | Answer |
|---|---|---|
| `optional` field still present | 384 | P13 removed it |
| vocabulary row repeats within a book | 166 | P2: move to `review_rows` |
| review scope (missing previous-unit characters; current-unit characters in review) | 95 | P5 |
| exercise kinds (B2/B3/B4 `listening`, B3/B4 `listen_point`, B4 `find_radical`/`draw_label` missing from the list) | 48 | P15 |
| `must_know` below the top of its range / rows below the floor | 25 | P2 |
| culture body, culture terms and speaking model below the floors | 34 | P4 |
| required take-home task that asks a family member a question | 27 | P8 |

Plus a separate count the check does not fail on: 66 take-home tasks mention a family member, 27 of which ask a question (the P8 rewrite list) and 39 of which are audience-only (the P8 "add *or record yourself*" list). Two figures in my questionnaire said 29 and 27; the true split is 27 and 39.

As fixes land, the count goes down and the check goes green.

## 10. Verification after the swap

| Check | Result |
|---|---|
| `cmp` repo vs library progression | identical |
| `python3 validate.py` (repo, reduced) | 16 warnings, 0 errors |
| `python3 validate_governance.py content_bN.json` | 14 / 13 / 8 / 10 errors (B1–B4) |
| `python3 r5_check.py` | 752 failures, 0 currency failures |
| `build_backmatter.py content_b4.json` on a copy | output byte-identical to the delivered file |
| `render_r5.py` | all four books and the index regenerate |

The governance validator's error count is unchanged by the progression swap, which is the expected result: it reads `band`, `unit`, `tier` and `pinyin`, all of which are identical in both copies.

---

## 11. Series length, and the loose ends before this commit

### 11.1 Three textbooks

Recorded as **LEDGER-0320** and in the schema's top-level section: Foundation, Elementary and Intermediate ship; Book 4 (Senior) is a retained draft — validated and rendered like the others so it can be reopened, but not part of the series.

This needs no content edit, which is the useful part. I checked every front-matter string in all four books for a promise of a fourth: **there is none.** B3's letter to the student says "这是你的第三本中文书" / "This is your third Chinese book"; B4's says you have three books behind you and that this one is different. The only places still describing the series as four are the governing documents and review artefacts — the Oracle's header ("four-band"), `D10_README.md` ("Bands 1–4"), and the R3/R5 questionnaires and findings. Those are historical records; I left the archive as written rather than rewriting it, and the schema now carries the current rule.

### 11.2 D3 closed

LEDGER-0266 `superseded` → LEDGER-0319 `fixed` with the three applied edits, and LEDGER-0320 records your sign-off. Content: B1U7 speaking model and extension reading both say 三本中文书 now, in Chinese and pinyin (and the English gloss). Verified: no 两本 left in B1U7, and no other unit in any book states the number.

### 11.3 Loose ends found, and what happened to each

| Loose end | State |
|---|---|
| Repo `validate.py` (reduced) next to `validate_governance.py` (governance) | Both kept; the reduced one for continuity only. `AGENTS.md` names the governance one as the check to run. |
| `library-rules/` unreviewed copies | Deleted after every file was adopted, merged or replaced by an equivalent; the disposition table is in `CFCS_R5_DECISIONS_OPEN.md`. |
| Ledger entries that quote text still present | Three: LEDGER-0259, 0277, 0290. All benign — the quote is the question or the stem, and the fixed answer or value is present. |
| Ledger `fix-pending` | One: LEDGER-0317 (回乡偶书), which is on the fix-pass list. |
| Ledger entry shapes | Not uniform: `applied`, `john_answer`, `part`, `decided_by`, `note` are optional, and LEDGER-0001–0003 have no `round`. Left alone deliberately — rewriting history for uniformity is a worse risk than the inconsistency. |
| Front-matter numbers | B2's "128 认一认 by the end of Book 2" is 8 a unit × 16 units, true; B3 88 core and B4 104 core match the files. No stale claim found. |
| Untracked files in the repo root | `.review/`, `audio-fix/`, the 校园阳光 mp3 series belong to other work and are not committed. |

### 11.4 Still clearly open

**P3** (B4 length), **P4** (culture floor tiering), **P2** (which field carries `review_rows`), **P10** (the five radical replacements) and **P11/P14** (one series instruction lexicon) now have written defaults in `CFCS_R5_DECISIONS_OPEN.md`. With no answer, the fix pass uses the default and marks the change provisional. The six F1 blockers are still in the books — the only user-facing errors left — and they are the first thing the fix pass touches.
