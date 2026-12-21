# CFCS diagnostic: band profile (read-only)

**Date:** 2026-12-19. **Status:** diagnostic only. No content, validator, schema, ledger or reader file was edited. Two new files exist: this report and `cfcs_band_profile.py` (the counting script). Both are untracked and unsigned.

## 0. Provenance

| Item | Value |
|---|---|
| Branch | `b1-practice-preview`, **not `main`**. John ruled on 2026-12-18 to work on main. I did not switch, because the working tree is dirty. |
| Working tree | `content_b1`–`b4.json` all carry uncommitted changes. |
| What changed vs HEAD | Exercises and pinyin only. I diffed all 32 `text` blocks against HEAD and all are byte-identical, so **every text figure below is unaffected by the dirty tree**. |
| B1 exercise count | **18 per unit on this branch** (the unsigned preview). `main` has 12. Both B1 figures are shown where it matters. |
| Mapping used | B1 = F–2, B2 = 3–5, B3 = 6–8, B4 = 9–10 (from the prompt). The repo does not state this mapping. |
| Re-run | `python3 cfcs_band_profile.py tables`, `blind`, `forms`, `patterns`. |

**Method limits.** The script counts and locates, and it never judges. A "sentence" is text ending in 。！？, so quoted speech and long lists count as one sentence (see the 70-汉字 "sentence" in B4U8, which is one quoted multi-clause turn). 汉字 are counted with `[\u4e00-\u9fff]`. The response-type mapping in Table B (receptive / controlled / open) is a counting convention fixed in the script header. It is by `kind`, not a judgement of each item. Everything in sections 3 and 4 is **my judgement**, not a count.

## 1. Headlines

1. **The exercise sets are one template.** In every book, all 8 units carry an identical multiset of `kind`s (Table A). Within a band there is zero ramp in task type.
2. **Band-to-band difference in exercises is almost nil.** On `main`, B1, B2 and B3 differ by one or two of 12 slots. B4 differs by two: `find_radical` becomes a second `choose`, and `draw_label` becomes `write_paragraph`. The only extended production anywhere in B4 is **one guided `write_paragraph` per unit** (8 in the book).
3. **Interaction is modelled in 4 of 32 texts, all in B3.** B1 and B2 are 16 of 16 first-person monologue or description. B4 is 8 of 8 third-person classroom scenes. B4 has **no dialogue and no authentic text type** (letter, email, speech, article, interview, blog, report). The only authentic-looking embedded texts are the job ad in B4U5 and a poem paraphrase in B4U7.
4. **Text length and sentence length do ramp.** Mean 汉字 per text is 156 → 243 → 348 → 532. Mean sentence is 9.2 → 11.3 → 13.8 → 17.0. The ramp is in length, not in text type or function.
5. **The 32 declared `form` labels all match my blind reading.** The schema has only two values, `dialogue` and `prose`, and `prose` hides at least four different text types (§3). The label is correct but too coarse to drive a ladder.
6. **No grammar or function scope-and-sequence exists for B1–B4.** `Rebuild_Workflow_v4.md`, `S_Tier_Policy.md` and the Oracle contain no grammar sequence. The only grammar-sequencing ruling is the B1 "no 吗" note. §5 shows the exercises testing connectives the texts never print.
7. **One cross-passage contradiction inside B3** (where the grandparents live) and **a stray-sentence defect in two B4 texts**. Both are structure and are listed in §6 and §4.

## 2. Counts

### 2.1 Exercise kind by book (totals; each book = 8 units; per-unit rows in `cfcs_band_profile.py tables`, Table A)

