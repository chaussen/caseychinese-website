# CFCS QA — Round 5 questionnaire

Round 5: structure audit (32 units), content and idiomaticity review (32 units), and the readable edition (HTML and PDF in _r5_reader/index.html). This file asks only what needs your decision. Everything else is in the two reports and will be applied as a fix pass.

| Part | What it is | Items | Your effort |
|---|---|---|---|
| 1 | Policy questions — each settles a whole class | 16 | Read and answer |
| 2 | Content decisions — wording or fact choices | 15 | Read and answer |
| 3 | Fixes I will apply | 8 classes | Skim; object only |
| 4 | Confirmations (checked, judged sound) | 8 | Skim; object only |
| 5 | Already settled — no answer needed | 5 | None |

**How to answer.** Write after ANSWER: under an item. **Blank = the recommendation (A) is applied.** A = apply the recommendation. B = keep the book as it is, or the stated alternative. Anything else you write is taken as your wording and applied as written. Every item is keyed by its id, so answer in place and return this one file.

**What happens next.** I apply Part 1 and Part 2 answers, then the Part 3 fix pass, re-run validate.py, regenerate the back matter and the readable edition, and record every answer against its finding in the R5 ledger. New Chinese written to carry out a blank or A answer will be listed at the end of the close-out note for your spot-check; it is not held back waiting for it.

---

## Part 1 · Policy questions

### P1 · Book 3 pinyin — remove it, keep it for dialogue, or fade it (R5-S02)

B3 conventions say “Book 3 prints no pinyin under the 课文 or the 拓展阅读”. In fact four of eight texts are dialogues (U1, U2, U4, U5) and all four print line_pinyin; the four prose texts print none. The rule is being applied by text form, not by band. B4 has no text pinyin at all.

**Recommendation (A):** remove line_pinyin from B3 dialogues; keep pinyin for recitation, names, culture terms and instruction words. B3 becomes the real transition band and matches B4.

**B:** keep dialogue pinyin and change the convention to “Book 3 prints pinyin only for dialogue”, with a one-line rationale.
**C:** keep pinyin in U1–U2 only, none in U3–U8; change the convention to describe the fade.

ANSWER:

### P2 · What a vocabulary row means (R5-S07)

B1/B2 rows are cumulative banks: 很 appears in all eight B1 units, 和 in eight B2 units; B1 has 49 repeated rows, B2 90. B3/B4 rows are almost all new (2 and 6 repeats). New words per unit are 37 / 57 / 28 / 44; must_know is 14 / 8 / 14 / 12. The field therefore measures different things in different bands, and the load curve is not monotonic.

**Recommendation (A):** rows = new words for the unit, one row per word, no repeats across the book; add review_rows for recycled words; must_know targets 10–12 (B1), 12–14 (B2), 14–16 (B3), 16–18 (B4). Dedupe B1/B2; move 很/和/中国/老师/同学 to review_rows.

**B:** keep cumulative banks, add is_review: true to repeated rows, and define must_know as the new subset. This preserves the current pages but needs a renderer change.

ANSWER:

### P3 · Band 4 length budget (R5-S09)

B4 text median 511.5 against a 400–500 budget; six of eight units exceed 500 (551, 503, 513, 510, 537, 519). Reading median 386 against 300–380; six of eight exceed 380. validate.py warns at ~5%, so 11 of the 29 exact overruns are silent. B3 is over at U4/U7/U8 (text) and U7 (reading).

**Recommendation (A):** keep 400–500/300–380 and trim B4 U1, U3, U4, U5, U6, U8 (and B3 U4/U7/U8) by 3–10%.

**B:** raise B4 to 440–560/330–420 and B3 to 280–380/200–280; update series_constants, the reference pack and validate.py.
**C:** keep the budget and add a per-unit length-exception field with a reason.

ANSWER:

### P4 · Band-entry load in B3/B4 (R5-S08)

Culture body median: B1 117, B2 228, B3 169, B4 275. Culture terms: 4.5 / 10.5 / 3.0 / 4.0. Speaking model: B2 median 139; B3U1 73, B3U2 80; B4U1 76, B4U2 90. Text at the same units: B3U1 342, B4U1 551. The receptive load jumps while the productive/cultural support drops.

