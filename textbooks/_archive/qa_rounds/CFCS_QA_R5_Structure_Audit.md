# CFCS R5 — Structure, Consistency and Progression Audit

**Series:** CFCS Chinese, Books 1–4 (Foundation 启蒙 / Elementary 初级 / Intermediate 中级 / Senior 高级)
**Files audited:** `content_b1.json` … `content_b4.json` (32 units, 384 blocks), `CFCS_QA_Reference_Pack.json`, `CFCS_QA_Decisions_Ledger.json`, `CFCS_QA_R3_Questionnaire.md`, `CFCS_QA_R3_findings.json`
**Date:** 14 December 2026
**Reviewer:** R5 structure pass (this report); content/idiomaticity pass is a separate R5 artifact.
**Status:** structure audit complete; fixes not applied. Decision items are in `CFCS_QA_R5_Questionnaire.md`.

---

## 0. Bottom line

The architecture is intact: four books, eight units each, twelve blocks in a fixed order, two streams, five-day homework, front and back matter generated from the content. Character progression is clean (W taught once, R-before-W, no W→R), text and sentence length rise steadily, and recycling is far above the stated minimum.

The problems are not missing pieces. They are **inconsistencies between what the books say about themselves and what they contain**, and **a progression that is not monotonic at the two most important boundaries**:

1. **The R3 close-out was only partly applied.** Three approved policy answers — P2(a) (remove the last Band 4 radical tasks), P3 (series-wide mechanical fixes plus four new validate checks) and P4 (Saturday morning is Chinese school everywhere) — are not reflected in the content. Evidence: B4 still has 16 radical-hunt tasks; B2 still runs and shops on Saturday morning; no P3 check exists in `validate.py`. This is the single most important finding because it means the books are not yet the books the ledger says they are.
2. **Book 3 contradicts its own pinyin policy.** B3 conventions say “Book 3 prints no pinyin under the 课文 or the 拓展阅读”. Four of eight B3 texts are dialogues and all four print `line_pinyin`; the four prose texts print none. The rule is being applied by text form, not by band.
3. **The B3 review sequence is broken.** B1 and B2 review the immediately preceding unit. B3 U1–U2 review Book 2 material; U3 reviews only 8 of U1's 17 characters; U7 reviews 11 of U6's 21; U8 mixes in the current unit's festival words. B3U2's own food-and-health characters are never reviewed.
4. **Vocabulary load is not monotonic and the word list changes meaning by band.** New words per unit: B1 37, B2 57, B3 28, B4 44. New words per 100 characters of text: 24.1, 23.8, 8.1, 8.6. B2's rows are heavily cumulative (90 repeated rows); B3/B4's are almost entirely new (2 and 6 repeats). `must_know` is 14 / 8 / 14 / 12. A teacher cannot compare “vocabulary load” across bands because the field does not mean the same thing.
5. **The listening strand inverts.** B1 is listen-and-point; B2 is teacher-reads-three-sentences-and-you-answer-two-questions; B3 and B4 go back to listen-and-point at word level. The only comprehension listening in the series is in the elementary book.
6. **The exercise taxonomy is not stable.** B2 has two `fill_blank` items and calls its listening item `listening`; B4 has two `choose` and two `write_sentence` items and has dropped `find_radical` and `draw_label`. There is no controlled item-type list, so item difficulty cannot be compared across books.
7. **Culture and speaking load peak in B2 and dip at the start of B3 and B4.** Culture body median: B1 117, B2 228, B3 169, B4 275 characters; culture terms: 4.5, 10.5, 3.0, 4.0. Speaking model at B3U1 is 73 characters and at B4U1 76, against a B2 median of 139 — at the exact point where the text jumps to 342 and 551 characters.
8. **B4's length budget is systematically too low, not just noisy.** B4 text median 511.5 against a 400–500 budget; six of eight units exceed 500 (551, 503, 513, 510, 537, 519). B4 reading median 386 against 300–380; six of eight exceed 380. The band needs either a +10% budget or a trim pass, not outlier fixes.
9. **Closed-vocabulary breaches are real but concentrated.** Outside culture (which has a relaxed, glossed palette), the strict-context breaches are: B3U4 reading 通; B3U6 reading 寄 and item 9 其实; B4U5 item 3 始; B4U6 text 留/考, item 3 管, item 6 考; B4U7 text/home 片; B4U8 text 之/译, reading 落, item 3 之/译. Several of these characters are never taught anywhere in the four books.
10. **The instruction lexicon is asserted but not surfaced, and is incomplete.** B1 conventions promise 61 instruction characters, each carrying pinyin every time; the JSON has no instruction page, no pinyin on `prompt_zh`/`task_zh`/`i_can`, and the set omits 指 (the verb in every “指一指” listening item) and 字 (used in B1 homework and item 12). B1's “almost everything carries pinyin” is true for text, reading, vocabulary, speaking and recitation, and false for culture, exercises, homework and `i_can`.

**What this means for the round:** the structural problems can be fixed without rewriting the series. Most are field-level or block-level. The two that need authoring are the B3 review sequence and the B3/B4 band-entry culture/speaking load. The one that needs a policy decision is whether B3 dialogues keep pinyin (and the convention changes) or lose it (and the convention stands).

---

## 1. Scope, method and evidence

### 1.1 What was measured

A metrics engine (`r5_metrics.py`, loader `r5lib.py`) was run over all 32 units. It records, per unit:

- character load: core cards, extension cards, recognise rows, stroke counts, radicals;
- vocabulary: row count, distinct words, new words (first occurrence in the book), `must_know` count, tier changes;
- text and reading: hanzi count, sentence count, mean sentence length, pinyin presence by form;
- culture: body hanzi, term count, glossed count;
- exercises: item count, kind, stream, optional flag, prompt/answer language;
- activity, speaking, `i_can`, `take_home`, `recite`, writing task, `s_support`;
- review block: `read_chars`, and coverage of the previous unit's core+extension set.

The raw per-unit data is in `_r5_metrics.json`; the unit table is Appendix B.

### 1.2 What was checked against what

- `series_constants.per_band_budgets`: core/ext/recognise counts, text and reading ranges, `recycle_prior_W`.
- `bands[*].instruction_lexicon`: the declared instruction set, per band.
- `first_taught.W` / `first_taught.R`: cumulative W/R at each unit.
- `content_b*.json` front matter: `dear_student`, `conventions`, `contents`, `s_support`, `pinyin_page`; back matter: `appendix`, `review`.
- `CFCS_QA_Decisions_Ledger.json`: 318 rulings, including the Band 4 radical rulings (LEDGER-0257, 0294, 0305, 0306) and the cast/poem-repeat confirmation (LEDGER-0308).
- `CFCS_QA_R3_Questionnaire.md`: the four policy questions and their answers.

### 1.3 Counting conventions

- “Hanzi” means CJK characters only, no punctuation or digits.
- “Sentence” means a run ending in 。！？ (including quoted speech).
- “New word” means a `vocabulary.rows[*].word` not seen in an earlier unit of the same book. This is a within-book measure; it deliberately does not assume cross-book recycling.
- “Review coverage” means `review.read_chars` ∩ previous unit's (core cards ∪ extension cards), shown as covered/available.
- Pinyin presence is read from the JSON: `paragraphs_pinyin` for prose, `line_pinyin` for dialogue, `lines[*].pinyin` for recitation. A text with every line pinyin-supported is treated as S-by-construction for palette purposes.

---

## 2. What is structurally sound (do not rebuild)

These were checked and hold. They are listed so the fixes below do not disturb them.

