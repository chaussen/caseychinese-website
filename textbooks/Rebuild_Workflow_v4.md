# CFCS Textbook Rebuild — Session Workflow (v4)
**2026-08-23 · supersedes Rebuild_Workflow_v3.md.** Two actors: **Chat authors and audits content; Design renders.** Validation runs in Chat's own sandbox.
**Amended 2026-08-23 (Band 1 closed at U8): B1 actuals final; `validate.py` and `build_backmatter.py` are both multi-band; S density is measured over occurrences, not distinct glyphs.**

## Governance precedence (locked)
The **built content is the source of truth**, not the governing documents. `Content_Schema_v2.md` is reference. Where a doc figure and delivered content disagree, the content wins and the doc gets amended. When reconciling any count or density target, **prefer whichever number is higher**.

`validate.py` encodes this as three dicts — `DOC` (the standard), `ACTUAL` (measured from built units), `EFF` (the governing effective target). Update `ACTUAL` as a band's actuals settle; never lower `EFF`. A fourth dict, `S_CAP`, holds the per-band S-tier ceiling (see `S_Tier_Policy.md`); it is a tolerance, not a target, so the *higher* number is the looser one and it is set from measured actuals.

`ACTUAL` is the **floor** across a band, not its mean. Where individual units run above it — B1U7 ships 50 词语 rows and B1U8 ships 52 against a floor of 41 — that is the S-Tier Policy's preferred remediation working, not drift. Do not raise `ACTUAL` to the maximum; raise it only when the *lowest* unit in a closed band exceeds it.

## Files
One JSON per band: `content_b1.json` … `content_b4.json`. Never one blob.

**Project knowledge (permanent):**
1. `Content_Schema_v2.md`
2. `character_progression_v2.json`
3. `S_Tier_Policy.md`
4. `validate.py` — **multi-band; any Band-3-only copy is wrong for every band and must be replaced**
5. `build_backmatter.py` — **multi-band since Band 1 close; takes the band filename as `argv[1]`**
6. This file

**Attach per session:** the current band's `content_bX.json` (skip if starting a band from scratch). Nothing else. Authoring scaffolding (throwaway builder scripts, working notes) is **not** a project file and must not be kept — two copies of the content is exactly the failure the source-of-truth rule exists to prevent.

## Per-band budgets (Standard §2, subject to the precedence rule above)
| | B1 | B2 | B3 | B4 |
|---|---|---|---|---|
| Core W | 7 | 9 | 11 | 13 |
| Ext W | 3 | 4 | 5 | 6 |
| 认一认 R | 8 | 8 | 8 | 8 |
| 词语 rows | **41 (actual, floor)** | 18 | **27 (actual)** | 24 |
| 课文 汉字 | 120–160 | 180–240 | 280–350 | 400–500 |
| 拓展阅读 | 60–80 | 120–160 | 200–260 | 300–380 |
| 练习 items | **12 (actual)** | 10 | 12 | 12 |
| Recycled W in 课文 | ≥10 | ≥15 | ≥20 | ≥25 |
| S-tier ceiling | 60% | 35% | 20% | 20% |

Doc figures for B1 were 16 词语 and 10 练习; delivered units run 41–52 and 12. Higher wins, so 41 and 12 are the closed-band floor. The vocabulary inflation is deliberate — adding a row is the S-Tier Policy's own preferred way to legalise a word, and at Band 1 almost everything needs legalising.

**Band-specific rules that catch people out:**
- `paragraphs_pinyin` is **populated in Bands 1–2** (in both `text` and `extension.reading`), `null` in Bands 3–4.
- 诵读 pinyin mandatory Bands 1–3, and on all classical poems in Band 4.
- Bands 1–2 **chant only** — no `appreciation_prompt`. Band 4 adds one per poem.
- Band 4 Stream L adds extended-response tasks pitched at Years 9–10 (letter, report, speech, review). Band 3 does not.
- Items per unit (floor 12 unchanged): B1 18, B2 15, B3 15, B4 16. Open items (`ask_answer`, `write_sentence`, `write_paragraph`) are at least 33% of a unit's items in B1–B3 and 44% in B4; the open share does not fall from one band to the next. (John, J3 and J5, 2026-12-19.)
- Pacing: 36 teaching weeks a year is a guideline, not a rule. Units may be paced across more or fewer weeks and a book may continue across school years. (John, J8, 2026-12-19.)
- **B1U1 has no prior W.** The recycling quota clamps to what exists, so U1 needs 0 and U2 needs all ten of U1's characters. The `review` block at B1U1 is likewise authored as a *warm-up* on the unit's own R row — there is nothing earlier to review. It reverts to true retrospective review from U2.
- **Band 1 has no 吗.** It is W at B2U7 and absent from the B3 backbone, so B1 questions run on 是不是 / 有没有 / 呢 / 谁 / 什么 / 几 / V-not-V. B1U8 uses 你家过不过春节？ for exactly this reason.
- **B1U2 cannot count.** Numbers are B1U3. U2 therefore teaches 几/口 as the *question* frame and lists family members instead of totalling them; U3 supplies the answers.
- **B1/B2 `recognise_row` sets must be drawn from `assumed_prior_recognise` in `content_b3.json`** — 118 characters against 128 R slots, 10 spare. **Band 1 consumed 64. The 54 that remain must all be placed inside Band 2's 64 slots**, or whatever is left over becomes S in Band 3 and forces a Band 3 re-validation.