**Recommendation (A):** raise B3U1–U2 and B4U1–U2 culture/speaking/activity to at least the previous band's median (B3: culture ≥ 200, terms ≥ 6, speaking ≥ 120; B4: culture ≥ 220, speaking ≥ 130).

**B:** declare an entry ramp — the first two units of each band consolidate, load rises from U3 — and make text length follow the same ramp (B4U1 is currently the longest text in the book, which contradicts the ramp).

ANSWER:

### P5 · Review scope, and the B3 bridge (R5-S12, R5-S13)

B1 reviews 10/10 of the previous unit's core+extension. B2 reviews 10/13 (all core + one extension). B4 reviews 15/19 (all core + two extension). B3 is broken: U2 reviews 0/16 of U1 (it reviews Book 2 food/sport), U3 reviews 8/17 of U1, U7 11/21 of U6, U8 11/25 of U7 plus current-unit festival words. B3U2's own food/health characters are never reviewed.

**Recommendation (A):** review = all core + all extension characters of the immediately preceding unit, in every book; rebuild B3 U3–U8 accordingly. Treat B3U1–U2 as a labelled “Book 2 review” bridge and add a separate U3 review of U2.

**B:** review = core characters only; B1 drops its three extension characters; B3 still needs the U2 gap fixed.

ANSWER:

### P6 · B4 writing length (R5-S10)

B3 prompts reach 10–12 sentences at U8. B4 asks 8–10 sentences in all eight units, with rising rhetorical demand (audience, evidence, counter-argument) but no length increase.

**Recommendation (A):** ramp B4: U1–U2 8–10, U3–U4 10–12, U5–U6 12–14, U7–U8 14–16.

**B:** hold at 8–10 and state in B4 conventions that the progression is rhetorical; add a line to the rubric so teachers do not mark length.

ANSWER:

### P7 · Is S cumulative? (R5-S20)

S is defined as “this unit's” vocabulary rows + culture terms + poem title/author + unit.s_support + instruction lexicon. But B4U1 declares 百/留/考/译/通/连/错 as S; B4U6 reuses 留/考, B4U8 reuses 译, B4U7/U8 reuse 百, none re-declared. B1 does the same with 亚/利/澳 from 澳大利亚.

**Recommendation (A):** make S cumulative within a band (or the series); update s_tier_policy, validate.py and the appendix s_support_index. A child who has seen 留 with pinyin once should not be blocked by it later.

**B:** keep S unit-local and require every reuse to be re-declared.

ANSWER:

### P8 · Take-home tasks that need a Chinese-speaking adult (R5-S18)

56 tasks mention family: 29 ask a family member a question (B1 7, B2 8, B3 4, B4 10) and 27 ask the child to read or say something to family (B1 11, B2 16). B2 is the heaviest: all eight units have three family-dependent listen-speak days (one ask, two read/say-to-family). series_constants.take_home_rule says a child must be able to do the task without a Chinese-speaking adult, using in-unit content.

**Recommendation (A):** rewrite the family-dependent tasks as self-contained (record yourself, draw/sort cards, read the model aloud, write from the frames, or ask in English and report one fact in Chinese with a model).

**B:** keep them as an optional “bonus” task, not the required day, and mark them optional.

ANSWER:

### P9 · L-stream target (R5-S16)

L share: B1 16/96 (17%), B2 24/96 (25%), B3 19/96 (20%), B4 32/96 (33%). B2 gives Stream L more than B3; B3's draw_label appears only in U6–U8; B4 doubles write_sentence without labelling sentence vs paragraph.

**Recommendation (A):** band targets 2 items/unit (B1), 3 (B2), 3–4 (B3), 4 (B4); keep L kinds stable within a band; split B4's write_sentence into write_sentence and write_paragraph.

**B:** keep the current counts; document the B3 U6–U8 draw_label as a deliberate ramp.

ANSWER:

### P10 · Radical repeats (R5-S05)