| Area | Evidence |
|---|---|
| Book/unit/block architecture | 4 books × 8 units × 12 blocks, fixed order `review, recite, characters_core, vocabulary, text, culture, exercises, activity, speaking, i_can, take_home, extension`, every unit, every book. |
| Character progression | Core/ext counts exactly 7/3, 9/4, 11/5, 13/6; recognise exactly 8; W taught once; no W→R; R-before-W; all taught characters appear somewhere in their unit. |
| Text/sentence growth | Text median 153.5 → 239.5 → 347 → 511.5; mean sentence 8.8 → 11.4 → 14.6 → 16.6. Reading median 76 → 162.5 → 238 → 386. |
| Recycling | Prior-W characters in text: B1 10–25, B2 33–51, B3 52–82, B4 77–99, against minimums 10/15/20/25. All units except B1U1 (no prior W exists) clear the minimum. |
| Back matter | `contents.rows` match unit titles, anchors, recite titles, text titles, reading titles, core and extension lists in all 32 units. Appendix `totals` match actual counts; `vocabulary_index` deduplicates correctly; `poems` match the eight recitations. |
| Cast continuity | 明明 9→10, 小红 10, born Beijing, weaker Chinese than 小红; family of seven; 王老师. Confirmed by LEDGER-0308. |
| Poem repeats | 元日 (B1U8→B3U8) and 回乡偶书 (B3U4→B4U6) are deliberate re-encounters, confirmed by LEDGER-0308. Do not “fix” these. |
| B4 radical removal | `extension.radical_corner` removed from B4 by LEDGER-0306; `validate.py`, `build_backmatter.py` and `build_refpack.py` were patched to treat it as optional. The empty B4 `appendix.radical_corners` is therefore correct. |
| Take-home shape | Every unit: exactly two tracks, five days each, day 4 = extension reading in `read_write`. Day numbers and track names are consistent. |

---
## 3. Findings

Each finding has an id (R5-Sxx), a severity, the evidence, why it matters, and the fix I recommend. “Decision” means the fix needs your choice; “Apply” means it is a defect with one defensible repair.

---

### A. Architecture and schema

#### R5-S01 · Critical · R3 close-out is only partly applied

**Evidence.**

- **P2(a), Band 4 radical tasks.** The R3 answer to P2 says “(a) is good”. P2(a) was: replace the radical hunt in the review find_task and in Stream L day-2 homework with a text task, and drop 讠 扌 辶 竹 礻 忄 from s_support where they served only those tasks. All eight B4 units still have both radical tasks. Examples:
  - **content_b4.json › B4U1 › blocks.review.find_task.zh**: “在这一页找一找：哪些字里有“力”？圈出来。”
  - **content_b4.json › B4U1 › blocks.take_home.tracks[read_write].days[1].task_zh**: “读课文一遍，把有“力”的字圈出来。”
  - The same pair runs in U2 (讠), U3 (扌), U4 (辶), U5 (竹), U6 (礻), U7 (忄), U8 (口).
  - **s_support** still contains 讠, 扌, 辶, 竹, 礻, 忄 in the units that use them.
- **P3, mechanical classes and build checks.** P3 was left blank, which under the questionnaire's own rule (“Blank = the recommendation is applied”) means apply. **validate.py** has no check for pinyin word-division, answer_note, choose one-use rule, or banned English. The underlying defects are still present:
  - choose prompts without a one-use rule: 7/8 in B1, 5/8 in B2, 8/8 in B3. Example **B1U1 › exercises.items[5].prompt_zh**: “选一选：是 / 不是”.
  - Open-answer items without answer_note: 24 in B1, 23 in B2, 9 in B3, 12 in B4 (reorder, read_answer, translate, ask_answer).
  - Pinyin word-division drift: yìdiǎn (B1 7, B2 18, B3 5, B4 1) vs yì diǎn (B2 9); rénmínbì vs Rénmínbì (both B2); yuánxiāojié vs Yuánxiāojié (B1/B3); wǔyuè wǔrì vs wǔyuè wǔ rì (B3).
- **P4, Saturday morning is Chinese school.** The R3 answer says “recommendation is good” and asks for 进行了 rather than 做了一次. The content still has:
  - **B2U4 › text.paragraphs_zh[5]**: “星期六早上，爸爸带我去跑步。”
  - **B2U4 › exercises**: “星期六早上，我们在学校踢足球”.
  - **B2U6 › text.paragraphs_zh[0]**: “星期六早上，妈妈要去买东西，我和小红跟她一起去。”
  - **B3U1 › extension.reading**: “二楼有一个中文班，每个星期六下午，我们在那儿学中文。”
  - **B4U5 › text**: “星期天，王老师在教室里做了一次面试”.

**Why it matters.** These are not new review opinions; they are approved decisions that did not reach the files. Until they do, the ledger's “fixed” status is not a reliable description of the books, and any reviewer who trusts the ledger will miss them. This is the root cause of the user's complaint that the previous round checked idiomaticity but did not catch existing content.

**Fix.** Apply P2(a), P3 and P4 in one pass, then add a build check that fails when a policy answer is marked applied but the named locator still contains the old text. At minimum, add the four P3 checks to validate.py before the next content edit.

**Decision.** None on the principle; the answers already exist. One wording choice remains from P4: “进行了面试” (your wording) vs “安排了一次面试” (more natural for a class exercise). Recommend 进行了.

---

#### R5-S02 · Major · B3 pinyin contradicts its own convention

**Evidence.** **content_b3.json › front_matter.conventions** says: “Book 3 prints no pinyin under the 课文 or the 拓展阅读 — you read those from the characters.” The data:

| B3 unit | Text form | paragraphs_pinyin | line_pinyin |
|---|---|---|---|
| U1 | dialogue | — | present on every turn |
| U2 | dialogue | — | present on every turn |
| U3 | prose | absent | — |
| U4 | dialogue | — | present on every turn |
| U5 | dialogue | — | present on every turn |
| U6 | prose | absent | — |
| U7 | prose | absent | — |
| U8 | prose | absent | — |

Reading is pinyin-free in all eight units. Recitation keeps pinyin in all bands, which the convention explicitly allows.

**Why it matters.** Half the book breaks the stated rule, and it breaks it by text form: dialogue keeps pinyin, prose does not. A teacher cannot tell a student “Book 3 has no pinyin” and then hand them U1, U2, U4 or U5. It also weakens the transition to B4, where all text is pinyin-free: students who avoid characters in B3 dialogue meet the full load in B4 without a ramp.

**Fix (choose one).**

- **A (recommended):** remove line_pinyin from B3 dialogues; keep the convention as written; keep pinyin for recitation, names, culture terms and instruction words. This makes B3 the real transition band and matches B4.
- **B:** keep dialogue pinyin and change the convention to “Book 3 prints pinyin only for dialogue”; add a one-line rationale (spoken forms first). This preserves the current scaffold but makes the rule honest.
- **C:** keep pinyin only in U1–U2 as an entry ramp, none in U3–U8; change the convention to describe the fade. This is the most pedagogically gradual but needs a rule for which units.

**Decision.** A, B or C.

---

#### R5-S03 · Major · B1's pinyin promise is broader than the data, and the instruction set is not surfaced

**Evidence.** B1 conventions: “In Book 1 almost everything carries pinyin, including whole paragraphs… Most of the book's instructions come from one small set of characters… 61 in all. Every one carries pinyin every time it appears in Book 1.” B1 also has a pinyin_page, but it is a tone explainer, not an instruction-lexicon page.

Pinyin presence in B1 by block:

| Block | Pinyin in JSON? |
|---|---|
| text | yes, every paragraph |
| extension.reading | yes, every paragraph |
| vocabulary | yes, every row |
| speaking.model, activity.say_model | yes |
| recite.lines | yes |
| culture.body_zh | no |
| exercises.items[*].prompt_zh / stem_zh / options / answer | no |
| take_home.tracks[*].days[*].task_zh | no |
| i_can.statements[*].zh | no |
| review.read_chars / say_prompts / find_task | no |

The declared 61-character set omits **指** (the verb in every listen_point prompt: “听一听，指一指”) and **字** (used in B1U3/U4/U5/U6 homework and item 12). Neither is taught in B1: 指 is never W or R in the series; 字 is W at B2U2. The set also omits 花 (B1U6 item 5) and 属 (B1U5/U8 home; W at B4U6).

**Why it matters.** A B1 child working at home meets task_zh and i_can in characters with no pinyin and no instruction page to decode them. The take-home rule says tasks must be completable without a Chinese-speaking adult; for B1, the task text itself is not decodable by the child. This is a usability defect, not a palette technicality.