| Kind | B1 (branch, 18/unit) | B1 (main, 12/unit) | B2 | B3 | B4 |
|---|---|---|---|---|---|
| write_sentence | 32 | 8 | 8 | 8 | 8 |
| fill_blank | 16 | 8 | 16 | 8 | 8 |
| choose | 8 | 8 | 8 | 8 | 16 |
| ask_answer | 16 | 8 | 8 | 8 | 8 |
| translate | 16 | 8 | 8 | 8 | 8 |
| match, reorder, true_false, read_answer | 8 each | 8 each | 8 each | 8 each | 8 each |
| find_radical | 8 | 8 | 8 | 8 | **0** |
| listen_answer | 0 | 0 | 8 | 8 | 8 |
| listen_point | 8 | 8 | 0 | 0 | 0 |
| draw_label | 8 | 8 | 0 | 8 | 0 |
| write_paragraph | 0 | 0 | 0 | 0 | **8** |
| **items** | 144 | 96 | 96 | 96 | 96 |

Note: B2 shows `draw_label` 0 and `fill_blank` 16, B3 shows `draw_label` 8 and `fill_blank` 8. B2 and B3 are the same template with one slot swapped.

### 2.2 Response type by book (convention: receptive = listen/match/choose/true_false/find_radical/read_answer; controlled = reorder/fill_blank/translate/draw_label; open = ask_answer/write_sentence/write_paragraph)

| Book | Band | items | receptive | controlled | open | open share |
|---|---|---|---|---|---|---|
| B1 (branch) | F–2 | 144 | 48 | 48 | 48 | 33% |
| B1 (main) | F–2 | 96 | 48 | 32 | 16 | 17% |
| B2 | 3–5 | 96 | 48 | 32 | 16 | 17% |
| B3 | 6–8 | 96 | 48 | 32 | 16 | 17% |
| B4 | 9–10 | 96 | 48 | 24 | 24 | 25% |

On `main`, open share is flat at 17% from B1 to B3 and 25% in B4. The branch preview gives B1 a higher open share than B4. If the ladder requires productive items to **rise** by band, the preview currently inverts it. That is a decision for John, not a defect I would patch.

### 2.3 Text metrics (课文 = unit `text` block)

| Book | Band | min 汉字 | mean | max | mean 汉字/sentence | longest "sentence" | dialogue | prose |
|---|---|---|---|---|---|---|---|---|
| B1 | F–2 | 145 | 156 | 175 | 9.2 | 22 | 0 | 8 |
| B2 | 3–5 | 229 | 243 | 264 | 11.3 | 28 | 0 | 8 |
| B3 | 6–8 | 293 | 348 | 376 | 13.8 | 46 | 4 | 4 |
| B4 | 9–10 | 503 | 532 | 550 | 17.0 | 70 | 0 | 8 |

Within-band sentence ramp (mean 汉字/sentence, U1 → U8): B1 6.6 → 9.2 (peak 11.0 at U7), B2 11.5 → 12.1, B3 10.7 → 15.0, B4 17.2 → 16.5 (flat). B1 and B3 ramp. B2 is nearly flat and B4 is flat. Full per-text rows, and the 拓展阅读 table, come from `tables` (Tables D and E).

### 2.4 Where listed strings first appear (count and locate only; a hit is not proof of a grammar point)

Full table: `cfcs_band_profile.py patterns`. Selected rows:

| String | First in | B1 / B2 / B3 / B4 hits |
|---|---|---|
| 吗 | T15 B2U7 | 0 / 1 / 14 / 4 (consistent with the "no 吗 in Book 1" ruling) |
| 比 | T12 B2U4 | 0 / 4 / 1 / 9 |
| 把 | T07 B1U7 (in a quoted teacher instruction) | 1 / 1 / 4 / 13 |
| 被 | T27 B4U3 | 0 / 0 / 0 / 3 |
| 因为 / 所以 | T11 B2U3 / T20 B3U4 | 因为 0/2/1/3; 所以 0/0/1/2 |
| 但是 | **never in any 课文** | 0 / 0 / 0 / 0 (texts use 可是 throughout) |
| 虽然, 不但, 只要 | **never in any 课文** | 0 in all four books |
| 如果 | T14 B2U6 | 0 / 1 / 0 / 1 |

## 3. Blind classification of the 32 texts