亻 appears three times (B1U1, B2U6, B3U6); 氵 twice; 讠 twice; 囗 twice; 艹 twice. The explanations do not escalate. B4 has no radical corner (LEDGER-0306), but its conventions still say “Every unit has one”, and B4 review/homework still ask for radical hunts.

**Recommendation (A):** label repeats as “revisit” (or replace them with new radicals), remove the B4 部首 convention, and remove the residual B4 radical tasks per R3 P2(a).

**B:** keep the repeats as deliberate revisits but still label them and fix the B4 convention/tasks.

ANSWER:

### P11 · B3 front-matter s_support (R5-S06)

B3 is the only book whose front_matter.s_support carries content: 18 characters (久声始完展得慢拓拼故方系认诗诵错音首). B1/B2/B4 have an empty list. B3 also lacks the “书上跟你说话的字” entry that B1/B2/B4 have.

**Recommendation (A):** make it a proper page with a title and body (“These characters are supported; you are not expected to write them”), and add the instruction-set entry to B3.

**B:** delete the list; keep front matter uniform with B1/B2/B4.

ANSWER:

### P12 · Never-taught characters in strict contexts (R5-S19)

Confirmed breaches: B3U4 reading 通; B3U6 reading 寄 and item 9 其实; B4U5 item 3 始; B4U6 text 留/考, item 3 管, item 6 考; B4U7 text/home 片; B4U8 text 之/译, reading 落, item 3 之/译. Several are never taught anywhere: 通, 寄, 留, 考, 片, 落, 之, 译, 管, 百. Culture-body unglossed: B1U2 以/可, B1U8 zodiac animals, etc.

**Recommendation (A):** teach the ten never-taught characters (they are common enough to deserve a slot) and gloss the culture-body terms in the unit where they appear.

**B:** replace them with taught synonyms; keep the palette closed.
**C:** add them to s_support with pinyin (supported, not taught).

ANSWER:

### P13 · What optional means (R5-S17)

B1 marks draw_label (L) optional in all eight units; translate (L) is not optional. B2/B3/B4 mark every L item optional: false. No other item is optional.

**Recommendation (A):** optional = “may be skipped by Stream S”; set it true on every L item.

**B:** remove the field; stream: L carries the meaning.

ANSWER:

### P14 · B1 pinyin coverage (R5-S03)

B1 says “almost everything carries pinyin”, but culture body, exercise prompts, take_home, i_can and review have none. The 61-character instruction set is described but not printed; it omits 指 (every “指一指” prompt) and 字 (B1 homework and item 12).

**Recommendation (A):** add pinyin to B1 take_home, i_can and exercise prompts, or print a one-page instruction lexicon with pinyin; add 指 and 字 to the set.

**B:** narrow the convention to “text, reading, vocabulary, speaking and recitation carry pinyin; instructions are read by the teacher”; still add 指 and 字 to the set.

ANSWER:

### P15 · Exercise taxonomy (R5-S04)

B2 calls its comprehension listening “listening” and has two fill_blank; B4 has two choose and two write_sentence and has dropped find_radical and draw_label. The listening ladder is recognise (B1) → comprehend (B2) → recognise (B3/B4), so the senior book has the easiest listening task.

**Recommendation (A):** approve a canonical list: rename B2 listening → listen_answer; add listen_answer to B3/B4; split B2 fill_blank into fill_blank/fill_word; split B4 choose into choose_word/choose_sentence and write_sentence into write_sentence/write_paragraph; document the B4 retirement of find_radical and draw_label.

**B:** keep the current names and add a note in the teacher's guide explaining the differences.

ANSWER:

### P16 · Confirm the R3 close-out (R5-S01)

Three approved R3 answers did not reach the files: P2(a) (B4 radical review/homework tasks), P3 (mechanical fixes + four validate checks), P4 (Saturday morning is Chinese school; B4U5 进行了). This is the first fix pass, not a new question.

**Recommendation (A):** apply P2(a), P3 and P4 as answered, add the seven checks in the structure report (4.4), then re-run validate.py.

**B:** apply only P2(a) and P4, and defer P3 to a later round.

ANSWER:

---
## Part 2 · Content decisions

