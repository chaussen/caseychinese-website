# CFCS series — status of decisions carried into the work

Date: 14 December 2026. This file is the live list of decisions that have been taken but not yet applied to `content_b1..b4.json`, so that no session has to reconstruct them from chat. When an item lands in the content, it moves from **Open** to **Done** here and its ledger entry changes disposition.

**Status at the end of this fix pass: every Round 5 decision in the questionnaire has been applied.** Both gates are green on all four books: `validate_governance.py` reports `0 error(s), 0 warning(s)` and `r5_check.py` reports `0 failure(s)` for each band.

## Closed in this round

| Decision | What was decided | State |
|---|---|---|
| R5 D3 — three books in 明明's bag | 我的书包里有**三本**中文书、一本笔记本, everywhere | **Applied**: B1U7 speaking model and extension reading. LEDGER-0319 `fixed`, 0266 `superseded`, 0320 records the sign-off. |
| Series length — three textbooks | Foundation, Elementary, Intermediate ship; Book 4 (Senior) is a retained draft, validated and rendered but not part of the series | **Recorded** in `Content_Schema_v2_1.md` and LEDGER-0320. |
| R5 P1 / LEDGER-0318 — no 课文 pinyin in Bands 3–4 | `line_pinyin` stays authored data; the renderer does not print it | **Applied** in `render_r5.py`. |
| F1 six blockers | 张, 十分 = quite, 世界 shìjiè (no 天下), 倒过来, B4U4 key ✓, B4U5 招＿＿聘 | **Applied**; LEDGER-0321. |

## Applied in this fix pass (Round 5 questionnaire, all bands)

| Item | What is now in the books and the tooling | Ledger |
|---|---|---|
| P2, P5, P13, P15 | 195 repeated vocabulary rows removed and regenerated as `review.recycle_words`; `must_know` 12/14/16/18 in every unit; 384 `optional` keys removed; Stream S skip-L rule printed in every book; canonical exercise kinds, `listen_answer` with `script_zh` in B2–B4, `listen_point` kept in B1, B4 item 12 `write_paragraph`; review reads the previous unit's core + extension across book boundaries, with a labelled Book-2 recap in B3U1/U2 | 0322 |
| P7, P11, P14 | S support cumulative within a band; every supported character carries a printed reading; identical, generated front matter in all four books (support page and one-page instruction lexicon with 指 and 字); B3 gains the 书上跟你说话的字 convention; B1 take-home, I-can, exercise prompts, review and culture prose carry pinyin produced by the F2 method | 0323 |
| P4, P6, P8, P9, P10, P12 | Flat culture/speaking floors on all eight B3/B4 units; B4 writing ramp 10–12 / 12–14 / 14–16; every ask-family task self-contained and read-to-family tasks gain *or record yourself*; L streams 2/3/4/4 with twelve items per unit; repeated radicals replaced and B4 radical hunts removed; never-taught characters handled per occurrence with pinyin support and culture glosses; all 88 proposed findings applied | 0324 |
| LEDGER-0317 | B3U4 keeps 回乡偶书 with the signed English title; B4U6 now recites 王维《九月九日忆山东兄弟》 with an unsigned gloss and matching I-can and homework | 0317 closed, 0325 |

### Where John's sign-off is still needed

The decisions are applied, but newly authored Chinese is provisional until signed (P16):

- `textbooks/_r5_book1_report.md` — 101 changes; check the U8 answer-key frame, the U8 课文 merge forced by the 176-character ceiling, and the 58/61/63 count in `s_tier_policy.band_1_note`.
- `textbooks/_r5_book2_report.md` — 102 changes; check the one-row 过 compromise (both readings in one row plus 吃过), the D15 English wording and the extra U6 day-3 solo role-play.
- `textbooks/_r5_book3_report.md` — 215 changes; check the five radical replacements (钅, 木, 纟, 目, 土), eight new listening scripts, extended culture/speaking prose and the two recap lists.
- `textbooks/_r5_book4_report.md` — check the eight listening scripts, the B4U6 poem gloss and appreciation prompt, the P12 皇＿＿帝 frame, and the 16 new culture terms under Rule 9.

## Known rule gaps (schema/validator work, not content)

1. **Names.** `validate_governance.py` has no cast-name exemption: 明 (明明) is W only at B2U8. The books now declare such characters as S so the pages are legal, but the rule itself is still missing from the engine.
2. **Proper nouns in culture-card example sentences.** The culture exemption covers `culture.body_zh` only; B4's dynasty/geography cards carry correct but unexempted characters. Rule-9 glosses now carry the readings, but the schema has no card-level gloss field.
3. **B1U8 生肖.** The zodiac characters and 属/色 are now glossed in the culture block; a permanent instruction-lexicon entry was not made, because per-book lexicons were left as decided by P11.

## Environment note

The packaged library validator was written out again by Claude and never checked against a byte-exact master (the folder has since been deleted after consolidation). Everything it encodes is now either reproduced in `validate_governance.py`, encoded in `r5_check.py`, or listed above as open. When a future agent produces a different version of a rule file, it is a proposal until it is reviewed in this repository and signed.

## Provenance of the files deleted in commit (this commit)

`textbooks/library-rules/` was removed after consolidation. It had arrived as a package (14 Dec 2026) whose own README admitted that two of its files were "written out again by Claude" and three were "not byte-checked". Its contents, and what happened to each:

| Library file | Disposition |
|---|---|
| `character_progression_v2.json` | **Adopted verbatim**. Repo copy is byte-identical (`cmp` clean). The only authoritative file in the package. |
| `validate.py` | **Merged** into `textbooks/validate_governance.py` (same file, working-directory assumption removed so it resolves the progression next to the content). It is a reconstruction, not a byte-exact original — treated as the better engine, not as law. |
| `build_backmatter.py` | **Superseded** by the repo copy. The library copy imported from `validate.py` and was only buildable inside `library-rules/`; the repo copy is self-contained, has a broader strict-context scan and produces byte-identical output on all four books. |
| `Content_Schema_v2_1.md`, `S_Tier_Policy.md`, `CFCS_QA_Oracle_v1_3.md`, `Rebuild_Workflow_v4.md` | **Copied** to the repo root first (identical bytes). |
| `README.txt` | Read; its provenance statements are recorded above. |

Nothing was deleted before being either adopted, merged, or replaced by a file verified to produce the same output. The verification is in section 10; the full reconciliation is in `CFCS_R5_Rule_Library_Consolidation.md`.

## Rule added 14 Dec 2026 (John): vocabulary follows content

When several options exist, prefer enlarging the vocabulary over simplifying or dropping correct content. Applied throughout this pass by adding L-tier vocabulary rows (with pinyin and English) and glossed culture entries rather than rewriting correct sentences to fit a smaller word list.

## Blocker status after the first pass

- B1U3 张 + 一张 vocabulary row; all six worksheet 个 → 张.
- B2U1 十分 = quite; 一分 = one minute; 十点十分 stays on the 点 card.
- B2U4 世界 shìjiè; 天下 dropped per John.
- B3U8 倒过来 added as a row; 反过来 = the other way round; question, exercise 11 and true/false corrected.
- B4U4 key ✓.
- B4U5 stem `这家书店在招＿＿周末的店员。` keyed 聘.

Applying the vocabulary rule cleared every closed-vocabulary and culture-gloss breach and brought every text and reading within the printed +10% ceiling. The later structural pass removed the vocabulary duplicates that rule temporarily created; both validators now report zero on all four books.