Done with `form`, `title_zh`, `setting`, speaker labels and all metadata stripped (`cfcs_band_profile.py blind`). Declared forms were revealed only after the classification was fixed (`forms`). T-numbers run in series order: T01–T08 = B1U1–U8, T09–T16 = B2, T17–T24 = B3, T25–T32 = B4. "Narrator" is who speaks. This is my reading, not a count.

| ID | Perceived form | Narrator / speakers | Setting | Communicative function | Declared | Match |
|---|---|---|---|---|---|---|
| T01 | monologue | 明明 | self-introduction, class | introduce self, others; greet | prose | yes |
| T02 | monologue | 明明, shows family (no stated photo) | family | introduce family members | prose | yes |
| T03 | monologue | 明明 | counting, colours | count, name colours, ask a choice | prose | yes |
| T04 | monologue | 明明 | body, habits | describe body; compare | prose | yes |
| T05 | monologue | 明明 | pets, animals | describe animals; state likes | prose | yes |
| T06 | recount | 明明 | meal at 小红's home | recount a visit; thank; offer food | prose | yes |
| T07 | description | unnamed narrator (明明 is third person) | classroom | describe room, routine | prose | yes |
| T08 | recount | 明明 | New Year's Eve | recount a festival | prose | yes |
| T09 | description | 明明 | home to school | daily routine, times, sequence | prose | yes |
| T10 | description | 明明 | Saturday Chinese school | describe school | prose | yes |
| T11 | exposition | 明明 | weather | describe seasons | prose | yes |
| T12 | description | 明明 | sport | likes, ability, comparison | prose | yes |
| T13 | description | 明明 | home town | place, direction, distance | prose | yes |
| T14 | recount | 明明 | market | buy, bargain, give change | prose | yes |
| T15 | cultural account | 明明 | festivals | explain two festivals | prose | yes |
| T16 | description | 明明 | friendship | compare people | prose | yes |
| T17 | dialogue | 小红, 明明 | new neighbourhood | ask and give places, directions | dialogue | yes |
| T18 | dialogue | 小红, 明明 | school lunch | advise on health, plan | dialogue | yes |
| T19 | recount | 明明 | trip to China | recount past trip | prose | yes |
| T20 | dialogue | 小红, 明明 | after class | compare two countries | dialogue | yes |
| T21 | dialogue with embedded story | 小红, 奶奶 | story time | ask for, tell a story | dialogue | yes |
| T22 | opinion description | 明明 | home | describe technology, weigh good and bad | prose | yes |
| T23 | problem and action essay | 明明 | park, class | report a problem, an action, a stance | prose | yes |
| T24 | recount | 明明 | home | describe customs, explain them | prose | yes |
| T25–T32 | **third-person classroom scene** (narrator outside; 王老师 asks, 明明 and 小红 answer, 王老师 closes with a lesson) | 王老师, 明明, 小红 | Saturday Chinese class (T30 opens at sports day) | topics: future, news, responsibility, history, work, identity, literary appreciation, speech | prose ×8 | yes |

**Match: 32 of 32 on dialogue vs prose.** What the blind pass shows beyond the label:

- **B1–B2 "prose" is one text type**: first-person description. 13 of 16 open with 我叫明明 or 你好！我叫明明 (counted: 7 of 8 in B1, 6 of 8 in B2). 7 of 8 B1 texts end with a 你…？说一说 prompt addressed to the reader.
- **B3 mixes dialogue (4) and first-person essay or recount (4).** T21 is a dialogue that embeds a told story.
- **B4 is one template, eight times.** Teacher poses a question, 明明 and 小红 answer, and the teacher closes with the lesson. The register is a primary-class frame carrying Year 9–10 topics. The only embedded authentic text types are the ad in T29 and the 静夜思 paraphrase in T31.
- **`form: prose` covers about four types**: self-description, recount, exposition or opinion, and third-person scene. Any ladder keyed to text type needs a finer field than `form`.