These are places where the fix depends on what you want the book to say, not on grammar. Each has a recommendation; blank applies it.

### D1 · Which year is B1U8 set in? (R5-C020)

The text says 今年是龙年 twice (character example, activity model). The exercise key says 今年是马年. 2024 is 龙年, 2026 is 马年. The activity asks every student to announce 今年是＿＿年, which will be wrong for most classes if it is fixed to either.

**Recommendation (A):** keep 龙年 in the narrative (the story is set in that year), change the exercise key to 龙年, and change the activity to 今年是＿＿年（填今年的生肖）so the class can use the current year.

**B:** make the whole unit year-neutral: replace 龙年 with ＿＿年 and let the teacher supply the year.

ANSWER:

### D2 · How many people are in 小红's family? (R5-C002)

B1U2 reading lists 爸爸、妈妈、姐姐、弟弟、我 (five), then says 爷爷、奶奶也在我家; its question 小红家有几口人？ has no single answer. B1U3 says 小红说：“我家有七口人。”

**Recommendation (A):** seven — rewrite the U2 reading to list 爸爸、妈妈、姐姐、弟弟、爷爷、奶奶和我, and keep the U3 sentence.

**B:** five — remove the grandparents from the U2 reading and change the U3 sentence to 五口人.

ANSWER:

### D3 · How many Chinese books in 明明's bag? (R5-C017)

B1U7 text says 三本中文书 and both exercise keys use three. The speaking model says 两本 and the extension reading 《我的书包》 says 两本.

**Recommendation (A):** three everywhere — change the speaking model and the reading to 三本.

**B:** two everywhere — change the text and both keys to 两本.

ANSWER:

### D4 · How big is the class, and how many teams? (R5-C032)

B2U2 says 我们班有二十个同学. B2U4 activity says 我们分成三个队，每个队三四个人 (9–12 students). More than half the class has no team.

**Recommendation (A):** twenty students, four teams of five: 我们分成四个队，每个队五个人。

**B:** keep three teams and make them 六七个人 (18–21, close enough for twenty).

ANSWER:

### D5 · The wage in the B4U5 job advertisement (R5-C084)

The ad says 每小时十五块; exercise 5 repeats it. Fifteen dollars an hour is below the Australian national minimum wage (about $24, more for casuals). The unit is about students' first casual jobs.

**Recommendation (A):** 每小时二十五块, and change exercise 5 to match.

**B:** keep 十五块 and add a note that the ad is from an older story / not a real offer.

ANSWER:

### D6 · How many kerbside bins in B4U3? (R5-C075)

The Chinese says three bins (recycling / garden and food / general), then mentions a possible fourth food bin. The English says “usually four bins”, splits recycling into paper-and-plastic vs glass, and adds a food-waste sentence with no Chinese counterpart. In Victoria, food scraps go into the green garden-organics bin (FOGO); glass is being rolled out as a separate bin in some councils.

**Recommendation (A):** describe the Victorian three-bin scheme in both languages — recycling, FOGO (garden plus food), general waste — and add one sentence that some councils are adding a glass bin.

**B:** keep the current Chinese and rewrite the English to match it exactly, without the Victorian detail.

ANSWER:

### D7 · The 八/发 explanation (R5-C005)

B1U3 culture says 中国人很喜欢八，因为“八”和“发”说出来很像. In Putonghua bā and fā are not similar; the pun is Cantonese/southern (baat / faat).

**Recommendation (A):** keep the cultural association but state it as meaning, not sound: 中国人很喜欢八，因为“八”让人想到“发”——发财的“发”。（广东话里两个字的音很像。）

**B:** delete the explanation and keep 八 as a number only.

ANSWER:

### D8 · What does 手足 mean? (R5-C008)

B1U4 glosses 手足 as “brothers and sisters”; the body text says 手足是哥哥、弟弟. 手足 is brothers (兄弟), not sisters.

**Recommendation (A):** gloss as “brothers — literally ‘hands and feet’”, and add 姐妹 separately if the sister pair is wanted.

**B:** keep “brothers and sisters” as a looser gloss; add a note that the classic use is brothers.