**Fix.** Either (a) add pinyin to B1 take_home, i_can and exercise prompts (or print a one-page instruction lexicon with pinyin as front matter), or (b) narrow the convention to “text, reading, vocabulary, speaking and recitation carry pinyin; instructions are read by the teacher”. In either case add 指 and 字 to the B1 instruction lexicon; add 花 and 属 to S or replace them.

**Decision.** (a) or (b); whether to add an instruction-lexicon page.

---

#### R5-S04 · Major · Exercise taxonomy is unstable and the listening strand inverts

**Evidence: item kinds per band (each kind count).**

| Kind | B1 | B2 | B3 | B4 |
|---|---|---|---|---|
| listen_point | 8 | — | 8 | 8 |
| listening | — | 8 | — | — |
| match | 8 | 8 | 8 | 8 |
| find_radical | 8 | 8 | 8 | — |
| fill_blank | 8 | 16 | 8 | 8 |
| choose | 8 | 8 | 8 | 16 |
| reorder | 8 | 8 | 8 | 8 |
| true_false | 8 | 8 | 8 | 8 |
| read_answer | 8 | 8 | 8 | 8 |
| ask_answer | 8 | 8 | 8 | 8 |
| write_sentence | 8 | 8 | 8 | 16 |
| translate | 8 | 8 | 8 | 8 |
| draw_label | 8 | — | 8 | — |

The **listening** item is not the same task as **listen_point**:

- B1 listen_point: teacher says one of eight printed words; student points. No script, no questions.
- B2 listening: teacher reads three sentences (script_zh), student answers two questions (questions_zh). This is the only comprehension listening in the series.
- B3/B4 listen_point: teacher says one of six printed words/places; student points. B4's options are abstract words such as 将来, 希望, 努力, 梦想, 选择, 目标.

**Why it matters.** The skill ladder goes recognise → comprehend → recognise → recognise. B4, the VCE-oriented book, has the easiest listening task. The same kind name also covers two different tasks, so a teacher or an item bank cannot compare difficulty across bands. B2's duplicate fill_blank and B4's duplicate choose/write_sentence are not labelled as different sub-kinds, so the 12-item rhythm hides a change in what is being assessed.

**Fix.** Define a canonical item-type list, with a deliberate introduction/retirement schedule. Minimum:

- rename B2 listening → listen_answer (comprehension), keep listen_point for recognition;
- add listen_answer to B3 and B4 (sentence-level, 3–4 sentences, 2 questions), and keep one listen_point only in B1–B2;
- split B2's two fill_blank into fill_blank (grammar) and fill_word (vocabulary), or state the sub-kind in the prompt;
- split B4's two choose into choose_word and choose_sentence, and its two write_sentence into write_sentence and write_paragraph;
- document the retirement of find_radical and draw_label in B4 (the former is already ruled by LEDGER-0305/0306; the latter is not).

**Decision.** Approve the canonical list; the exact names can be mine.

---

#### R5-S05 · Minor · Radical strand repeats, then stops, and B4's convention is stale

**Evidence: radical corner sequence.**

| Band | Radicals, unit order |
|---|---|
| B1 | 亻 女 一 口 犭 艹 ⺮ 火 |
| B2 | 日 讠 雨 𧾷 氵 亻 囗 又 |
| B3 | 辶 饣 氵 囗 讠 亻 艹 礻 |
| B4 | none (removed by LEDGER-0306) |

Repeats: 亻 3× (B1U1, B2U6, B3U6); 氵 2× (B2U5, B3U3); 讠 2× (B2U2, B3U5); 囗 2× (B2U8, B3U4); 艹 2× (B1U6, B3U7). The explanations do not escalate on the repeat: B2U6 亻 and B3U6 亻 both introduce the same “person” idea.

B4 conventions still say: “部首 — The radical corner, inside 拓展. One component that turns up in character after character… Every unit has one.” B4 has none. The appendix radical_corners is correctly empty, so the data and the schema agree; only the front matter is stale.

**Why it matters.** A scope-and-sequence that repeats a radical without saying “revisit” looks like a mistake to a teacher, and the B4 convention tells students to look for a section that is not there. The residual radical tasks in B4 review/homework (R5-S01) make the contradiction worse: the book says every unit has a radical corner, has none, but still asks students to hunt radicals in the review and homework.

**Fix.** Mark repeats as “revisit” in the radical corner title or explanation, or replace them with new radicals. Remove the 部首 entry from B4 conventions and add a line to B4's “what is different” note: “Radical work stops at the end of Book 3; in Book 4 the character cards carry the etymology.” Remove the residual B4 radical tasks per P2(a).

**Decision.** Whether repeats are deliberate revisits (then label them) or accidental (then replace).

---

#### R5-S06 · Minor · Front matter is not schema-stable across books

**Evidence.**

| Key | B1 | B2 | B3 | B4 |
|---|---|---|---|---|
| dear_student | yes | yes | yes | yes |
| conventions | yes | yes | yes | yes |
| contents | yes | yes | yes | yes |
| s_support | empty list | empty list | **18 characters** | empty list |
| pinyin_page | yes | no | no | no |

Other drift:

- B3 conventions has no “书上跟你说话的字” entry; B1 (61), B2 (38) and B4 (38) do.
- B4 conventions uses “会写 (W) / 会认 (R)” labels; B1–B3 use “写一写 / 认一认”.
- B4 conventions has no “拼音” entry; B1–B3 do.
- B2 dear_student says “书上还是有拼音，可是不像第一本那么多”, but B2 prints pinyin under every paragraph, exactly as B1 does. The difference is in the front matter and instructions, not the text.
- B3 back_matter key order is review, appendix; B1/B2/B4 are appendix, review. JSON order is not semantic, but a renderer that iterates keys will put B3's review before its appendix.

**Why it matters.** A generated book or a renderer cannot rely on front matter shape. The B3 s_support list is the only place where a front-matter key carries content instead of a page object; it is not clear whether it is a page, a declaration, or a leftover.

**Fix.** Normalise: every book has dear_student, conventions, contents, s_support, pinyin_page (pinyin_page may be empty after B1); s_support is always a page object or always empty; B3 gets the instruction-set entry; B4 gets a 拼音 entry that says “no pinyin in text; pinyin for poems and names”; B2's claim is corrected to “still pinyin under every paragraph, less in the instructions”.

**Decision.** Whether B3's 18-character s_support is meant to be a printed page; if yes, give it a title and body; if no, delete it.

---

### B. Progression and pacing

#### R5-S07 · Major · Vocabulary load is not monotonic, and the list means different things in different bands

**Evidence: per-band medians.**

| Measure | B1 | B2 | B3 | B4 |
|---|---|---|---|---|
| vocabulary.rows | 41 | 68.5 | 29 | 44 |
| New words (within book) | 37 | 57 | 28 | 44 |
| must_know | 14 | **8** | 14 | 12 |
| Rows per 100 text hanzi | 26.7 | 28.6 | 8.4 | 8.6 |
| New words per 100 text hanzi | 24.1 | 23.8 | 8.1 | 8.6 |

**Evidence: duplicate rows.**

| Book | Rows | Distinct | Extra rows | Duplicate examples |
|---|---|---|---|---|
| B1 | 350 | 301 | 49 | 很 ×8, 和 ×5, 中国 ×4, 谢谢 ×4, 老师 ×2, 同学 ×2 |
| B2 | 542 | 452 | 90 | 很 ×4, 和 ×8, 一样 ×6, 时候 ×3, 老师 ×2, 同学 ×2 |
| B3 | 232 | 230 | 2 | 生病, 重要, 祝, 别的 |
| B4 | 354 | 348 | 6 | 工作, 长大, 同意, 发现, 办法, 经历, 唐人街, 生活 |

**Evidence: tier regressions.**

- 可以: B1U1 L → B1U6 core
- 高兴: B1U1 L → B1U8 core
- 第一: B1U3 core → B1U7 L
- 太: B1U3 L → B1U4 core
- 一样: B1U3 L → B1U4 core; B2U1 L → B2U5 core
- 经历: B4U4 core → B4U5 L
- 唐人街: B4U4 core → B4U6 L