## 4. Sentences a native speaker might not say (B1 and one-off notes)

**Routing.** John's standing rule (memory, 16 Dec 2026) is that idiomatic Chinese is the language agent's lane, and Claude does not rule on naturalness. The prompt asks me to flag, so these are **candidate notes for the language agent, not verdicts and not rewrites**. Only items marked *(structure)* are within my lane.

**B1 candidates**

| Text | Passage | Note |
|---|---|---|
| T02 | 这是谁？她是我妈妈的同学，我叫她"阿姨"。 | A narrator asks and answers a question mid-monologue. The deictic 这是… implies a photo or a pointing gesture that the text never sets up. *(structure: prose has no `setting` field, so 这是… has no stated referent in T01, T02, T04.)* |
| T03 | 第一张是白色的，第二张是黑色的。你想要哪一张？ | The narrator turns to the reader mid-narration without a turn change. |
| T04 | "目"就是眼睛，"足"就是脚。 | A character gloss inside first-person speech. It is not something said in the situation. |
| T04 | 我的脚不大也不小。 | No communicative point, so it reads as there to use 脚. (Oracle D3 names this pattern.) |
| T05 | 我们常常带着狗到外面走一走 | A native speaker would probably say 遛狗. Under AGENTS.md rule 9 the fix, if wanted, is an `L` vocabulary row. |
| T05 | 我还爱马。 | An abrupt addition, with no frame. |
| T05 | 小红家有鱼，还有一只小虫子。 | A pet insect. Possible but odd. |
| T07 | 前面是门，后面是黑板。老师在前面，我们坐在后面。 | *(structure)* Teacher and blackboard are at opposite ends of the room. The layout contradicts itself. |

I found no other B1 sentence that I would flag. T01, T06 and T08 read as natural to me, but I am not the authority on that.

**Outside B1, noticed in passing** (language agent unless marked):

- T09 (B2U1): 写老师留的汉字. The usual phrase is 留的作业.
- T15 (B2U7): 五月五日 for the festival date. T21 (B3U5) uses 七月初七, and 八月十五 in the same text is correct. The date style is inconsistent across the series.
- T23 (B3U7): 都是从草地上和河边来的. 来的 looks odd for rubbish. Native usage is probably 捡来的.
- T30 (B4U6): 七岁来的这里. Native usage is probably 来到这里.
- T26 (B4U2) and T29 (B4U5) *(structure)*: **a stray sentence in each text.** T26 has "小红说，她是个影迷，可不是哪个明星的粉丝…", which breaks the scene and appears to exist to carry 影迷 and 粉丝. T29 ends "她说，她以前也在一家公司上班。", where 她 has no clear referent. Both look like inserted vocabulary carriers.

## 5. Exercises vs texts: observations (all counts)

- B4U1 `fill_blank`, `reorder` and `translate` use 只要…就, and the B2U3 `choose` item uses 因为/所以/但是. 只要 and 但是 are **absent from every 课文**, and 所以 appears in 3 of 32 (§2.4). The exercises test connectives the texts barely model.
- B4 `fill_blank` (item 4 in U1 and U6) is single-character completion (e.g. 目＿＿ → 标). This is character-form recall, which the progression needs. It is the same task type as in B2.
- B4 `ask_answer` answers are fill-in frames (我将来想做……，因为……). Even the open speaking items are scaffolded to sentence-frame level.
- B4 `write_paragraph` is the only extended item. It gives sentence frames (e.g. 我在……出生…) and a length (10–16 sentences). Its answer key is "开放题，答案不唯一。"
- No B4 item asks the student to summarise a text, change register or text type, give and defend an opinion, or interpret a poem. (Poems are in `recite`, with an `appreciation_prompt` in Band 4.)

## 6. Findings that need a decision or sign-off from John

