# Run 4 · Book 4 · independent exercise-design and pedagogy review

Reviewer: independent subagent (Claude Opus 5.5, `claude-opus-5-5`), did not write Book 4. Contracts: `CFCS_Exercise_Design_Reviewer.md` (ED3 and ED4 retired in run 4; ED13 active), `CFCS_Pedagogy_Reviewer.md` (D11, D13, D14). VCE reference: `vcaa/vce_chinese_sl.json`, `vcaa/vce_sl_task_forms.md`; VC2 descriptions and elaborations from `vcaa/vc2_chinese_f10.json`, `vc2_elaborations.json`. Read: `content_b4.json` and `vcaa/units/b4u01–08.json` in `/home/user/run4/work_b4/textbooks`, the author report, John's observations and wording rulings. Nothing was edited.

Findings with exact current and wanted text: `design_b4.jsonl` (55 rows: **9 A, 32 B, 14 C**).

## 1. Checks

| Check (in work_b4) | Result |
|---|---|
| `exercise_check.py --book 4` | 0 fail, 0 advisory |
| `vcaa_check.py 4` | 0 fail, 0 advisory |
| `pedagogy_check.py` | 0 locations (12 waived earlier) |
| `cfcs_ladder_check.py` | 1 FAIL: B4 items per unit = 16 (12 in every unit); open share 49%, PASS |

The machine checks are clean; every A below is something they cannot see (meaning-level repeats, key order on the printed page, English printed beside the Chinese, wrong keys). The author's open point 1 (listening `questions_en` not rendered) is already fixed in this workspace's `design/render_design.py` (line 1731, "run 4: listening questions answered in English print in English").

## 2. Verdict

