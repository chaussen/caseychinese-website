# CFCS series — status of decisions carried into the work

Date: 14 December 2026. This file is the live list of decisions that have been taken but not yet applied to `content_b1..b4.json`, so that no session has to reconstruct them from chat. When an item lands in the content, it moves from **Open** to **Done** here and its ledger entry changes disposition.

## Closed in this round

| Decision | What was decided | State |
|---|---|---|
| R5 D3 — three books in 明明's bag | 我的书包里有**三本**中文书、一本笔记本, everywhere | **Applied**: B1U7 speaking model (zh, pinyin, en) and extension reading (zh, pinyin). Ledger-0319 `fixed`, 0266 `superseded`, 0320 records the sign-off. |
| Series length — three textbooks | Foundation, Elementary, Intermediate ship; Book 4 (Senior) is a retained draft, validated and rendered but not part of the series | **Recorded** in `Content_Schema_v2_1.md` and LEDGER-0320. No content edit needed: B3 says "your third Chinese book", B4 says "three books behind you". |
| R5 P1 / LEDGER-0318 — no 课文 pinyin in Bands 3–4 | line_pinyin stays authored, not rendered | **Applied** in `render_r5.py`. Ledger `accept-as-designed`. |

## Open — waiting on a decision

| Item | Question put | Default if no answer |
|---|---|---|
| P3 — B4 length | Accept that B4 runs at its printed figure + 10% ceiling (B4U1 551 / 550) and either move the printed figure to 440–550 or accept a standing headroom report | Apply the ceiling rule as written; trim nothing; report headroom |
| P4 — culture floor | Flat B3 floor 230 (level with B2's 227.5 median) or tiered 230/260/290 | Tiered 230/260/290 (raises B3–B4, cuts nothing above a floor) |
| P2 — review_rows carrier | `review.recycle_words` (already present in B3U2–U8, B4U2–U8) as the generated review-word field | Use `review.recycle_words` |
| P10 — radical replacements | Five repeated slots (B2U6 亻, B3U3 氵, B3U5 讠, B3U6 亻, B3U7 艹) | Keep the repeat with a revisit label that goes further |
| P15 — canonical kind list | Adopted list is in the consolidation doc §6.3 | Enforce it in `r5_check.py` |
| P11/P14 — one series instruction lexicon | Merge the four per-book lexicons (61/38/41/38, union 90) and add 指 字 花 属 色 | Leave per-book until signed; the merge rewrites every `s_support` |

## Open — decided, not yet applied

| Decision | Scope | Owner of the next step |
|---|---|---|
| R3 close-out (P2(a), P3, P4) | Remove 8 B4 review radical hunts and 8 day-2 hunts; add the four missing `validate.py` checks; Saturday = Chinese school at 5 locators | Content fix pass |
| F1 six blockers | 卡片 个→张 (7 places), 十分 gloss, 世界 tiānxià, 反过来 gloss, B4U4 true/false key, B4U5 招聘 blank | Content fix pass — **the only user-facing errors still in the books** |
| F2 pinyin transcription | Regenerate listed lines; pinyin is authored data | Content fix pass |
| F4, F6, F7 | Measure words, EN/ZH parity, 59 minors | Content fix pass |
| P5 review scope | 95 entries: B3 U2/U3 (0/16), partial U4/U7/U8, B3U8 current-unit words, B4 15/19 | Content fix pass |
| P6 B4 writing length | 10–12 / 12–14 / 14–16 by unit | Content fix pass |
| P8 family tasks | 27 ask-family tasks rewritten; 39 audience tasks gain *or record yourself* | Content fix pass |
| P9 L-stream | 2/3/4/4 items per unit; split `write_sentence` / `write_paragraph` | Content fix pass |
| P13 `optional` | Field removed from 384 items | Content fix pass |
| P15 listening | `listening` → `listen_answer` in 24 B2–B4 items, `listen_point` out of B4 | Content fix pass |
| P12 palette | 66 distinct never-taught characters in strict contexts | Content fix pass + a schema decision on proper nouns |
| LEDGER-0317 回乡偶书 | Retitle B3U4 to *Coming Home, Written on the Spot*; B4U6 recitation → 王维《九月九日忆山东兄弟》, gloss unsigned | Content fix pass |

## Known rule gaps (need a schema edit, not a content edit)

1. **Names.** The governance validator has no cast-name exemption: 明 (明明) is W only at B2U8, so every 明明 in Book 2 from U1 is a breach. Fixed in `r5_check.py` by not re-implementing the scan; needs to go into `validate_governance.py`.
2. **Proper nouns in culture-card example sentences.** The culture exemption covers `culture.body_zh` only. B4's dynasty and geography cards carry 华 墨 尔 巴 戈 拉 族 治 宗 墓 迪 维 矿 瑞 金 当 — 16 characters that are correct content and unreadable under the current rule.
3. **B1U8 生肖 colours.** 属 猪 猴 色 虎 蛇 鸡 鼠 appear unglossed in B1U8 culture; 属 is taught at B4U6 and 色 is in no book (a related sighting was declined in LEDGER-0059, B1U8 culture body_zh). Settle with the P11 lexicon merge rather than a one-off edit.

## Environment note

The packaged library validator was written out again by Claude and never checked against a byte-exact master (the folder has since been deleted after consolidation). Everything it encodes is now either reproduced in `validate_governance.py`, encoded in `r5_check.py`, or listed above as open. When a future agent produces a different version of a rule file, it is a proposal until it is reviewed in this repository and signed.


## Provenance of the files deleted in commit (this commit)

`textbooks/library-rules/` was removed after consolidation. It had arrived as a package (14 Dec 2026) whose own README admitted that two of its files were "written out again by Claude" and three were "not byte-checked". Its contents, and what happened to each:

| Library file | Disposition |
|---|---|
| `character_progression_v2.json` | **Adopted verbatim**. Repo copy is byte-identical (`cmp` clean). The only authoritative file in the package. |
| `validate.py` | **Merged** into `textbooks/validate_governance.py` (same file, working-directory assumption removed so it resolves the progression next to the content). It is a reconstruction, not a byte-exact original — treated as the better engine, not as law. |
| `build_backmatter.py` | **Superseded** by the repo copy (23,405 B vs 20,736 B). The library copy `from validate import strict_strings, cum_WR, s_set, ...` and was only buildable inside `library-rules/`; the repo copy is self-contained, has a broader strict-context scan (no `prompt_zh` / `find_task` exemption), and produces byte-identical output on all four books. |
| `Content_Schema_v2_1.md`, `S_Tier_Policy.md`, `CFCS_QA_Oracle_v1_3.md`, `Rebuild_Workflow_v4.md` | **Copied** to the repo root first (identical bytes). |
| `README.txt` | Read; its provenance statements are recorded above. |

Nothing was deleted before being either adopted, merged, or replaced by a file verified to produce the same output. The verification is in section 10; the full reconciliation is in `CFCS_R5_Rule_Library_Consolidation.md`.


## Rule added 14 Dec 2026 (John): vocabulary follows content

When several options exist, prefer enlarging the vocabulary over simplifying or dropping correct content. Applied in this fix pass by adding L-tier vocabulary rows (with pinyin and English) for words needed by the text, exercises and culture blocks, and by adding culture glosses where the relaxed culture palette needed them. No textbook sentence was rewritten to make it fit a smaller word list.

## blocker status after this pass

- B1U3 张 + 一张 vocabulary row + 张 in `s_support`; all six worksheet 个 → 张.
- B2U1 十分 = quite; 一分 = one minute; 十点十分 stays on the 点 card.
- B2U4 世界 shìjiè; 天下 dropped per John (old/literary form not wanted).
- B3U8 倒过来 added as a vocabulary row (pinyin/English) and in `s_support`; 反过来 = the other way round; comprehension question, exercise 11 and the true/false stem corrected.
- B4U4 key ✓.
- B4U5 stem `这家书店在招＿＿周末的店员。` keyed 聘.

Applying the new vocabulary rule also cleared every remaining closed-vocabulary and culture-gloss breach in all four books, and brought all texts and readings within the printed +10% ceilings (B1U8 reading 93→80; B2U2 266→264; B2U6 272→264; B4U1 551→550). `validate_governance.py` now reports 0 errors / 0 warnings for B1, B2, B3 and B4.

Note: `r5_check.py` reports extra vocabulary-repeat failures because the newly added rows repeat words across units. Those are pending conversion to `review_rows` under P2; they are not palette failures.