ANSWER:

### D9 · Is B1U8 set on 除夕 or 春节? (R5-C021)

The text opens 今天是春节 and then has 年夜饭, red packets and fireworks. 年夜饭 is eaten on 除夕 (New Year's Eve), not on 正月初一.

**Recommendation (A):** open with 今天是除夕。明天就是春节。 and keep the rest; the culture section already explains the sequence.

**B:** keep 春节 as the day and change 年夜饭 to 昨天的年夜饭 / 团圆饭.

ANSWER:

### D10 · The 年糕 explanation (R5-C022)

The gloss says 糕 sounds like 高, “tall”, so it means growing up. The pun is 年年高 — a little higher every year (progress, better fortune), not 长大.

**Recommendation (A):** 年糕 — sticky New Year cake; 糕 sounds like 高 “high”, from 年年高 — a little higher every year.

**B:** keep “growing up” as a child-friendly paraphrase.

ANSWER:

### D11 · The definition of 首都 (R5-C055)

B3U4 says 首都就是一个国家最重要的城市, then two sentences later says Australia's capital is not its biggest city. 首都 is the seat of government.

**Recommendation (A):** 首都就是一个国家政府所在的城市。 / “A capital is the city where a country's government sits.”

**B:** keep “most important city” and drop the Canberra example.

ANSWER:

### D12 · The name 澳式足球 (R5-C035)

B2U4 says 澳式足球用手也用脚，所以中文叫“澳式足球”，不叫“足球”. The name marks a different code, not the use of hands (soccer also forbids hands; rugby league is also hand-and-foot).

**Recommendation (A):** describe the difference rather than derive the name: 澳式足球是澳洲的一种足球，用手也用脚，和足球不一样。中文也叫它“澳式橄榄球”。

**B:** keep the current explanation; it is a simplification, not a factual error.

ANSWER:

### D13 · Saying 你好 at home (R5-C001)

B1U1 take-home asks children to say 你好 when they come home. Chinese family members say 我回来了 (answered 你回来了), not 你好. 你好 is for people outside the family.

**Recommendation (A):** change the task to 回家说“我回来了”; keep 你好 for classmates and the teacher.

**B:** keep 你好 as a general greeting exercise; add a note that 我回来了 is the family form.

ANSWER:

### D14 · The 气口 paragraph in B4U8 (R5-C091)

The Chinese defines 气口 as the places in speech where you stop. The English drops 气口, substitutes 一口气, and says “a sentence should run through on a single breath, without a break in the middle” — the opposite rule. 气口 is also missing from the gloss list.

**Recommendation (A):** rewrite the English around 气口 (“breath gates — the places in speech where you should stop”), keep the pause rule, and add 气口 to the glossed terms.

**B:** drop the 气口 term and teach only 停顿 (the unit already has it).

ANSWER:

### D15 · The time-zone passage in B2U1 (R5-C025)

Chinese: 我们八点四十五分上课的时候，中国的爷爷奶奶也早就起来了. English: “the grandparents in China are still asleep.” 8:45 Melbourne is 5:45–6:45 in China; the English is right, the Chinese is wrong.

**Recommendation (A):** 我们八点四十五分上课的时候，中国才五点多、六点，爷爷奶奶还没有起床。

**B:** keep the Chinese and change the English to match it (but then the passage is factually wrong).

ANSWER:

---

## Part 3 · Fixes I will apply

Object only if you disagree; blank = apply.

### F1 · Six blockers

- B1U3: 卡片 个 → 张 in seven items, including the reorder piece.
- B2U1: 十分 gloss → “very, quite”; add 十点十分 as the clock example.
- B2U4: 世界 pinyin tiānxià → shìjiè.
- B3U8: 反过来 gloss → “the other way round”; add 倒过来 as the must-know item; fix the question and exercise 11.
- B4U4: true/false key 王老师写了四个朝代的名称 → ✓ (or change the stem to five).
- B4U5: 这家书店在招聘＿＿店员 → 这家书店在招＿＿店员 (answer 聘).

### F2 · Pinyin transcription

Regenerate B1U5, B1U7, B2U6, B2U8 (two lines), B3U2 from the characters. Add a validate check that the pinyin line contains the same number of syllables as the character line and that every pinyin string is generated from the characters, not hand-typed.

### F3 · Key/stem cold-solve

Fix B1U3 我喜欢＿＿色, B1U8 今年是＿＿年, B2U2 听, B2U5 rubric, B4U4 朝代, B4U5 招聘. Then cold-solve every item in all four books: answer from the stem alone, compare with the key, and flag any item with no answer or two answers.

### F4 · Measure words and collocations

卡片 张; 一个电脑/电视 → 一台; 十分; 反过来/倒过来; 做过工 → 打过工; 去及格 → 去考试/及格; 说明明 → 让明明; 一个星期六上午 → 每个星期六上午; 最要的 → 最想要的; 好过 → 好办; 不知道没有什么 → 不知道没关系; 大声的 → 很响的声音; 大年第一天 → 大年初一.

### F5 · Duplicated clauses

Delete B3U4 南方有的地方，说的话很不一样; B3U7 可是它还在 (second); B4U5 但是女性不能应考 (inside the dashes).

### F6 · English/Chinese parity

After your D6/D14/D15 answers: rewrite B2U1 time zone, B2U4/B4U4 个头 (tall/short, not old/young), B3U7 bins, B4U8 气口. Add a bilingual read-aloud check: read the Chinese, then the English, and flag any sentence the English does not say.

### F7 · The 59 minors

Batch by category: pinyin (3), idiom (18), exercise (7), grammar (8), translation (6), fact (9), consistency (6), level (2). Most are one-line edits. The full list is in CFCS_QA_R5_findings.json; the content report has a table per book.

### F8 · R3 close-out and checks

Apply P2(a), P3, P4. Add the seven checks in CFCS_QA_R5_Structure_Audit.md section 4.4: policy-locator, choose one-use, answer_note, pinyin spelling, family-task, review-scope, vocabulary-duplicate.

---

## Part 4 · Confirmations (checked, judged sound)

1. **Character progression:** core/ext 7/3, 9/4, 11/5, 13/6; recognise 8; W taught once; no W→R; R-before-W; all taught characters appear in their unit.
2. **Architecture:** 4 books × 8 units × 12 blocks in fixed order; every unit has 12 exercises, 10 home tasks, 5 days per track.
3. **Contents and appendix:** unit titles, anchors, recite titles, text titles, reading titles, core/extension lists and appendix totals all match in 32/32 units.
4. **Cast:** 明明 9→10, 小红 10, born Beijing, weaker Chinese than 小红, family of seven; 王老师 female. Confirmed by LEDGER-0308 and re-checked.
5. **Poem repeats:** 元日 (B1U8→B3U8) and 回乡偶书 (B3U4→B4U6) are deliberate re-encounters, confirmed by LEDGER-0308. Do not change.
6. **B4 radical removal:** extension.radical_corner removed from B4 by LEDGER-0306; appendix empty is correct. The defect is the stale convention and the residual review/homework tasks, not the removal.
7. **Recycling:** prior-W characters in text exceed the minimum in every unit except B1U1 (no prior W exists).
8. **Coverage:** all 32 units were read in full by four reviewers; 6 blockers and 12 majors were re-checked by the lead against the source JSON.

---

## Part 5 · Already settled — no answer needed

1. **元日 and 回乡偶书 repeats** are deliberate (LEDGER-0308). Not reopened.
2. **B4 radical_corner removal** is deliberate (LEDGER-0306). Not reopened.
3. **B4 find_radical replacement** with core-vocabulary choose items is deliberate (LEDGER-0305). Not reopened.
4. **南京 “not in the south”** was withdrawn as not defensible; no change.
5. **十分** was ruled in LEDGER-0069, but the applied fix is still wrong (“ten past (the hour)”). This is a re-fix, not a new ruling; it is in F1.

---

*End of questionnaire. The structure audit is CFCS_QA_R5_Structure_Audit.md; the content review is CFCS_QA_R5_Content_Findings.md; the machine-readable list is CFCS_QA_R5_findings.json.*