**Why it matters.** In B1/B2, vocabulary.rows is a cumulative word bank: 很 and 和 appear in every unit, so the row count measures exposure, not new load. In B3/B4 it is a new-word list. That is why the raw row count rises 41 → 68.5 → 29 → 44 while the text grows 153 → 240 → 347 → 512. The must_know field, which should be the assessment set, is 14 → 8 → 14 → 12: B2's flat 8 is lower than B1's 11–15 and is almost certainly a template artifact. A teacher cannot answer “how many words does this unit teach?” from the file without knowing the band convention.

**Fix.** Pick one semantics and enforce it:

- **A (recommended):** rows = new words for the unit, one row per word, no duplicates across the book; add review_rows for recycled words; must_know = 10–12 (B1), 12–14 (B2), 14–16 (B3), 16–18 (B4). Dedupe B1/B2; move repeated 很/和/中国/老师/同学 to review_rows.
- **B:** keep cumulative banks, add is_review: true to repeated rows, and define must_know as the new subset. This preserves the current pages but requires a renderer change.
- Fix tier regressions either way: a word may go L → core (promotion is allowed if the core stream later needs it), but core → L is a demotion and should be either corrected or annotated (“review only for L”).

**Decision.** A or B; the must_know targets.

---

#### R5-S08 · Major · Culture load peaks in B2 and drops in B3; speaking/activity load dips at band entry

**Evidence: culture.**

| Measure | B1 | B2 | B3 | B4 |
|---|---|---|---|---|
| Culture body median | 116.5 | 227.5 | 168.5 | 275 |
| Culture terms median | 4.5 | 10.5 | 3.0 | 4.0 |
| Range | 83–185 | 187–246 | 104–224 | 142–343 |

B3U1 is 104 characters with 3 terms, shorter than B1U8 (185/10) and less than half of B2's median. B3 as a band has fewer culture terms than B2 despite being two bands higher.

**Evidence: speaking/activity/i_can.**

| Unit | Speaking model hanzi | Activity steps | i_can statements | Text hanzi |
|---|---|---|---|---|
| B2 median | 139 | 5 | 7.5 | 239.5 |
| B3U1 | 73 | 4 | 5 | 342 |
| B3U2 | 80 | 4 | 6 | 293 |
| B4U1 | 76 | 4 | 5 | 551 |
| B4U2 | 90 | 4 | 5 | 478 |

**Why it matters.** The productive and cultural strands do not rise with the receptive strand. At B3U1 and B4U1 the student is asked to read the longest text so far but is given the shortest speaking model and the thinnest culture block since B1. This is the opposite of a ramp: it is a cliff in reading and a dip in support. A teacher planning the first week of B3/B4 will find less to say about the topic than in B2, while the text is harder.

**Fix.** Either (a) raise B3U1–U2 and B4U1–U2 culture/speaking/activity to at least the previous band's median (B3: culture ≥ 200, terms ≥ 6, speaking ≥ 120; B4: culture ≥ 220, speaking ≥ 130), or (b) declare an “entry ramp” rule: the first two units of each band deliberately consolidate, with the load rising from U3. If (b), say so in the teacher notes and in the front matter, and make the text length follow the same ramp (B4U1 is currently the longest text in the book, which contradicts the ramp).

**Decision.** (a) or (b); if (b), whether B4U1's text should be trimmed to start below 500.

---

#### R5-S09 · Major · B4's length budget is systematically low

**Evidence.** B4 text median 511.5 against a 400–500 budget. Six of eight units exceed 500: U1 551, U3 503, U4 513, U5 510, U6 537, U8 519. B4 reading median 386 against 300–380; six of eight exceed 380: U1 386, U3 403, U4 404, U5 394, U7 385, U8 386. B3 also has three text overruns (U4 365, U7 375, U8 376) and one reading overrun (U7 276), but its median is inside the range. B1/B2 overruns are isolated (B1U8, B2U2, B2U6).

**Why it matters.** validate.py currently reports 18 warnings at a ~5% tolerance. My exact count is 29 overruns, of which 11 are marginal (≤5%) and therefore not warned. The B4 pattern is not noise: the median is over the maximum, so the budget is wrong for the band as authored. If the budget is a hard curriculum constraint, six units need trimming; if it is a guide, the band budget should be 440–560 (text) and 330–420 (reading). Doing neither leaves every future review arguing about the same six units.

**Fix.** Choose one:

- **A:** keep 400–500/300–380 and trim B4 U1, U3, U4, U5, U6, U8 (and B3 U4/U7/U8) by 3–10%.
- **B:** raise B4 to 440–560/330–420 and B3 to 280–380/200–280; update series_constants, the reference pack and validate.py; document the change.
- **C:** keep the budget but add a per-unit “length exception” field with a reason, so the warnings become intentional.

**Decision.** A, B or C.

---

#### R5-S10 · Minor · B4 writing task plateaus at 8–10 sentences

**Evidence.** B1 scaffolds 3–4 frames with blanks; B2 five frames with blanks; B3 five sentence starters with no blanks, prompts 6–8 / 8–10 / 10–12 sentences; B4 five sentence starters, prompts 8–10 sentences in all eight units. B4U8 adds rhetorical demands (audience, pause, what you will do differently) but not length.

**Why it matters.** B3U8 already asks for 10–12 sentences; B4U1 drops to 8–10 and stays there. The senior book's writing load is flat while its reading load rises 47%. The rhetorical demand rises, so this may be a deliberate “quality over quantity” choice, but it is not stated anywhere.

**Fix.** Either ramp B4: U1–U2 8–10, U3–U4 10–12, U5–U6 12–14, U7–U8 14–16; or state in B4 conventions that length stays at 8–10 and the progression is rhetorical (audience, evidence, counter-argument). If the latter, add one sentence to the writing task rubric so teachers do not mark length.

**Decision.** Ramp or hold.

---

#### R5-S11 · Observation · Character complexity rises once, then flattens

**Evidence.** Mean strokes per core character: B1 5.8, B2 7.9, B3 8.0, B4 8.3. Total core stroke load per unit: B1 ~41, B2 ~71, B3 ~88, B4 ~108. The B1→B2 jump is real (simple strokes to full characters); B2→B3→B4 adds characters, not complexity.

**Why it matters.** This is not a defect: high-frequency characters at B3/B4 are not necessarily more complex. But it means “character difficulty” is carried by count and by word complexity, not by stroke count. If a future review uses stroke count as a difficulty proxy, it will under-read B3/B4. Note it; do not change it.

---
### C. Review and recycling

#### R5-S12 · Major · The B3 review sequence is broken

**Evidence: review coverage of the immediately preceding unit.**

| Book | U2 | U3 | U4 | U5 | U6 | U7 | U8 |
|---|---|---|---|---|---|---|---|
| B1 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 |
| B2 | 10/13 | 10/13 | 10/13 | 10/13 | 10/13 | 10/13 | 10/13 |
| B3 | **0/16** | **0/16** | 14/16 | 16/16 | 16/16 | 11/16 | 11/16 |
| B4 | 13/19 | 15/19 | 15/19 | 15/19 | 15/19 | 15/19 | 15/19 |

**Evidence: what B3 actually reviews.**

- B3U1 review.read_chars: 住在街公园城市店买朋友帮助老师打球 — Book 2 U5/U6/U8 material, not a prior B3 unit (there is none).
- B3U2: 动吃喝早晚果水睡米肉菜蛋起跑运面 — Book 2 U1/U4 material. **None of B3U1's 16 characters.**
- B3U3: 公动医园坐城市店旁步街路边近远院馆 — 8 of U1's 17, plus Book 2 material.
- B3U4: 旅行车飞机票乘开骑站到铁航照途城市洲海 — 14 of U3's 16.
- B3U5: 国比较跟最南北东西样别首都京万亿世界化 — 16 of U4's 16.
- B3U6: 故事传说王从前后变成久神话仙完怕国比最 — 16 of U5's 16.
- B3U7: 科技电脑网视信息用能玩公园河海山地气车街路 — 11 of U6's 16.
- B3U8: 环境保护树草净垃圾扔空春节年红火龙灯月饼团圆端粽赛 — 11 of U7's 16 **plus current-unit festival words** (春节/年/红/火/龙/灯/月/饼/团/圆/端/粽/赛).