1. **Mapping and target.** The Oracle (D3 register note, line ~223) says Band 4 "runs to Year 12 and includes students preparing for VCE". `Rebuild_Workflow_v4.md` says "Band 4 Stream L adds VCE-style tasks". The prompt says F–10 settles the target and B4 = Years 9–10. Changing Oracle D3 is a rule-file change: under AGENTS.md rule 7 it has to arrive as a diff, be listed in `CFCS_R5_DECISIONS_OPEN.md`, and be signed. Nothing was changed.
2. **Series length.** The R5 ruling (14 Dec 2026, Schema v2.1 text) says the shipped series is three books and B4 is a retained draft that no shipped wording may promise. The proposed step 4 spends schema work (v2.2) on B4 exercises. Does John want B4 reopened for that, or should the band-9–10 work wait? **B2 and B3 are the books that actually ship, and neither has been profiled for text type.** §3 shows B2 is 8/8 monologue.
3. **B1 preview branch.** The preview's 18 items/unit raises B1's open share to 33%, above B4's 25%. If productive share is meant to rise by band, the preview inverts it. The 12-item floor in `Rebuild_Workflow_v4.md` is unsigned for 18.
4. **Contradiction inside B3** *(structure; Oracle rule 2 says report contradictions)*: T19 says 爷爷奶奶 moved back to China "前年". T20 says "爷爷奶奶在中国，我们在澳洲". Yet T22 has 奶奶 chatting with "中国的家人" on her phone at home, and T24 has 爷爷 handing 红包 and 奶奶 cooking in person in Australia at 除夕. Is the grandparents' location in B3 meant to be consistent? Locators: B3U3, U4, U6, U8. Not patched.
5. **Mythology accuracy** (T21, B3U5): 天上的王 where, as I recall the standard version, the story has 王母娘娘, and 用手一划 where it has her hairpin. I am not certain; it needs a check by the culture or language reviewer. This goes to D7/language, not changed.
6. **Open question from the prompt:** how many weeks each unit is taught. It does not block the ladder.

## 7. What I did not do

- No edits to any content, rule, ledger or reader file.
- No subagent was used (per the model policy).
- No VCAA descriptors were consulted. `Chinese_F_10_Sequence__Foundation_Level_10.docx` and `Chinese_7_10_Sequence__Levels_7_10.docx` are in `textbooks/` and are the natural source for step 3.
- The blind pass was run by one reader (me) on one occasion. It has not been replicated, and the Oracle's own R5 (drift) and R2 (anchoring) risks apply to it.

## 8. Prompt for step 3 (the can-do ladder)

> CFCS can-do ladder, draft for John's sign-off. No content edits. Repo `textbooks/`. Read `CFCS_Diagnostic_Band_Profile_2026-12-19.md` first, then the two VCAA sequence documents in `textbooks/` (`Chinese_F_10_Sequence__Foundation_Level_10.docx`, `Chinese_7_10_Sequence__Levels_7_10.docx`), `Rebuild_Workflow_v4.md`, `S_Tier_Policy.md`, Oracle v1.3 Part I and D3, and `CFCS_R5_DECISIONS_OPEN.md`. Treat the VCAA descriptors as a complement, per Oracle Part I rule 1, not as a checklist.
>
> Write one document, `CFCS_Can_Do_Ladder_DRAFT.md`, with four bands (F–2, 3–5, 6–8, 9–10). For each band give: (a) can-do statements for listening, speaking, reading and writing, each tagged with the VCAA level it complements; (b) task types the exercises must include, with a minimum share of open or productive items; (c) text types and communicative functions the 课文 must cover, with the share of texts that model genuine two-way interaction; (d) a grammar and function sequence (which pattern is first modelled, in which band and unit, and which exercise items may rely on it); (e) a within-band ramp from unit 1 to unit 8 in text length, sentence length and task demand. Anchor each target to a counted baseline from the profile report. Where a target cannot be met inside the current schema, say so and name the field that would be needed. Do not propose edits to any book. Settle the Year 12 / VCE question by listing it for John, not by deciding it. List every rule-file implication as a proposal under AGENTS.md rule 7. Mark everything unsigned.