## The 54 characters Band 2 must place
`啊说走把从先然因为所怎现昨问答听话请回出觉非已经更但如自己事情东西北南次发意才跟比放工作带星期座房间楼离车日`

54 characters, 64 slots, 10 free. Several are already S in Band 1 via the instruction lexicon (说 走 问 答 听 话 请 出 自 己 带 到 行 前 后 面 …) — they have been *read* under pinyin support all through Book 1, so Band 2 is upgrading them from S to R, not introducing them cold. No Band 2 recognise card should be captioned as a character the student has never seen.

## Kickoff prompt (edit band, unit range, budgets)
> CFCS textbook rebuild. Build **B2U1–B2U2** to Standard v2 and Schema v2, characters strictly per character_progression_v2.json. Band 2 budgets: 9 core / 4 ext / 8 recognise; 18 词语 (floor — expect to run higher); 10 练习 (floor); 课文 180–240 汉字 with `paragraphs_pinyin` populated in both 课文 and 拓展阅读; 拓展阅读 120–160, both at the top of the window. Recognise rows drawn from the 54 unplaced characters listed in Rebuild_Workflow_v4.md. Carry over the s_tier_policy and per-unit `s_support` convention. Validate before delivering (budgets, closed vocabulary, density windows, blanks, 诵读 pinyin). Deliver `content_b2.json` plus a one-screen changelog and any poem glosses awaiting my sign-off. Content only — no styling talk.

## The loop
1. **You:** kickoff prompt + latest band file.
2. **Chat:** builds 2 units (3 if the session runs light), runs the validator, delivers band JSON + changelog + glosses to sign.
3. **You:** skim the Chinese, tick or edit glosses, keep the JSON as the new master.
4. Repeat to band end → Chat runs `build_backmatter.py content_bX.json` (front matter contents, appendix, review, `s_support`) → full-band QA → hand band JSON + Design_System + a Design handoff brief to Claude Design.
5. Next band. Order: **B3 ✅ → B1 ✅ → B2 → B4.**

## Band-end close checklist
- [ ] All 8 units pass `validate.py`
- [ ] `build_backmatter.py content_bX.json` run (it is idempotent; run it twice and diff to confirm)
- [ ] `front_matter.dear_student` and `conventions` authored
- [ ] Band W total matches Standard §2 exactly
- [ ] All poem glosses `gloss_signed_off: true`
- [ ] `instruction_lexicon` trimmed for the band and declared in `front_matter.conventions`
- [ ] Full-band QA report covering: content correctness · cross-band fit (backward *and* forward) · anything misleading for future sessions
- [ ] Design handoff brief written — **this is a separate Design session, not part of a content session**

## Rules that keep sessions on-rails
- **One source of truth per band = the latest `content_bX.json` you re-upload.** Chat never reconstructs content from conversation memory.
- **Fix requests are field patches:** quote unit + block + current text + wanted text.
- **Chat raises content problems only.** Rendering questions get one line — "Design's call" — and are dropped.
- **A unit isn't done until the validator passes.** Mid-unit at session end = discard, don't merge.
- **Names are series-wide.** 明明 · 小红 · 王老师 carry from Band 3 into Band 1. Check a new name against the existing cast before using it.
- Progression changes are allowed but rare: Chat updates `character_progression_v2.json`, re-runs the duplicate check, you replace the project copy.
- **Trim the instruction lexicon at band close, not band open.** The correct trim is *dead entries* — characters that never reach a strict context because they appear only in exempt registers — not characters that become W later. Band 1 dropped 连 填 选 试 分 钟 on exactly this test.

## Band 1 诵读 allocation (delivered)
U1 问好歌 (original) · U2 静夜思 · U3 山村咏怀 · U4 身体歌 (original) · U5 咏鹅 · U6 悯农其一 · U7 上课歌 (original) · U8 元日 (王安石).

## Known traps
- `build_backmatter.py` recomputes `s_support`, and `s_set()` reads `s_support` back into the legal set. Existing values **must be stripped before recomputing** or the result is always zero. The script does this; any hand-rolled recompute must too.
- **S density is measured over character *occurrences*, not distinct glyphs.** The distinct-glyph reading of B1U1 is 83%, the occurrence reading is 55.3%; the recorded band figures and the `S_CAP` table are both calibrated on occurrences. Getting this wrong makes every Band 1 unit look like a breach.
- `build_backmatter.py` takes the band file as `argv[1]` and reads `band_number` off the band object. Its authored review prose lives in a per-band `REVIEW` dict — **a new band needs a new entry there before the script will run**.