**Why it matters.** B3U2 is a food-and-health unit whose own characters (饭身体健康常营养蔬鲜得, 炼渴饿瘦胖) are never reviewed in U3. U3 reviews U1 instead. From U4 onward the review is a partial prior-unit review (14/16, 16/16, 16/16, 11/16, 11/16), not the clean 100% of B1. And U8 pre-teaches its own festival vocabulary in the review block, so the “review” is partly a unit opener.

**Fix.** Rebuild B3 review blocks to the B1 rule: all of the immediately preceding unit's core+extension characters, no current-unit characters. If B3U1–U2 are meant as a Book 2 bridge, label them “Book 2 review” and add a separate U3 review of U2; do not leave U2 unreviewed. For U8, move the festival words into the unit's characters_core/vocabulary or into a “before you read” box, not review.read_chars.

**Decision.** Whether B3U1–U2 are a deliberate two-unit bridge; if yes, where U2's review goes.

---

#### R5-S13 · Minor · Review coverage is not consistent across books

**Evidence.** B1 reviews all 10 prior core+extension characters; B2 reviews 10 of 13 (all core + one extension, dropping three extension characters); B3 varies 0–16/16; B4 reviews 15 of 19 (all core + two extension). No book states whether extension characters are in the review set.

**Why it matters.** A teacher cannot tell whether “review” means “all characters” or “core only”. B2's 10/13 is systematic (three extension characters dropped every unit), not accidental; B4's 15/19 is also systematic. B1 is the only book that reviews everything.

