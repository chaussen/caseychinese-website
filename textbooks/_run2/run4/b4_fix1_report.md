# Run 4 · Book 4 · fix round 1 report

Fix session for Book 4. Workspace `/home/user/run4/work_b4/textbooks/` (changed: `content_b4.json`, `vcaa/units/b4u01–08.json`, `support_pinyin.json` regenerated). All new strings are in the build modules `/home/user/run4/b4tools/units/u1.py … u8.py`, `recmap.py` (exercise_map) and `records.py` (`fix1()` keeps each culminating record true); rebuild with `/home/user/run4/fix1_scripts/rebuild_fix1.sh`. Pre-fix snapshot: `/home/user/run4/fix1_snap/` (content, records, author's tools). Changed strings: `/home/user/run4/out_b4/changed_fix1.jsonl` (998 rows; renumbered items in U4 and U7 show as whole-item diffs).

## For John

1. **Acknowledgement of Country** (brief point 7): the language reviewer's form is in. B4U4 item 13 (Chinatown leaflet): 我们向这片土地的传统主人——库林民族（Kulin Nation）的 Wurundjeri Woi-wurrung 人和 Bunurong 人致敬，也向他们过去和现在的长者致敬。 B4U8 item 6 (talk at school in Casey): 我们向这片土地的传统主人——Bunurong 人致敬，也向他们过去和现在的长者致敬。 Please confirm.
2. **华侨** (your ruling LEDGER-0191) is now applied everywhere, including one 课文 sentence: B4U6 text paragraph 3 now reads “华侨”是长期住在外国的中国人，不管国籍变没变；来读几年书就回去的留学生，不算华侨。 (was …国籍还是中国的人). Also item 1's key, vocabulary row, card compound and card English. Please confirm the text change.
3. **Item count**: 12, 12, 13, 13, 13, 13, 13, 13 (102). Six VCE-needed items added (below); nothing padded. Your older target of 16 is reported by the ladder, not reached. The design reviewer asks you to restate J3 as "at least 12, more where an outcome needs it".
4. **Band 4 grammar registry** (design C, D55) still holds only four patterns; adding 即使……也, 无论……都, 尽管……还是, 对……来说, 随着 would let U5–U8 controlled items climb further. Your call.

## Added items (fix brief point 3)

| Unit · item | Kind · purpose | What it adds |
|---|---|---|
| B4U3 item 12 | read_answer · UR (L) | Four short paragraphs on 校门口的垃圾 in four writing styles (说明的, 个人的, 说服的, 评价的): label, find the persuasive signals, turn the informative one persuasive. The email (now item 13) is written in the persuasive style. |
| B4U4 item 10 | listen_answer · UL (L) | Two-speaker phone call: directions from Melbourne Central to the Chinatown museum (VCE U1 AoS2 map-and-directions task, VC2LC10U02/e4), answered in Chinese, ending in a short text message. |
| B4U5 item 13 | write_paragraph · WT (L) | Journal entry after the first Saturday shift (100–120 characters; date, weather, events, feelings). |
| B4U6 item 13 | write_sentence · FC (L) | Homophone and character self-check (名字/名子, 在/再, 的/得/地, 们/门) on six sentences, then on the student's own article. |
| B4U7 item 11 | read_answer · MZ | Two short reviews of 月亮代表我的心 compared in English: opinions, evidence, which convinces and why. |
| B4U8 item 13 | write_paragraph · WT (L) | Evaluative report to the principal on the contest (120–150 characters, formal). |
| Replacements | | B4U5 item 2 is a two-speaker call (time changes twice); B4U6 item 3 a two-speaker radio interview; B4U4 item 1, B4U5 item 3, B4U6 items 2 and 10, B4U8 items 2 and 7 rebuilt (see table). |

## Repeated moves removed (fix brief point 4)

- Two-audience term explanations: only B4U4 item 8 keeps the form. B4U6 item 10 is one term explained for magazine readers (said to a partner, then written into the article); B4U8 item 7 explains a term to younger listeners in Chinese.
- Character work climbs and ends unaided inside real reading: U1 guess-first match after the 课文 → U2 迷/播 families → U3 讠 inside a notice question → U4 full-form characters on signs → U5 dictionary sense-checking (no gloss list) → U6 unaided guess, then dictionary check, no hints → U7 components found by the student inside a reading question → U8 an unseen character (吐 in 吐字清楚) predicted inside the real notice. B4U2 item 11 Q5 (流传) gives the culminating task AS10 evidence.
- Paragraph-label box only in U2; U8 has a speech-device item. True/false gone from the book. ED13: no two units share a kind sequence.
- Answer keys off the page: U2 item 3 labels shuffled with a spare; U4 item 4 and U6 item 5 word lists shuffled; U1 item 4 labels shuffled; U5 item 8 no longer answerable from the culture box English.

## Every A and B finding

L = language (`lang_b4.jsonl` row), D = design (`design_b4.jsonl` row), K = curriculum (`curriculum_b4.jsonl` row); numbers are row order in each file. Item numbers are as they now stand.

| ID | Reviewer | Sev | Locator | Disposition |
|---|---|---|---|---|
| L1 | Language | A | B4U3 exercises item 3 stem_zh[3] + answer[3] + answer_note.zh/en | fixed: stem 3 能不能请你先听我说完？ (比较客气); note rewritten. With K1/D6 (see conflict 1): stem 6 你必须多想一想, 你最好/你应该 placed in between in the note; stems reordered. |
| L2 | Language | A | B4U5 exercises item 3 answer_note.zh/en | fixed by removal: the gloss match is replaced by dictionary sense-checking (D23); the wrong 職/驗 etymologies are gone; the one documented hint (薪 = firewood) is now a question to check in the dictionary. |
| L3 | Language | A | B4U4 exercises item 5 stem_zh[3] + answer[3] | fixed: 秦朝统一了货币 (stem and answer); note glosses 货币. |
| L4 | Language | B | B4U4 exercises item 12 answer[0]; B4U8 exercises item 6 answer[3] | fixed with the language reviewer’s form (brief point 7): U4 item 13 names Wurundjeri Woi-wurrung and Bunurong of the Kulin Nation and Elders; U8 item 6 names Bunurong (school in Casey). Flagged for John. |
| L5 | Language | B | B4U4 exercises item 8 answer[1]; item 12 answer[0] | fixed: U4 item 8 answer and item 13 answer use the corrected 金山 → 新金山/旧金山 order. |
| L6 | Language | B | B4U4 exercises item 3 script_zh[1] | fixed: 维多利亚发现了金矿. |
| L7 | Language | B | B4U5 exercises item 8 questions_en[2] answer[2] | fixed: item 8 rebuilt on its own news report (no ATAR question); culture body_zh/en corrected (a whole year of Year 12 work). |
| L8 | Language | B | B4U7 exercises item 12 answer[0] | fixed: 快一千年以前写的…一点儿也不过时 (now item 13). |
| L9 | Language | B | B4U7 exercises item 8 answer[1] | fixed: model quotes 我爱你有多深 and the image answer (now item 9). |
| L10 | Language | B | B4U6 exercises item 7 passages[0].zh[1] (also extension reading paragraphs_zh[4]) | fixed: 家里同一辈的哥哥姐姐都有 in item 7 passage and extension paragraph 5 (家里 rather than 我们家 keeps the extension inside its 418-character limit). |
| L11 | Language | B | B4U6 exercises item 2 pairs[0].right; item 1 answer[1] | fixed per John’s ruling LEDGER-0191: item 2 no longer glosses 华侨; item 1 answer, 课文 paragraph 3, vocabulary row, card compound and card en say a Chinese person settled abroad whatever the citizenship. Text change flagged for John. |
| L12 | Language | B | B4U6 exercises item 12 answer[0] | fixed: 爷爷说…希望孩子…. |
| L13 | Language | B | B4U6 activity minimum.zh/en + say_model | fixed: minimum and say_model per the reviewer (say_model pinyin added). |
| L14 | Language | B | B4U8 exercises item 12 stem_zh[4] + answer[0] | fixed: stem ……做得不错 and model 小红做得不错. |
| L15 | Language | B | B4U7 exercises item 6 answer[1] vs item 3 answer[1] | fixed: item 7 (was 6) keys 描写 (比喻 accepted); item 3 now uses new lines, so no clash. |
| L16 | Language | B | B4U1 exercises item 6 prompt_zh + questions_zh | fixed: questions use the reviewer’s wording; with D10/D11 students recast them in item 5’s new forms (conflict 7). |
| L17 | Language | B | B4U1 exercises item 4 options[1] + answer[1] + answer_note | fixed: label 边想边说 with the reviewer’s note; markability per D12 (conflict 6). |
| L18 | Language | B | B4U2 exercises item 3 options; B4U8 exercises item 2 options | fixed: U2 labels are the reviewer’s function labels, printed shuffled with one spare; U8 item 2 replaced (D2). |
| L19 | Language | B | B4U2 exercises item 6 stem_zh[3] + answer[3] | fixed differently: labels are 概括的说法 · 具体的事实 (general vs specific, VCE U1 AoS2 KS2), so 快的不一定是真的 is correctly 概括 (conflict 2). |
| L20 | Language | B | B4U2 exercises item 10 prompt_zh + answer_note | fixed: no closed book for the reader; 地名 in prompt and note. |
| L21 | Language | B | B4U2 exercises item 9 answer[0] | fixed: reviewer’s model. |
| L22 | Language | B | B4U2 take_home tracks[1].days[0..1].task_zh | fixed: 开始记…今天先记第一天 / 记第二天 / day 3 adds the third diary day. |
| L23 | Language | B | B4U5 exercises item 3 prompt_zh/en + pairs | fixed by replacement (D23): no word list claims a source any more. |
| L24 | Language | B | B4U5 exercises item 6 stem_zh[2],[5] + answer_note | fixed: stems 3–4 accept 可以 and 能 (key and note); stem 6 made unambiguous as 很＿＿ (one blank per key; conflict 11). |
| L25 | Language | B | B4U7 exercises item 3 stem_zh[2],[3] | fixed by replacement: item 3 uses six new lines (D30). |
| L26 | Language | B | B4U7 exercises item 10 answer[0] | fixed: four-line poem model (now item 6); prompt names audience and length (K10). |
| L27 | Language | B | B4U6 exercises item 12 answer[0]; B4U7 exercises item 12 answer[0]; B4U2 exercises item 12 | fixed: U2 item 12 model 82 Han characters, U6 item 12 276, U7 item 13 207. |
| L28 | Language | B | B4U4 exercises item 4 stem_zh[4],[6] | fixed: item 4 rebuilt (发现的时候…埋了两千多年; no 现在 + 建起了 line); prompt covers both stories. |
| L29 | Language | B | B4U4 exercises item 1 stem_zh[0], stem_zh[5] | fixed by replacement: true/false item replaced (D19). |
| L30 | Language | B | B4U2 exercises item 5 passages[0].zh[1..4] | fixed in report register (本报讯, 广为流传, 记者了解到, 最早在社交媒体上, 电脑公司, 本报提醒读者); 被转发/被人拿去 written 转发量就超过了三万次 / 有人拿去用了 because 被 first appears in a 课文 in U4 (ladder check; conflict 8). Item 5 and 11 answers adjusted. |
| L31 | Language | B | B4U2 exercises item 1 script_zh[1..4] | fixed: 免费, 主办方, 对方, 学生会提醒大家; the doubled 还/再 removed (…会再播出一次, keeping must-know 播出; conflict 9). Keys updated. |
| L32 | Language | B | B4U3 exercises item 6 passages[0].zh[3..4] | fixed: 请各班讨论以后, 请于…前. |
| L33 | Language | B | B4U4 exercises item 6 passages[0].zh[2],[4],[7] | fixed: 至, 周一闭馆, 来淘金时带来的东西, 请勿…触摸, 请勿使用闪光灯; keys updated. |
| L34 | Language | B | B4U6 exercises item 7 passages[1].zh[0] | fixed: 编辑：您好！ |
| L35 | Language | B | B4U1 exercises item 10 answer[0]; B4U4 item 8 prompt_zh; B4U6 item 10 prompt_zh; B4U8 item | fixed: U1 跟王老师说; U4 向…解释; U6 and U8 prompts rewritten (K6) without 给…说. |
| L36 | Language | B | B4U8 exercises item 4 answer[0],[1] | fixed: 根据奶奶的回忆 / 根据一本书上的介绍; note adds 据……说. |
| L37 | Language | B | B4U8 exercises item 6 answer[1] | fixed. |
| L38 | Language | B | B4U3 exercises item 4 answer[0] | fixed: 就. |
| L39 | Language | B | B4U3 exercises item 11 answer[1] | fixed (reviewer’s wording). |
| L40 | Language | B | B4U5 exercises item 9 answer[0] | fixed: 帮忙; 能很快查到一本书放在哪儿 (trimmed to 79 characters for the 60–80 task). |
| L41 | Language | B | B4U5 exercises item 10 answer[2],[3] | fixed: 办了一份班里的小报; 问知道的同事. |
| L42 | Language | B | B4U6 exercises item 3 script_zh[3] + questions_zh[2] | fixed: script now a two-speaker interview using the reviewer’s line (同一种语言…这些不同的地方); Q3 and answer updated; take-home 一种语言. |
| L43 | Language | B | B4U4 take_home tracks[1].days[4].task_zh | fixed: 记下第四天你问的三个问题和听到的回答 (家里人 dropped because r5_check P8 reads 问家里人 as a Chinese-answer demand; conflict 13). |
| D1 | Design | A | B4U2 exercises item 3 options | fixed (with L18). |
| D2 | Design | A | B4U8 exercises item 2 | fixed: speech-device read_answer (devices: preview, parallel openings, the speaker’s feeling, return to the opening, a memorable line); stems avoid after_tasks 0 and 2 (conflict 4). |
| D3 | Design | A | B4U4 exercises item 4 prompt_zh | fixed: list 后来 · 了 · 直到 · 当时 · 过 · 已经 · 自从 (answer order 过 了 当时 直到 已经 后来 自从). |
| D4 | Design | A | B4U6 exercises item 5 prompt_zh | fixed: 既然 · 我同意 · 也 · 有人认为 · 就 · 也有人觉得 · 既. |
| D5 | Design | A | B4U5 exercises item 8 | fixed (with L7): Chinese-only news report 高考这一天; questions need the report. |
| D6 | Design | A | B4U3 exercises item 3 stem_zh[3] / answer[3] | fixed (with L1/K1). |
| D7 | Design | A | B4U7 exercises item 3 answer[1] vs item 6 answer[1] | fixed (with L15/K9). |
| D8 | Design | A | B4U1 exercises item 3 questions_zh[1] | fixed: Q2 小红为什么想当老师？她给自己定了一个什么小目标？ (also lang C9). |
| D9 | Design | A | B4U7 exercises item 2 questions_zh[0], [1] | fixed: Q1–Q2 replaced with the reviewer’s questions; Q4 no longer prints the parts. |
| D10 | Design | B | B4U1 exercises item 5 | fixed: 还是, 是不是, 对吧, 难道, 我想知道. |
| D11 | Design | B | B4U1 exercises item 6 prompt_zh | fixed: recast instruction (with L16). |
| D12 | Design | B | B4U1 exercises item 4 stem_zh[1], [5] | fixed (with L17). |
| D13 | Design | B | B4U1 extension writing_task | fixed: extension writing is a reply to the cousin’s message. |
| D14 | Design | B | B4U2 exercises item 6 | fixed (with L19). |
| D15 | Design | B | B4U2 exercises item 5 questions_zh | fixed: item 5 has an inference question (谁做得不对) and a judgement question. |
| D16 | Design | B | B4U4 exercises item 6 questions_zh | fixed: Q1 asks whether a Monday visit works and why. |
| D17 | Design | B | B4U2 exercises item 11 (record b4u02 exercise_map) | fixed: KS4 dropped from item 11; item 11 instead gains Q5 (AS10). |
| D18 | Design | B | B4U3 exercises item 1 questions_zh[0], [1] | fixed: after_tasks[1] replaced with 王老师为什么又写了一个更大的议题？ |
| D19 | Design | B | B4U4 exercises item 1 | fixed: read_answer with the reviewer’s three questions (conflict 3). |
| D20 | Design | B | B4U4 exercises items 4–5 | fixed: item 4 uses 当时, 直到……才, 自从……以后; item 5 stems give a real progression and 货币. 不但……而且 itself stays (it is the only Band 4 registry pattern for this unit; registry is John’s call, D55). |
| D21 | Design | B | B4U4 exercises item 9; activity; take_home listen_speak day 4; read_write day 5 | fixed: item 9 asks new questions; take-home LS day 4 reuses them by name, RW day 5 records them, LS day 5 presents them. |
| D22 | Design | B | B4U4 exercises item 12 prompt_zh | fixed: 侨乡 removed (丝绸之路); short prompt + checklist. |
| D23 | Design | B | B4U5 exercises item 3 | fixed: dictionary sense-checking (要求, 找钱, 方面, 认真, 薪水). |
| D24 | Design | B | B4U5 exercises item 5 | fixed: text-message lines into email lines (贵店, 麻烦您, 方便, 请问, 非常感谢). |
| D25 | Design | B | B4U5 exercises item 6 stem_zh[2], [3] | fixed (with L24). |
| D26 | Design | B | B4U6 exercises items 1, 2, 10; text after_tasks[2] | partly fixed, rest answered: item 2 and item 10 no longer define 华侨/华裔. Answered: after_tasks[2] asks the difference and item 1 Q2 asks for an example of each, which applies the definition rather than repeating it. |
| D27 | Design | B | B4U6 exercises item 4 (record b4u06 exercise_map) | fixed: KS8 dropped; stems in mixed order. |
| D28 | Design | B | B4U6 exercises items 8–9; take_home listen_speak days 3, 5 | fixed: LS day 3 is now regional words (own sentences), day 4 uses item 8’s questions by name, day 5 adds how the two views of names differ. |
| D29 | Design | B | B4U7 exercises item 1 (record b4u07 exercise_map) | fixed: item 1 codes VC2LC10U01/e9 and VCE U1 AOS2 KS1. |
| D30 | Design | B | B4U7 exercises item 3 | fixed: six new lines (reviewer’s list). |
| D31 | Design | B | B4U8 exercises item 4 stem_zh[0] / answer[0] | fixed with the language reviewer’s wording (根据奶奶的回忆; conflict 5). |
| D32 | Design | B | B4U8 take_home read_write day 3 | fixed: 把第8题的提纲改成一张演讲小卡片：只留十个关键词，再标出要停的地方。 |
| D33 | Design | B | B4U4 extension writing_task vs B4U6 extension writing_task | fixed: U4 extension writing is now a journal entry about a festival day. |
| D34 | Design | B | B4 book: listening items | fixed in part, rest answered: dialogues added in U4 item 10 (175), U5 item 2 (206) and U6 item 3 (211 Han characters, two speakers each); U5 and U6 replace monologues. Answered: U7 (a poem and a lyric) and U8 (a storyteller’s cliff-hanger) are short by design; U6 stays near 210 so the unit’s listening fits a lesson. |
| D35 | Design | B | B4 book: writing styles and text types | fixed: style sorting (B4U3 item 12), journal entry (B4U5 item 13), homophone and character self-check (B4U6 item 13). Answered: no blog; the curriculum reviewer leaves blog and biography to Books 2–3. |
| D36 | Design | B | B4 book: template residue | fixed: (2) two-audience mediation only in U4; (4) take-home listen-speak week varied in U5 (HA HR HD HQ HP) and U8 (HR HS HS HQ HP); (1) gloss match replaced in U5 and U6, kept in U2 and U4 as the reviewer advised, and in U1 kept as the first, most supported step of the guess-then-check thread, now after the 课文 and guess-first, so the unit no longer opens listen → match. Answered (3): survey/interview → report stays in U2, U3, U6 because the three reports do different work (a data contrast with 虽然……但是; a chair reporting a group decision; a consent-based third-person introduction). |
| D37 | Design | B | B4 book: 课文 comprehension | fixed where they overlapped: U1 item 2 Q2, U3 after_tasks[1], U4 item 1, U7 item 2, U8 item 2. U6 item 1 already asks about structure (answered under D26). |
| D38 | Design | B | B4U3/U4/U6/U7 exercises item 12 prompt_zh | fixed: U3 item 13, U4 item 13, U6 item 12, U7 item 13 prompts are short; requirements are checklist lines in stem_zh. |
| D39 | Design | B | B4 exercises write_paragraph (render_design.py ex_body) | fixed: 写在本子上 / Write it in your exercise book on every task over about 115 characters (U3 13, U4 13, U5 13, U6 12, U7 13, U8 13). |
| D40 | Design | B | B4U2 item 12; B4U6 item 12; B4U7 item 12 answer | fixed (with L27). |
| D41 | Design | B | B4 item count (ladder J3: 16; author 12) | fixed: six items added (U3 12 styles, U4 10 directions dialogue, U5 13 journal, U6 13 self-check, U7 11 two reviews, U8 13 report to the principal); U5 item 2 replaced by a dialogue. Counts 12,12,13,13,13,13,13,13 (102). J3 restatement and the ladder row are John’s call; the ladder now passes on ≥12 and reports his 16. |
| K1 | Curriculum | A | B4U3 item 3 · stem_zh[3], stem_zh[4], answer[3], answer[4], answer_note.en; record exercis | fixed (with L1/D6; conflict 1). Record n3 unchanged (C02/e2 now met). |
| K2 | Curriculum | B | B4U1 item 2, B4U2 item 2, B4U4 item 2, B4U5 item 3, B4U6 item 2 (match, purpose RC); B4U8  | fixed: thread now U1 guess-first match after reading → U2 word families → U3 讠 inside reading → U4 full-form characters → U5 dictionary sense-checking → U6 unaided guess then dictionary check, no gloss list or part hints → U7 components found by the student inside a reading question → U8 an unseen character (吐 in 吐字清楚) predicted unaided inside the real notice (item 5 Q4). |
| K3 | Curriculum | B | B4 records b4u02.json, b4u06.json · culminating_task.evidence_for 'AS10' | fixed: B4U2 item 11 Q5 asks students to predict 流传 from its characters and the sentence, with a credit note; the record’s culminating description and criteria say so. AS10 removed from b4u06 evidence_for, with an evidence_note. |
| K4 | Curriculum | B | B4 records b4u06.json, b4u08.json · culminating_task.evidence_for 'AS12'; B4U8 item 11 ste | fixed: B4U8 item 11 stem adds 最后说一说：学了中文以后，你对这个文化有什么新的看法？ and a sixth criterion; b4u08 culminating description and criteria updated. |
| K5 | Curriculum | B | B4U2 items 5, 6 and 11 (culminating Part 1) | fixed (with L30/D15): item 5 works on other parts of the report; item 6 no longer sorts item 11 Q4’s advice lines. |
| K6 | Curriculum | B | B4U4 item 8, B4U6 item 10, B4U8 item 7 (translate, purpose ME) | fixed: U4 item 8 kept as the one two-audience item; U6 item 10 explains one term for magazine readers (said, then written into the article); U8 item 7 explains a term to younger listeners in Chinese (conflict 14). |
| K7 | Curriculum | B | B4U2 item 3 and B4U8 item 2 (choose, purpose UT) | fixed (with D2). |
| K8 | Curriculum | B | B4U4 item 1 (true_false) · prompt_zh, prompt_en | fixed by D19’s read_answer (conflict 3). |
| K9 | Curriculum | B | B4U7 item 3 stem_zh[1], answer[1] and B4U7 item 6 answer[1] | fixed (with L15/D7). |
| K10 | Curriculum | B | B4U7 item 10 (write_paragraph, WT) · prompt_zh, prompt_en | fixed (reviewer’s prompt; now item 6). |
| K11 | Curriculum | B | Record b4u01.json · exercise_map n5, n8, n9 | fixed: b4u01 n5 C01/e2, n8 C01/e2, n9 U02/e5. |

## C findings taken

Language: C1 (tax paid by the ship's master; distance kept), C2, C3, C4 (date made weekday-proof: 十二月的第一个星期六), C5, C6, C7, C8, C9, C10, C11, C12, C13, C14 (下面画线 / 标出), C15, C16, C17 (prompt rewritten), C18, C19 (via D21, with LEDGER-0180's 已经用了六十多年了 in the model), C20, C21, C22 (moot: item replaced), C23 (rewritten as a day-3 speaking task), C24, C25, C26, C27, C28, C29, C30. Not taken: none.
Design: D42, D43, D44, D45, D46 (language reviewer's wording), D48, D49 (item 4 now fits the dialogue), D50 (moot), D51 (论诗 read in class, recited at home), D52, D53, D54. Not taken: D47 (the simplified forms are already in the answer note), D55 (John).
Curriculum: K12 (unmet elaborations dropped in b4u02 n9, b4u03 n10, b4u04 n8, b4u05 n6, b4u08 n1, n3; the B4U4 leaflet note now has the class find whose Country the walk is on), K13 (moot), K14 (n9 builds on B4U3 item 7; the imaginative piece moved before the review build-up), K15 (times added to the ask_answer items), K16 (language reviewer's form), K17 (assessed-version note in B4U3 item 13).

## Conflicts and choices

1. **B4U3 item 3** (lang A1 vs curriculum K1): the language reviewer keeps 你应该 as blunt; the curriculum reviewer says VC2LC10C02/e2 puts 你最好/你应该 on the softer side of 你一定要. Curriculum wins on what is taught: stem 6 is 你必须多想一想, and the note places 你最好/你应该 in between. Language wins on wording: stem 3 is 能不能请你先听我说完？
2. **B4U2 item 6** (lang B16 vs design D14 vs curriculum K5): the skill to assess is general vs specific meaning (VCE U1 AoS2 KS2; design and curriculum), so the labels are 概括的说法 · 具体的事实 (I chose 概括 over the design reviewer's 一般的说法, which can read as "the usual saying"; language reviewer to confirm). 快的不一定是真的 stays, correctly keyed 概括; the advice lines item 11 asks for are replaced (curriculum).
3. **B4U4 item 1** (design D19 vs curriculum K8): design's read_answer (full-sentence questions on inference and change of view) replaces true/false; it meets the curriculum reviewer's aim (precise answers, no Book 1 tick task) and the design reviewer's markability.
4. **B4U8 item 2** (design D2 vs curriculum K7): design's speech-device item; the curriculum reviewer's "find the words that tell listeners what is coming next" is its first question. Two of the design reviewer's devices (opening incident, 停一下) would repeat after_tasks 0 and 2 (ED11), so they were swapped for parallel openings and the speaker's feeling.
5. **B4U8 item 4** (design D31 vs lang B33): language wording (根据奶奶的回忆, 根据一本书上的介绍; 据……说 in the note).
6. **B4U1 item 4** (lang B14 vs design D12): language label 边想边说; design's stem changes for markability (然后呢 removed, 接着说 kept with its own line).
7. **B4U1 item 6** (lang B13 vs design D10/D11): item 5 now teaches Level 9–10 forms, so the printed questions take the language reviewer's clean wording and students recast them in item 5's forms.
8. **B4U2 report** (lang B27): 被转发 / 被人拿去用了 would fail the ladder rule that an exercise pattern must already be in a 课文 (被 first appears in B4U4). Written 两天内转发量就超过了三万次 / 没想到有人拿去用了, keeping the report register. Language reviewer to confirm.
9. **B4U2 item 1** (lang B28): 会再播出一次 rather than 会再播一次, because must-know 播出 must occur in the unit (pedagogy M10); the doubled 还/再 is gone.
10. **B4U5 item 6** (lang B21): ＿＿不＿＿ would give one key two blanks, which the renderer and governance check reject; stem 6 is 面试的时候穿这件衣服，很＿＿。 (合适), unambiguous.
11. **B4U4 item 9** (design D21 vs lang C19): design's questions; the language reviewer's LEDGER-0180 wording (已经用了六十多年了) is in the model answer.
12. **B4U4 take-home RW day 5** (lang B40): 问家里人 trips r5_check P8 (it reads as needing a family member's Chinese answer), so the line is 记下第四天你问的三个问题和听到的回答.
13. **B4U6 item 10** (curriculum K6 vs design D26/D36): the unit needs four 听说 items (ED6), so the item stays spoken first: say the explanation to a partner, then write it into the article. ABC for Grandma and 华裔 are dropped.
14. **B4U6 extension paragraph 5** (lang B10): 家里同一辈的哥哥姐姐 instead of 我们家同一辈的, so the extension reading stays inside its 418-character limit.
15. **Acknowledgement** (lang B1 vs design C / curriculum C): language reviewer's form, names in English; flagged for John.

## Beyond the findings

- B4U6 culture block repeated the two facts the language reviewer corrected in B4U4 (地里找到了金子; 旧金山 named as the earlier one). Corrected the same way (发现了金矿; California was 金山 first, so this became 新金山 and California 旧金山), zh and en.

## Records (fix brief point 6)

`vcaa/units/b4u01–08.json` rebuilt from the spine plus `recmap.py`: `exercise_map` one-to-one with the items as they now stand (102 entries), with codes, elaborations and `builds_on` updated for every moved, replaced or added item (K11, K12, D17, D27, D29 applied). `culminating_task` gains `exercise_items`; U2 and U8 descriptions and criteria now name the AS10 question and the AS12 reflection; U3 names the persuasive style; U4 replaces 侨乡; b4u06 drops AS10 with an `evidence_note`; `author_changes` and `text_changes_done` record this round.

## Checks (in `work_b4/textbooks`)

| Check | Result |
|---|---|
| `exercise_check.py --book 4` | 0 fail, 0 advisory |
| `vcaa_check.py 4` | 0 fail, 0 advisory |
| `validate_governance.py content_b4.json` | 0 errors, 0 warnings |
| `r5_check.py` | 0 failures |
| `cfcs_ladder_check.py` | FAIL count 0; B4 items per unit ≥ 12 PASS (12,12,13,13,13,13,13,13; J3 target 16 reported); open share 50% (51 of 102) PASS |
| `pedagogy_check.py` | 0 locations (12 waived earlier) |
| `r6_structure_check.py` | 0 failures, 0 notes |
| `pinyin_sync.py content_b4.json` | 1958 pairs, 0 changes, 0 drift |
| `build_backmatter.py content_b4.json` ×2 | second run changes nothing (same md5) |

Not machine-checked: activity say_model pinyin (U6, U7) is hand-written in the book's style (nàlǐ, guānxi, lìluo). The write_paragraph grid size on the page is still the layout lane's; long tasks now say 写在本子上.