**Exercise design: BLOCK** (9 E-A open). **Pedagogy (D11, D13, D14): one P-B**, U4 item 12 offering 侨乡 (侨 is taught in U6); otherwise clean, so PASS once that is changed (PASS_WITH_WAIVERS if John waives it). New texts (newspaper report, notices, leaflet, advertisement, reader's letter, review, scripts) each read as one clear form with a clear writer and reader (D11 clean).

This is a real upgrade, not a relabelled template. Every unit now ends in a recognisable VCE Units 1–2 task (3-minute conversation, two-text interpretive answers in English and Chinese, persuasive email reply to a notice, informative leaflet, formal interview, reflective article from three texts, magazine review, 3-minute cultural talk), each writing task names context, audience, purpose, text type and length, and the interpretive load climbs from one text (U1) to two (U2) to three (U6). Strong items a VCE teacher would keep as they are: U1 item 1 (plan-change message), U2 item 7 (one fact, three readers), U3 items 6, 11, 12 (notice with a rhetorical question → fix the weak reply → write the reply), U4 item 7 (leaflet → invitation without copying), U5 items 2 and 11 (三点一刻 and 二楼 = first floor; role card), U6 items 7, 11, 12, U7 item 7 (two translations of 静夜思).

## 3. Blocking findings (A)

1. **Answer keys printed on the page (4 items).** The renderer prints `choose` options and the fill-in word list in stored order. U2 item 3 and U8 item 2 store the seven paragraph labels in answer order; U4 item 4 and U6 item 5 list the words in answer order with "each used once". Fix: reorder (exact lists in the jsonl). U8 item 2 is also the same item as U2 item 3 and below Unit 8 level; replace it with a speech-device item.
2. **U5 item 8** asks for English answers about 科举, 状元, 十年寒窗 and 高考 vs ATAR; the culture box prints `body_en`, which answers every question word for word. The mediation claim (MZ, VCE U1 AOS1 KS8) is not met. Give the item its own Chinese-only text.
3. **Wrong or contradictory keys.** U3 item 3: 你最好先听我说完 is keyed 比较客气; it is admonishing. U7 item 3 keys 床前一片白，他以为是霜 as 描写 only, while U7 item 6 keys the same line 比喻（也是描写）.
4. **Repeats of 课文 questions** (ED11 by meaning): U1 item 3 Q2 (小红的理想是什么) = after_tasks Q3 (小红的梦想是什么); U7 item 2 Q1–Q2 = after_tasks Q2–Q3.

## 4. Unit by unit (a teacher planning lessons)

- **U1 我的未来.** Good build to the 3-minute conversation (functions 4 → question forms 5 → pair 6 → interview with checking 8 → repair 9 → conversation 11 → self-review 12). Weak points: item 5's question forms are Book 1–2 level (吗, A不A, 呢); item 6 tells students to use item 5's forms but prints questions in other forms; item 4 has two defensible labels for two lines; "my goal / my plan" is written five times (after_tasks Q5, item 10, extension, take-home days 4–5).
- **U2 媒体和流行文化.** The strongest interpretive unit: radio (Chinese answers) → precision English (item 4) → report → general/specific → three readers → two-text English answers → family message without copying. Fix item 6's labels (advice vs fact is not general vs specific; 快的不一定是真的 is neither), item 3's key order, and give item 5 one inference question.
- **U3 社会议题.** The best-built unit: politeness and face (3–4), signs (5), the notice with a rhetorical question (6), chaired discussion (7) → report (8) → minutes (9) → fix the weak reply (11) → email (12). Fix item 3's key; item 1 overlaps after_tasks Q2.
- **U4 历史和文化.** Good VCE material (audio guide with numbers, full-form characters, leaflet → invitation, two-audience terms, leaflet with dictionary self-correction). Item 1 (true/false) and items 4–5 (以前/了/过, 不但……而且) are too low for Book 4 (LEDGER-0182); 秦朝统一了钱 should be 货币. "Where is it from, how old is it" is asked four times (item 9, activity, take-home days 4 and 5). Item 12 offers 侨乡 (侨 is taught in U6) and has a 150-character instruction.
- **U5 学习和工作.** Formal register well staged (voicemail → manager's voicemail → polite rewrite → 适合/合适/可以/能 → accept/decline → résumé → interview practice → interview → email). Item 8 is answerable from the English culture text (A). Item 3's word list claims words that are not in the sources (工人, 应聘) and its component hints mislead (耳 in 聘/职, 马 in 验). Item 5 repeats U3's "make it polite" at the same level. Item 6 stems 3–4 accept 可以 and 能.
- **U6 跨文化身份.** Item 7 (essay + story + reader's letter, English answers, evaluate) and items 11–12 (plan with sources → 250–300-character article) are VCE Unit 2 AoS2 work done properly. 华人/华侨/华裔 is defined four times and item 2's English column is the key to item 1; item 4's KS8 code is not met; the name questions repeat between items 8–9 and take-home days 3 and 5.
- **U7 文学和艺术.** Item 4 (说 → 让人看得见, the 人山人海 elaboration) and item 7 (two translations) are excellent. Item 2 repeats 课文 questions; item 3 uses the text's own labelled examples, so it is look-up; keys clash with item 6; item 1's production code (KS8) is on a listening item; the class item 5 rehearses Unit 1's poem while 论诗 is practised only at home. The model review (174 characters) is shorter than the 200–250 the task sets.
- **U8 演讲和表达.** Items 5–12 build cleanly to the 3-minute talk with questions and a criteria-based peer evaluation. Item 2 is U2 item 3 again with the key in order (A). 根据我奶奶说的 is not standard; take-home day 3 repeats item 8.

## 5. Across the book

- **Climb.** Writing length climbs (80–100 → 150–200 → 200–250 → 250–300, with planned dips in U5 and U8 where the culminating task is spoken); interpretive load climbs (1 → 2 → 3 texts); speaking climbs to two 3–4-minute tasks. **Listening does not climb**: scripts are 169, 199, 181, 201, 139, 174, 68, 139 characters, and all eight are monologues, while VCE 1A is a dialogue and 2A pairs a 310-character article with a podcast. **Grammar does not climb**: the controlled items stay at Book 2–3 level because the Band 4 registry has only four patterns (John to rule).
- **Gaps against the VCE study design and exam.** No item teaches the five writing styles that every Section 3 prompt sets; no journal entry (set four times in 2023–2025) or blog; no homophone or character self-check (名字/名子), though the 2023 and 2025 reports name it; no map-plus-dialogue directions task (a Unit 1 AoS2 suggested task).
- **Template residue.** Four shapes recur: the "guess from parts, match to English" item at position 2–3 in five units (with listening first this echoes Book 1's opening, which John named); "explain terms to an English and a Chinese listener" in U4, U6, U8; "survey or interview, then report to the class" in U2, U3, U6; the take-home listen-speak week HA–HR–HS–HQ–HP in five units. Every unit also keeps a literal 课文 comprehension item beside five 课文 after_tasks.
- **New characters for application.** Met: no copying, no 看拼音写汉字, no character drills; component work is a guess-then-check step (backed by VC2LC10U02 "Hanzi form and function … to predict meaning" and U03 e5). Where the hint does not actually help (U5, U6), it should go.
- **Registers.** Right throughout: informal to cousin and classmates, 您 and 请问 to the manager and parents, 各位 and 请 in notices, polite persuasive to the student council.
- **Instructions.** Item 12 prompts in U3, U4, U6, U7 run to 120–150 characters, against John's "just give short instructions" ruling; move the checklists into the scaffold lines.
- **Page.** A Book 4 `write_paragraph` gets about 115 boxes (6 rows at about 19 a row) unless the planner adds rows; four tasks ask for 150–300 characters. Layout lane to check on the render, or add 写在本子上.

## 6. Records (exercise_map) against the items

The codes mostly describe what the items do, and the elaboration links are often exact (U6 item 6 = U03 e4, the 的 relative clause; U7 item 4 = U03 e6, 人很多 vs 人山人海; U3 item 6 = U2 AoS1 KK4, rhetorical questions). Claims not met: U2 item 11 (U1 AoS2 KS4, no expression question), U5 item 8 (KS8, answerable from English), U6 item 4 (U1 AoS1 KS8, regional synonyms all have one English word), U7 item 1 (U2 AoS3 KS8, a production skill on a listening item). Weak but defensible: U1 item 10 and U7 item 10 (U1 AoS3 KS1 drafting/dictionary strategies; neither asks for a draft).

## 7. Item count: 12 against the ladder's 16 (J3)

Do not pad to 16. John's J3 note was "more exercises as needed, not B1's content", and adding four items to every unit would bring back the template he rejected. The units do have real gaps, though. These additions (about 6–8 in the book, some replacing weak items) would genuinely help:

| Unit | Add or replace | Why |
|---|---|---|
| U3 | style sorting before item 12: four short paragraphs on 校门口的垃圾 in four styles; label, underline the signals, turn the informative one persuasive | VCE Section 3 sets a style in every prompt; nothing teaches styles |
| U4 | dialogue + map → directions note to a visiting student (replaces or follows item 10, draw-and-label) | Unit 1 AoS2 suggested task; adds a dialogue listening |
| U5 | journal entry after the first Saturday shift (100–120 characters: date, weather, feelings); replace the voicemail (item 2) with a two-speaker call | journal entry is the most-set exam text type; 1A is a dialogue |
| U6 | homophone and character self-check on the item 12 draft (名字/名子, 在/再, 的/得/地) | named in the 2023 and 2025 examiners' reports |
| U7 | compare two short reviews of one work, with evidence from both (English answers) | 2A final-question form; evaluative style |
| U8 | evaluative report to the principal on the contest (replaces or follows item 12) | VCE Section 3 evaluative letter or report |

U1 and U2 need no additions. Recommend John restates J3 for run 4 as "at least 12, more where an outcome needs it", and the ladder check is changed to match.