**Fix.** Define the review set once: “review = all core characters + all extension characters from the previous unit” (B1's current rule), or “review = core only” (then B1 should drop its three extension characters). Apply it to all books; if the rule is core-only, say so in the conventions.

**Decision.** All or core-only.

---

#### R5-S14 · Minor · B1U1's review block reviews its own unit before it is taught

**Evidence.** B1U1 review.read_chars = 这不也什么谁, which are exactly the U1 recognise_row; find_task = “在这一页找一找：哪些字里有“人”？” — 人 is a U1 core card. Every other unit's review uses prior material.

**Why it matters.** A “review” at the start of the first unit cannot review anything. As written, it pre-teaches the unit's R row and core character before the characters_core block, which inverts the lesson sequence. It may be intended as a “meet the book” diagnostic, but it is labelled review and sits in the review slot.

**Fix.** Either move B1U1's review block after characters_core, or relabel it “开始以前 / Before we start” and give it a diagnostic task that does not assume the characters. Do not leave it as the only unit whose review is current-unit material.

**Decision.** Move or relabel.

---

#### R5-S15 · Minor · B3U8's review mixes current-unit vocabulary

**Evidence.** B3U8 review.read_chars includes 春节, 年, 红, 火, 龙, 灯, 月, 饼, 团, 圆, 端, 粽, 赛 — the festival vocabulary taught in U8 itself. It also includes 11 of U7's 16 environment characters.

**Why it matters.** The review block is the first block of the unit; using U8's own words there means the student is asked to read words before the unit teaches them. It also makes the review load look larger (25 characters) than the prior unit supports (16).

**Fix.** Keep U8 review to U7's 16 characters; move the festival words to the unit's vocabulary or a “before you read” box. If the intent is a cumulative festival review, label it “节日词复习” and place it after the vocabulary block.

**Decision.** Same as R5-S12.

---

### D. Streams and homework

#### R5-S16 · Minor · The L-stream share is not monotonic

**Evidence.** L-stream items per book: B1 16/96 (17%), B2 24/96 (25%), B3 19/96 (20%), B4 32/96 (33%). Composition:

| Book | L kinds |
|---|---|
| B1 | translate 8, draw_label 8 |
| B2 | choose 8, write_sentence 8, translate 8 |
| B3 | write_sentence 8, translate 8, draw_label 3 (U6–U8 only) |
| B4 | read_answer 8, write_sentence 16, translate 8 |

**Why it matters.** B2 gives Stream L a larger share than B3, and B3's draw_label appears only in the last three units, so the L pathway changes shape mid-band. B4 doubles write_sentence (one sentence-level, one paragraph-level) but does not label the difference. The stream is supposed to be a pathway, not a per-book quota.

**Fix.** Set a band-scaled L target (e.g. 2 items/unit B1, 3 B2, 3–4 B3, 4 B4) and keep the L kinds stable within a band. Split B4's write_sentence into write_sentence and write_paragraph so the L load is visible. If B3's draw_label is a deliberate U6–U8 ramp, say so.

**Decision.** The L target per band.

---

#### R5-S17 · Minor · The optional flag is used once, in B1 only

**Evidence.** B1: draw_label (L) is optional: true in all eight units; translate (L) is optional: false. B2/B3/B4: every L item is optional: false. No other item in the series is optional.

**Why it matters.** If optional means “Stream S may skip”, then B2–B4's L items are mandatory for everyone, which contradicts the two-stream design. If it means “optional for Stream L”, then B1's translate should also be optional. The flag currently has no consistent meaning.

**Fix.** Define optional as “may be skipped by Stream S” and set it true on every L item; or remove the field and let stream: L carry the meaning. Do not leave one B1 kind flagged and everything else unflagged.

**Decision.** Which semantics.

---

#### R5-S18 · Major · Take-home tasks depend on a Chinese-speaking adult

**Evidence.** 56 tasks mention family: 29 require an answer from a family member (B1 7, B2 8, B3 4, B4 10) and 27 are output-only — read or say something to family (B1 11, B2 16). Examples of the first kind: B1U5 day 4 “问一问家里人：你属什么？记住他们的动物。”; B1U6 day 4 “问一问家里人：你最爱吃什么？”; B2U1 day 3 “问一问家里人：你每天几点起床？几点睡觉？”; B4U3 day 2 “问家里人：他们觉得我们社区最大的问题是什么？”.

B2 is the heaviest book: all eight units have three family-dependent listen-speak days (one ask, two read/say-to-family), 24 in total.

**Why it matters.** series_constants.take_home_rule says tasks must be completable by a child **without a Chinese-speaking adult present**, using only in-unit content. A task that asks “问一问家里人：你小的时候…” assumes (a) an adult at home, (b) an adult who can answer in Chinese or whose answer the child can translate, and (c) family history the unit does not supply. B2 is the worst case: three of its five listen-speak days in every unit depend on a family member.

**Fix.** Rewrite the family-dependent tasks as self-contained: record yourself, draw/sort the unit's cards, read the model sentence aloud three times, write three sentences from the unit's frames, or ask in English and report one fact in Chinese (with a model). If family talk is pedagogically important, keep it as an optional “bonus” task, not the required day. Add a validate check: no task_zh in the required days may contain 问家里人 / 问家里的大人 / 问家里最年长的人 unless it is marked optional.

**Decision.** Rewrite all, or keep as optional bonus.

---

### E. Closed vocabulary and S-tier

#### R5-S19 · Major · Strict-context closed-vocabulary breaches

**Method.** Strict contexts: text without pinyin, reading without pinyin, culture body (relaxed palette: allowed if W/R/S or glossed), exercise stem_zh/questions_zh/options/answer/script_zh (not prompt_zh, which is teacher-read), speaking/activity models, take_home.task_zh, i_can. S = this unit's vocabulary rows + culture terms + culture glossed + poem title/author + unit.s_support + band instruction lexicon. Names 明明/小红/小明/小文/王老师/小李/小张/大卫/安娜/杰克/玛丽 are allowed. Recite, etymology, radical explanations, prompt_zh and review.find_task are exempt.

**Confirmed breaches (character, context, first taught).**

| Unit | Context | Characters | First taught |
|---|---|---|---|
| B3U4 | reading | 通 | never |
| B3U6 | reading | 寄 | never |
| B3U6 | item 9 | 其实 | 其 B4U8, 实 B4U1 |
| B4U5 | item 3 | 始 | B4U8 |
| B4U6 | text | 留, 考 | never |
| B4U6 | item 3 | 管 | never |
| B4U6 | item 6 | 考 | never |
| B4U7 | text, home | 片 | never |
| B4U8 | text | 之, 译 | never |
| B4U8 | reading | 落 | never |
| B4U8 | item 3 | 之, 译 | never |

**Instruction-lexicon omissions (not content defects, but they cause breaches).** 指 (never W/R; in every “指一指” prompt), 字 (W B2U2; B1U3/U4/U5/U6 home and item 12), 花 (never; B1U6 item 5), 属 (W B4U6; B1U5/U8 home), 色 (never; B1U8 i_can).

**Culture-body breaches (unglossed, outside W/R/S).** B1U2 以/可; B1U3 以/国; B1U4 国/气/认; B1U5 亚/以/利/和/澳; B1U6 亚/利/样/澳; B1U7 亚/利/澳; B1U8 属/猪/猴/色/虎/蛇/鸡/鼠; B2U3 月; B2U5 思/意; B2U7 友/朋; B2U8 京; B3U3 辆; B3U4 墨/尔; B4U5 特; B4U8 之. Many are S in an earlier unit (e.g. 亚/利/澳 from 澳大利亚 at B1U1) but not in the unit where the culture body reuses them.

**Why it matters.** The closed-vocabulary rule is what makes the series readable at each band. A character that is never taught but appears in a strict context is either a typo, a missing gloss, or a missing teaching slot. The culture-body list is mostly the third case: a term is glossed in one unit and reused unglossed in another.

**Fix.** Per item: add to the instruction lexicon (指, 字), add to s_support (花, 色, 属), replace with a taught synonym, or gloss in the culture glossed list. For 通/寄/留/考/片/落/之/译/管/百: either teach them (they are common enough to deserve a slot) or replace them. The B4 reading 落 and text 之/译 are the most visible because they are in the main text, not an exercise.

**Decision.** Which of the never-taught characters to teach vs replace.

---

#### R5-S20 · Major · S-tier is declared per unit but reused across units

**Evidence.** s_tier_policy defines S as “this unit's vocabulary rows + culture terms + this unit's own poem title/author + unit.s_support + the standing instruction lexicon”. It is unit-local. But B4U1's s_support includes 百, 留, 考, 译, 通, 连, 错; B4U6's text reuses 留/考 without declaring them; B4U8's text reuses 译 without declaring it. B4U7/U8 reuse 百 in item 12 without declaring it. The same pattern appears in B1 culture: 亚/利/澳 are S in B1U1 via 澳大利亚, then unglossed in B1U5–U7 culture.

**Why it matters.** S is supposed to be a safety net: “this character is printed with pinyin so you can keep going”. If S expires at the unit boundary, a character introduced as S becomes a closed-vocabulary breach the next time it appears. If S is cumulative, the policy text and validate.py are wrong. Either way, the current combination produces false breaches and real ones that look alike.

**Fix.** Make S cumulative within a band (or within the series) and update s_tier_policy, validate.py and the appendix s_support_index; or keep S unit-local and require every reuse to be re-declared. Cumulative is the better reading of “supported”: a child who has seen 留 with pinyin once should not be blocked by it later.

**Decision.** Cumulative or unit-local.

---

#### R5-S21 · Minor · Pinyin spelling drift

**Evidence (tone-preserving, punctuation-stripped comparison).**

| Normalised | Variants | Count |
|---|---|---|
| yìdiǎn | yìdiǎn, yì diǎn | B1 7, B2 18 + 9, B3 5, B4 1 |
| rénmínbì | rénmínbì, Rénmínbì | B2 1 + 1 |
| yuánxiāojié | yuánxiāojié, Yuánxiāojié | B1 1, B3 4 + 2 |
| wǔyuèwǔrì | wǔyuè wǔrì, wǔyuè wǔ rì | B3 |
| dàxuě | dà xuě, Dàxuě | poem line vs title |
| qīxī | qīxī, Qīxī | B3 |
| táng | Táng, táng | dynasty vs sugar (context-dependent) |
| de shíhou | … de shíhou, de shíhou | ellipsis |

**Why it matters.** P3 named pinyin word-division drift as a recurring class and proposed a check. The drift is small but real, and it is exactly the kind of thing a student notices: the same word spelled two ways in the same book.

**Fix.** Standardise yìdiǎn (one word, no space), rénmínbì (lowercase, not a proper name), Yuánxiāojié (festival name, capital), wǔyuè wǔrì (month-day as two words) or wǔyuèwǔrì (set phrase) — pick one; apply series-wide. Add the P3 check.

**Decision.** The four spellings; the rest is mechanical.

---

### F. Template uniformity

#### R5-S22 · Observation · Every unit has exactly the same shape

**Evidence.** 12 exercises, 10 home tasks, 5 days per track, 8 units per book, 8 recognise characters, 4–6 culture terms, 3–5 activity steps. B2 must_know is exactly 8 in all eight units. B4 writing is 8–10 sentences in all eight units.

**Why it matters.** Uniformity is a feature for a teacher planning a week; it becomes a defect when it overrides content. The flat B2 must_know and the flat B4 writing length look like template artifacts, not decisions. This observation supports R5-S07 and R5-S10; it is not a separate fix.

**Decision.** None.

---

## 4. R3 close-out verification

This section exists because the user's first ask was “review existing content, not just the previous questionnaire”. The questionnaire was answered; the question is whether the answers reached the files.

### 4.1 What the ledger says

The ledger has 318 entries, mostly status: ruled, disposition: fixed. It also records the Band 4 radical policy:

- **LEDGER-0257** (HIGH, knowledge depth progression): Band 4 operates below its cohort; radical tasks in the final unit; prose simplified to fit the palette. “NOT closed: a systematic Band 4 register lift across all eight units is a structural rebuild.”
- **LEDGER-0294**: the radical-family device judged unsuitable at Band 4.
- **LEDGER-0305**: seven of eight B4 units had find_radical at item 3; all seven replaced with a core-vocabulary choose exercise.
- **LEDGER-0306**: extension.radical_corner removed from all eight B4 units; schema amended to Bands 1–3 only.
- **LEDGER-0308**: cast continuity and the 元日/回乡偶书 repeats confirmed as designed.

Those entries are consistent with the data: B4 has no radical_corner, no find_radical exercise, and the appendix radical_corners is empty. Good.

### 4.2 What the content says

The three R3 policy answers are not reflected:

| R3 item | Answer | Expected | Actual |
|---|---|---|---|
| P2(a) | “(a) is good” | Remove B4 review find_task radical hunt and Stream L day-2 radical hunt; drop radicals from s_support | 8/8 review hunts remain; 8/8 day-2 hunts remain; 讠 扌 辶 竹 礻 忄 remain in s_support |
| P3 | blank (apply) | Fix all instances; add four validate.py checks | No checks; choose one-use missing 20/32; answer_note missing 68 open items; pinyin drift present |
| P4 | “recommendation is good”; use 进行了 | Saturday morning = Chinese school everywhere; B4U5 进行了面试 | B2U4 running, B2U4 school football, B2U6 shopping, B3U1 Saturday afternoon class, B4U5 Sunday 做了一次面试 |

### 4.3 Why this matters more than a new finding

A new finding is a judgment call; an unapplied approved fix is a fact. The books currently contain text that the project has already decided to change. If R5 produces another questionnaire without first closing these, the next round will rediscover them. The fix pass should start with P2(a), P3 and P4, then re-run validate.py, then apply the structural fixes in this report.

### 4.4 A minimal close-out check

Add to validate.py:

1. **Policy-locator check:** a small JSON of approved fixes with locator + must_not_contain + must_contain; fail if the old text is still there. This catches P2(a)/P4 mechanically.
2. **Choose one-use check:** every choose prompt must contain 用一次 / 只用一次 / 每个…用一次, unless it explicitly says 可以用两次.
3. **Answer-note check:** every write_sentence, translate, reorder, ask_answer, read_answer with more than one valid answer must have answer_note.
4. **Pinyin spelling check:** normalise pinyin (strip punctuation, keep tones), group by toned key, fail on more than one spelling; allow a whitelist for genuine homographs.
5. **Family-task check:** required task_zh may not contain 问家里人 / 问家里的大人 / 问家里最年长的人.
6. **Review-scope check:** review.read_chars must be a subset of the previous unit's core+extension (except U1, which is a book-entry review and must be labelled).
7. **Vocabulary-duplicate check:** no vocabulary.rows[*].word may repeat within a book unless is_review: true.

These are cheap and would have caught most of this report.

---
## 5. Findings register

| ID | Severity | Finding | Fix type | Decision? |
|---|---|---|---|---|
| R5-S01 | Critical | R3 close-out partly applied (P2a, P3, P4) | Apply approved answers + checks | No (wording only) |
| R5-S02 | Major | B3 pinyin contradicts its convention (4/8 dialogues) | Remove pinyin or change convention | A/B/C |
| R5-S03 | Major | B1 pinyin promise overbroad; instruction set not surfaced; 指/字 missing | Add pinyin/page or narrow claim | (a)/(b) |
| R5-S04 | Major | Exercise taxonomy unstable; listening inverts at B2→B3 | Canonical item list | Approve list |
| R5-S05 | Minor | Radical strand repeats; B4 convention stale; residual radical tasks | Label revisits; fix convention; remove tasks | Revisit or replace |
| R5-S06 | Minor | Front matter schema/claims drift | Normalise keys/claims | B3 s_support page? |
| R5-S07 | Major | Vocabulary load non-monotonic; rows mean different things; tier regressions | One semantics; dedupe; targets | A/B |
| R5-S08 | Major | Culture peaks B2, dips B3; speaking/activity dip at band entry | Raise entry load or declare ramp | (a)/(b) |
| R5-S09 | Major | B4 length budget systematically low (median over max) | Trim or raise budget or exceptions | A/B/C |
| R5-S10 | Minor | B4 writing plateaus at 8–10 sentences | Ramp or state rhetorical progression | Ramp/hold |
| R5-S11 | Observation | Character complexity rises once, then flattens | Note only | No |
| R5-S12 | Major | B3 review sequence broken; U2 never reviewed | Rebuild review blocks | Bridge intent? |
| R5-S13 | Minor | Review coverage inconsistent (100%, 77%, 0–100%, 79%) | Define review set | All/core-only |
| R5-S14 | Minor | B1U1 review pre-teaches its own unit | Move or relabel | Move/relabel |
| R5-S15 | Minor | B3U8 review mixes current-unit festival words | Move words out of review | Same as S12 |
| R5-S16 | Minor | L-stream share non-monotonic (17/25/20/33%) | Band-scaled target; split B4 kinds | Target |
| R5-S17 | Minor | optional flag used once, B1 only | Define or remove | Semantics |
| R5-S18 | Major | 56 family tasks; 29 ask a family member (7/8/4/10); B2 24 total | Rewrite or mark optional | Rewrite/optional |
| R5-S19 | Major | Strict-context palette breaches (B3/B4) + culture unglossed | Teach/replace/gloss | Which to teach |
| R5-S20 | Major | S-tier unit-local but reused across units | Make S cumulative or re-declare | Cumulative/unit |
| R5-S21 | Minor | Pinyin spelling drift (yìdiǎn, 人民币, 元宵节, 五月初五) | Standardise + check | Four spellings |
| R5-S22 | Observation | Template uniformity (12 items, 10 tasks, flat B2 must_know) | Note only | No |

**Counts:** 1 critical, 10 major, 9 minor, 2 observations. (R5-S01 is critical because it is a process failure that invalidates the ledger's “fixed” status; the others are content/architecture.)

---

## 6. What I recommend doing first

1. **Close R3.** Apply P2(a), P3, P4. This is not optional; the content contradicts approved decisions. Re-run validate.py. Add the seven checks in 4.4.
2. **Fix B3 pinyin.** Choose A/B/C for R5-S02. If A, strip line_pinyin from B3 dialogues; if B, change the convention and add the rationale. This is a one-file, mechanical change either way.
3. **Rebuild B3 review.** This is the only structural fix that needs authoring: eight review blocks, 16–19 characters each, prior-unit only. R5-S12.
4. **Fix the vocabulary model.** Decide A/B for R5-S07; dedupe B1/B2; set must_know targets; fix core→L demotions. This affects the appendix index and the renderer.
5. **Fix B4 length.** Decide A/B/C for R5-S09. If B, update series_constants and the reference pack; if A, trim six units.
6. **Lift the B3/B4 entry.** Decide (a)/(b) for R5-S08. If (a), author culture/speaking for B3U1–U2 and B4U1–U2; if (b), write the ramp rule and trim B4U1.
7. **Then the smaller items:** exercise taxonomy, radical repeats, front matter, L target, optional flag, take-home family tasks, palette breaches, pinyin drift.

The order matters: 1–2 are corrections of things already decided; 3–6 are design choices; 7 is cleanup.

---

## Appendix A — Band medians

| Measure | B1 | B2 | B3 | B4 |
|---|---|---|---|---|
| Core W / unit | 7 | 9 | 11 | 13 |
| Extension W / unit | 3 | 4 | 5 | 6 |
| Recognise R / unit | 8 | 8 | 8 | 8 |
| Vocabulary rows | 41 | 68.5 | 29 | 44 |
| New words | 37 | 57 | 28 | 44 |
| must_know | 14 | 8 | 14 | 12 |
| Text hanzi | 153.5 | 239.5 | 347 | 511.5 |
| Mean sentence | 8.8 | 11.4 | 14.6 | 16.6 |
| Reading hanzi | 76 | 162.5 | 238 | 386 |
| Culture body | 116.5 | 227.5 | 168.5 | 275 |
| Culture terms | 4.5 | 10.5 | 3.0 | 4.0 |
| Speaking model | 86.5 | 139 | 142 | 133.5 |
| Activity steps | 4 | 5 | 4 | 4 |
| i_can statements | 7 | 7.5 | 7 | 5 |
| Home task hanzi | 136 | 153 | 207 | 198 |
| Mean strokes / core char | 5.8 | 7.9 | 8.0 | 8.3 |

---

## Appendix B — Per-unit table

Columns: core / ext / rows / new words / must_know / text hanzi / reading hanzi / culture hanzi / culture terms / speaking hanzi / activity steps / i_can / review coverage of previous unit.

| Unit | Core | Ext | Rows | New | Must | Text | Read | Cult | Terms | Speak | Act | Ican | Review |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B1U1 | 7 | 3 | 41 | 41 | 11 | 145 | 75 | 108 | 4 | 69 | 4 | 6 | — |
| B1U2 | 7 | 3 | 41 | 31 | 12 | 163 | 75 | 119 | 4 | 81 | 4 | 6 | 10/10 |
| B1U3 | 7 | 3 | 41 | 38 | 15 | 147 | 66 | 146 | 4 | 85 | 4 | 7 | 10/10 |
| B1U4 | 7 | 3 | 41 | 34 | 13 | 144 | 77 | 83 | 4 | 86 | 4 | 7 | 10/10 |
| B1U5 | 7 | 3 | 41 | 40 | 14 | 158 | 69 | 114 | 6 | 94 | 4 | 7 | 10/10 |
| B1U6 | 7 | 3 | 42 | 36 | 14 | 153 | 79 | 101 | 5 | 87 | 4 | 7 | 10/10 |
| B1U7 | 7 | 3 | 50 | 39 | 15 | 154 | 80 | 121 | 5 | 96 | 4 | 7 | 10/10 |
| B1U8 | 7 | 3 | 53 | 35 | 15 | 172 | 93 | 185 | 10 | 106 | 4 | 8 | 10/10 |
| B2U1 | 9 | 4 | 57 | 57 | 8 | 230 | 172 | 225 | 9 | 134 | 5 | 7 | — |
| B2U2 | 9 | 4 | 51 | 44 | 8 | 266 | 155 | 187 | 10 | 145 | 5 | 7 | 10/13 |
| B2U3 | 9 | 4 | 59 | 57 | 8 | 230 | 150 | 244 | 12 | 121 | 5 | 7 | 10/13 |
| B2U4 | 9 | 4 | 65 | 59 | 8 | 229 | 160 | 230 | 13 | 120 | 5 | 7 | 10/13 |
| B2U5 | 9 | 4 | 72 | 62 | 8 | 238 | 159 | 202 | 13 | 132 | 5 | 8 | 10/13 |
| B2U6 | 9 | 4 | 73 | 56 | 8 | 272 | 172 | 241 | 11 | 149 | 5 | 8 | 10/13 |
| B2U7 | 9 | 4 | 82 | 60 | 8 | 247 | 171 | 246 | 9 | 144 | 5 | 9 | 10/13 |
| B2U8 | 9 | 4 | 83 | 49 | 8 | 241 | 165 | 194 | 8 | 164 | 5 | 9 | 10/13 |
| B3U1 | 11 | 5 | 29 | 29 | 12 | 342 | 218 | 104 | 3 | 73 | 4 | 5 | — |
| B3U2 | 11 | 5 | 31 | 31 | 12 | 293 | 235 | 135 | 3 | 80 | 4 | 6 | 0/16 |
| B3U3 | 11 | 5 | 30 | 30 | 13 | 336 | 217 | 183 | 3 | 92 | 4 | 6 | 0/16 |
| B3U4 | 11 | 5 | 29 | 27 | 14 | 365 | 260 | 156 | 3 | 136 | 4 | 7 | 14/16 |
| B3U5 | 11 | 5 | 28 | 28 | 14 | 341 | 220 | 168 | 3 | 148 | 4 | 7 | 16/16 |
| B3U6 | 11 | 5 | 28 | 28 | 14 | 352 | 241 | 169 | 3 | 154 | 4 | 7 | 16/16 |
| B3U7 | 11 | 5 | 28 | 27 | 14 | 375 | 276 | 224 | 3 | 176 | 5 | 7 | 11/16 |
| B3U8 | 11 | 5 | 29 | 28 | 14 | 376 | 241 | 221 | 4 | 175 | 5 | 7 | 11/16 |
| B4U1 | 13 | 6 | 46 | 46 | 12 | 551 | 386 | 142 | 4 | 76 | 4 | 5 | — |
| B4U2 | 13 | 6 | 44 | 42 | 12 | 478 | 363 | 238 | 3 | 90 | 4 | 5 | 13/19 |
| B4U3 | 13 | 6 | 44 | 44 | 13 | 503 | 403 | 195 | 3 | 124 | 4 | 5 | 15/19 |
| B4U4 | 13 | 6 | 44 | 44 | 12 | 513 | 404 | 310 | 4 | 118 | 4 | 5 | 15/19 |
| B4U5 | 13 | 6 | 44 | 41 | 12 | 510 | 394 | 306 | 4 | 143 | 4 | 5 | 15/19 |
| B4U6 | 13 | 6 | 44 | 41 | 12 | 537 | 375 | 288 | 4 | 163 | 4 | 5 | 15/19 |
| B4U7 | 13 | 6 | 44 | 44 | 12 | 498 | 385 | 262 | 5 | 170 | 4 | 6 | 15/19 |
| B4U8 | 13 | 6 | 44 | 44 | 12 | 519 | 386 | 343 | 4 | 209 | 4 | 6 | 15/19 |

---

## Appendix C — Exercise kinds

| Kind | B1 | B2 | B3 | B4 |
|---|---|---|---|---|
| listen_point | 8 | — | 8 | 8 |
| listening | — | 8 | — | — |
| match | 8 | 8 | 8 | 8 |
| find_radical | 8 | 8 | 8 | — |
| fill_blank | 8 | 16 | 8 | 8 |
| choose | 8 | 8 | 8 | 16 |
| reorder | 8 | 8 | 8 | 8 |
| true_false | 8 | 8 | 8 | 8 |
| read_answer | 8 | 8 | 8 | 8 |
| ask_answer | 8 | 8 | 8 | 8 |
| write_sentence | 8 | 8 | 8 | 16 |
| translate | 8 | 8 | 8 | 8 |
| draw_label | 8 | — | 8 | — |

L-stream: B1 translate + draw_label (16); B2 choose + write_sentence + translate (24); B3 write_sentence + translate + draw_label (U6–U8, 19); B4 read_answer + write_sentence ×2 + translate (32).

---

## Appendix D — Pinyin presence

| Block | B1 | B2 | B3 | B4 |
|---|---|---|---|---|
| text prose | full | full | none (U3/U6/U7/U8) | none |
| text dialogue | — | — | line_pinyin (U1/U2/U4/U5) | — |
| extension reading | full | full | none | none |
| vocabulary | yes | yes | yes | yes |
| recite | yes | yes | yes | yes |
| speaking/activity | yes | yes | yes | yes |
| culture body | no | no | no | no |
| exercises | no | no | no | no |
| take_home | no | no | no | no |
| i_can | no | no | no | no |

---

## Appendix E — Radical corner sequence

| Band | U1 | U2 | U3 | U4 | U5 | U6 | U7 | U8 |
|---|---|---|---|---|---|---|---|---|
| B1 | 亻 | 女 | 一 | 口 | 犭 | 艹 | ⺮ | 火 |
| B2 | 日 | 讠 | 雨 | 𧾷 | 氵 | 亻 | 囗 | 又 |
| B3 | 辶 | 饣 | 氵 | 囗 | 讠 | 亻 | 艹 | 礻 |
| B4 | — | — | — | — | — | — | — | — |

Repeats: 亻 ×3; 氵 ×2; 讠 ×2; 囗 ×2; 艹 ×2.

---

## Appendix F — Exact length overruns

validate.py warns at a ~5% tolerance; the list below is exact (any amount over the band maximum).

| Unit | Text | Max | Over | Unit | Reading | Max | Over |
|---|---|---|---|---|---|---|---|
| B1U2 | 163 | 160 | +1.9% | B1U8 | 93 | 80 | +16.2% |
| B1U8 | 172 | 160 | +7.5% | B2U1 | 172 | 160 | +7.5% |
| B2U2 | 266 | 240 | +10.8% | B2U6 | 172 | 160 | +7.5% |
| B2U6 | 272 | 240 | +13.3% | B2U7 | 171 | 160 | +6.9% |
| B2U7 | 247 | 240 | +2.9% | B2U8 | 165 | 160 | +3.1% |
| B2U8 | 241 | 240 | +0.4% | B3U7 | 276 | 260 | +6.2% |
| B3U4 | 365 | 350 | +4.3% | B4U1 | 386 | 380 | +1.6% |
| B3U6 | 352 | 350 | +0.6% | B4U3 | 403 | 380 | +6.1% |
| B3U7 | 375 | 350 | +7.1% | B4U4 | 404 | 380 | +6.3% |
| B3U8 | 376 | 350 | +7.4% | B4U5 | 394 | 380 | +3.7% |
| B4U1 | 551 | 500 | +10.2% | B4U7 | 385 | 380 | +1.3% |
| B4U3 | 503 | 500 | +0.6% | B4U8 | 386 | 380 | +1.6% |
| B4U4 | 513 | 500 | +2.6% |  |  |  |  |
| B4U5 | 510 | 500 | +2.0% |  |  |  |  |
| B4U6 | 537 | 500 | +7.4% |  |  |  |  |
| B4U8 | 519 | 500 | +3.8% |  |  |  |  |

**Bold pattern:** B4 text and reading are over at the median, not only at the tail. B3 is over at U4/U7/U8 (text) and U7 (reading). B1/B2 overruns are isolated.

---

*End of structure audit. Content/idiomaticity findings are in CFCS_QA_R5_Content_Findings.md; decisions are in CFCS_QA_R5_Questionnaire.md.*
