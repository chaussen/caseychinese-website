# Run 4 · Book 4 author report

Author for Book 4 (Levels 9–10, bridge to VCE Chinese Second Language Units 1–2). Workspace `/home/user/run4/work_b4/textbooks/`; changed files there: `content_b4.json`, `vcaa/units/b4u01.json … b4u08.json`, `support_pinyin.json` (regenerated for all four books; 105 readings added, 7 that only the old B4 strings used dropped). Build scripts (outside the workspace): `/home/user/run4/b4tools/` (`units/u1.py … u8.py` hold every new string; `rebuild.sh` rebuilds content, records, generated blocks and `changed.jsonl` from the original file in one go).

## What changed, book-wide

- **Exercises**: all 8 × 16 template items replaced by 8 × 12 items built from each unit's record. No two units share a kind sequence (ED13: 0). Every item has `n`, `kind`, `prompt_zh/en`, `purpose`, `skill`, `stream`, payload, `answer`; open items carry `answer_note`; listening items carry `script_zh`; stated sequences carry `follows` and name 第N题.
- **VCE forms on the page**: English-answer interpretive items (`questions_en`) in U1, U2, U3, U4, U5, U6, U7, U8; two- and three-text items with labelled `passages` (U1 item 7, U2 items 5/11, U6 item 7, U7 item 7); every writing task names context, audience, purpose, text type and length; every speaking task names audience and time. No VCAA/VCE code or curriculum wording on any student string (V1: 0; the culture question in U5 says "the Year 12 exams and ATAR here", not VCE).
- **New characters for application**: no copying, 看拼音写汉字 or fill-in drills on new words; no take-home day of 每个字写三遍; the "thirteen characters" I-can line is gone. Component work is one "guess, then check" step inside reading, and not in every unit: standalone in U1, U2, U4 (纟 + traditional forms on Chinatown signs), U5, U6; folded into a reading question in U3 (讠), U7 (扌, 日); absent in U8.
- **Take-home**: 16 weeks rebuilt from each `take_home_intent` (both tracks, 5 days, done without a Chinese-speaking adult, each day naming what to produce; English answers from family allowed where they are interviewed).
- **Activities**: rebuilt where the old one repeated an exercise (U3 校门口的新牌子, U5 这是什么工作？, U7 一个字，十个样子 (calligraphy), U8 说书接龙); U6 two steps reworded so no student must disclose family origins; U1, U2, U4 kept.
- **Speaking models**: all eight kept (each already models the unit's form and passes the 140-character floor).
- **I-can**: rebuilt for every unit as the learner's own 我会 lines (5–6 each, recite line kept).
- **Rulings applied**: 小红 is 15 in B4U5 (the only age statement in the unit, the old activity model's 十三岁, is gone; new strings say 十五岁). John's wording rulings followed (short instructions, no marking language on student pages, 哪个班-type idiom checks). Gender: no pronoun is guessed for hypothetical people (对方, 这个同学).
- **Stream L**: 3 items per unit (governance floor 3); open share 49% (ladder target 44%).

## Per unit: the new set

Format: n · kind · purpose · skill · stream · stage — what it is for — codes (elaborations). Full wording in `content_b4.json`; the same map, with `builds_on` for every item, in `vcaa/units/b4uNN.json` (`exercise_map`, `exercise_path`, `author_changes`, `text_changes_done`; the spine's own path is kept as `spine_exercise_path`).

### B4U1 我的未来 — culminating: Interpersonal: informal spoken conversation, about three minutes, recorded (VCE Unit 1 AoS1 form)

Kind sequence: listen_answer → match → read_answer → choose → write_sentence → ask_answer → read_answer → ask_answer → write_sentence → write_paragraph → speak → write_sentence

- 1 · listen_answer · UL · 听说 · core · notice — Listen to a phone message. Xiaohong's cousin rings to say his plan for next year has changed. Your teacher reads it twice; take notes as you … — codes: VC2LC10C03, VC2LC10U01, VCE U1 AOS2 KS1, VCE U1 AOS2 KS2 (e1 of C03, e8 of U01)
- 2 · match · RC · 读写 · core · notice — You will meet these words in the text and in the passage in item 7. Find the sentence each one is in, look at the parts of the characters, guess … — codes: VC2LC10U02, VC2LC10U03 (e5 of U03)
- 3 · read_answer · UT · 读写 · core · notice — Read the text and answer in full sentences. — codes: VC2LC10C03, VCE U1 AOS1 KK1 (e1 of C03)
- 4 · choose · FW · 读写 · core · practise — In a conversation, what is each line for? Choose a label from the box for each line. Then add one line of your own to each kind. — codes: VC2LC10C01, VCE U1 AOS1 KK4, VCE U1 AOS1 KS3 (e1 of C01)
- 5 · write_sentence · FG · 读写 · core · practise — Turn each statement into a question, using the question form in brackets. Five statements, five different forms. — codes: VC2LC10U02, VCE U1 AOS1 KS4 (e5 of U02)
- 6 · ask_answer · SI · 听说 · core · practise · follows 5 — In pairs, ask your partner these questions, using the five question forms from item 5. Answer with 打算, 计划, 希望 or 只要……就……. — codes: VC2LC10C01, VC2LC10U02, VCE U1 AOS1 KS4 (e2 of C01, e5 of U02)
- 7 · read_answer · MZ · 读写 · L · understand — Read this passage about Ms Wang when she was young, and think about what she says in the text. Answer in English. — codes: VC2LC10C04, VC2LC10C03, VCE U1 AOS2 KS3, VCE U1 AOS2 KS4 (e1 of C04, e1 of C03)
- 8 · ask_answer · SI · 听说 · core · guided use — Interview. In pairs: A asks B the three questions below; after B answers, A checks once with 你的意思是……吗？. Then A tells the class one of B’s ideas: … — codes: VC2LC10C01, VC2LC10U01, VCE U1 AOS1 KS3 (e2 of C01, e1 of U01)
- 9 · write_sentence · FG · 读写 · L · guided use — Slips are fine if you fix them at once. Each sentence has one mistake. Correct it, starting with 不对，我是说……. — codes: VC2LC10U01, VC2LC10U02, VCE U1 AOS1 KS5 (e6 of U01, e5 of U02)
- 10 · write_paragraph · WT · 读写 · core · freer use — Write "My plan for the next six months" (80 to 100 characters) to stick on your bedroom door: one goal, three things to do each week, the date you … — codes: VC2LC10C05, VC2LC10U02, VCE U1 AOS3 KS1 (e5 of U02)
- 11 · speak · SP · 听说 · core · freer use · follows 10 — With a new partner (not your item 8 partner), talk for three minutes about "My future". Have your item 10 plan in mind, but do not read it out. … — codes: VC2LC10C01, VC2LC10U01, VCE U1 AOS1 KS1, VCE U1 AOS1 KS3, VCE U1 AOS1 KS4, VCE U1 AOS1 KS5, VCE U1 AOS1 KS6 (e1 of C01, e2 of C01, e6 of U01)
- 12 · write_sentence · WS · 读写 · L · freer use · follows 11 — Listen to your item 11 recording and write two sentences. — codes: VC2LC10U01, VCE U1 AOS1 KS5, VCE U1 AOS1 KS6 (e6 of U01)

### B4U2 媒体和流行文化 — culminating: Interpretive: two texts on one subtopic, answered in English and in Chinese (VCE Unit 1 AoS2 form)

Kind sequence: listen_answer → match → choose → translate → read_answer → choose → write_sentence → ask_answer → speak → speak → read_answer → write_paragraph

- 1 · listen_answer · UL · 听说 · core · notice — Listen to the school radio news. Your teacher reads it twice. Answer in Chinese, one full sentence for each question. — codes: VC2LC10C03, VC2LC10U01, VCE U2 AOS1 KS1 (e1 of C03, e8 of U01)
- 2 · match · RC · 读写 · core · notice — 迷 and 播 are new in this unit. Think about the first character of each word, guess what the whole word means, then match. — codes: VC2LC10U02, VC2LC10U03 (e5 of U03)
- 3 · choose · UT · 读写 · core · notice — The text is a short article of seven paragraphs. What does each paragraph do? Choose from the box. — codes: VC2LC10U03, VCE U1 AOS2 KK3 (e1 of U03, e2 of U03)
- 4 · translate · MZ · 读写 · L · understand — These lines are from the text. Translate the words in 「」 into precise English, not just the gist. Then say what 「赶快」 in line 5 pushes the reader … — codes: VC2LC10C04, VC2LC10U03, VCE U1 AOS2 KS4 (e1 of C04, e1 of U03)
- 5 · read_answer · UR · 读写 · core · understand — Read this newspaper report and answer in full Chinese sentences. — codes: VC2LC10C03, VCE U1 AOS2 KS1 (e1 of C03, e2 of C03)
- 6 · choose · UT · 读写 · L · understand — These lines come from the text and the item 5 report. Which are general advice and which are specific details? — codes: VC2LC10C03, VCE U1 AOS2 KS2 (e1 of C03)
- 7 · write_sentence · WS · 读写 · core · guided use — One fact, three readers. Take one fact from the item 5 report and write it three ways, then compare them. — codes: VC2LC10U02, VC2LC10C05, VCE U1 AOS2 KS5 (e1 of U02, e4 of C05)
- 8 · ask_answer · SI · 听说 · core · guided use — Mini survey. Ask three classmates these questions and record their answers in a table. — codes: VC2LC10C01, VCE U1 AOS1 KS4 (e2 of C01, e3 of C01)
- 9 · speak · SP · 听说 · L · guided use · follows 8 — Using your item 8 table, tell the class about one difference you found, with 虽然……但是……. Speak for thirty seconds. — codes: VC2LC10C05, VC2LC10C01, VCE U1 AOS1 KS2 (e5 of C05, e2 of C01)
- 10 · speak · SP · 听说 · core · guided use — Be a newsreader for one minute. Practise this school news item, then read it to your partner like a presenter: stress names and numbers, and pause … — codes: VC2LC10U01, VCE U2 AOS3 KS8 (e9 of U01, e7 of U01)
- 11 · read_answer · MZ · 读写 · core · freer use · follows 5 — Your friend saw the "celebrity picture" online but reads no Chinese. Read the text 真的还是假的 (the article) and the report in item 5, and answer your … — codes: VC2LC10C03, VC2LC10C04, VCE U1 AOS2 KS1, VCE U1 AOS2 KS2, VCE U1 AOS2 KS3, VCE U1 AOS2 KS4 (e2 of C03, e1 of C04)
- 12 · write_paragraph · WT · 读写 · core · freer use · follows 7 — Your grandparents have forwarded the "celebrity picture" to the family group chat. Write a message to the group (80 to 100 characters): tell them … — codes: VC2LC10C05, VC2LC10U02, VCE U1 AOS2 KS5, VCE U1 AOS2 KS6 (e4 of C05, e1 of U02)

### B4U3 社会议题 — culminating: Interpersonal written: reply to a stimulus, persuasive (VCE Unit 2 AoS1 form), after an observed group discussion

Kind sequence: read_answer → listen_answer → choose → write_sentence → translate → read_answer → ask_answer → speak → write_sentence → translate → read_answer → write_paragraph

- 1 · read_answer · UT · 读写 · core · notice — Read the text and notice whether each person’s view changes. Answer in full sentences. — codes: VC2LC10C03, VC2LC10C02, VCE U2 AOS1 KS1 (e2 of C03, e4 of C02)
- 2 · listen_answer · UL · 听说 · core · notice — Listen to Mingming’s voice message to Xiaohong. Two classmates disagree, then find a solution. Your teacher reads it twice. Answer in English. — codes: VC2LC10C03, VC2LC10U01, VCE U1 AOS2 KS1 (e2 of C03, e8 of U01)
- 3 · choose · FW · 读写 · core · practise — Which of these lines are blunt, and which are more polite? — codes: VC2LC10C02, VCE U1 AOS1 KS9 (e2 of C02)
- 4 · write_sentence · FG · 读写 · core · practise · follows 3 — Using the polite forms from item 3, rewrite these lines so that the point stays but nobody loses face. — codes: VC2LC10C02, VC2LC10C04, VCE U1 AOS1 KS9 (e2 of C02, e3 of C04, e7 of C04)
- 5 · translate · MZ · 读写 · L · understand — Compare these three signs. In English, say how each one makes the reader feel, and which would work best at our school gate, and why. — codes: VC2LC10C04, VCE U1 AOS2 KS4 (e2 of C04)
- 6 · read_answer · UR · 读写 · core · understand — Read the student council notice and answer in full sentences. — codes: VC2LC10C03, VC2LC10U02, VC2LC10U03, VCE U2 AOS1 KK4, VCE U2 AOS1 KS1 (e1 of C03, e5 of U03)
- 7 · ask_answer · SI · 听说 · core · guided use — In groups of four, discuss the plan in the notice: one chairs, two take different views, one takes notes. Use the two discussion rules from the … — codes: VC2LC10C02, VCE U1 AOS1 KS3 (e1 of C02, e4 of C02)
- 8 · speak · SP · 听说 · L · guided use · follows 7 — The chair reports to the class for one minute on the plan your group agreed in item 7, and why. — codes: VC2LC10C02, VCE U2 AOS3 KS4 (e4 of C02)
- 9 · write_sentence · WS · 读写 · core · guided use · follows 7 — Each student writes three lines of minutes from the item 7 discussion. — codes: VC2LC10C05, VCE U1 AOS2 KS5 (e4 of C05)
- 10 · translate · ME · 听说 · L · guided use — Your neighbour Mrs Brown speaks no Chinese. A student from Shanghai is staying with her, and she wants to tell the student the following. Say it … — codes: VC2LC10C04, VCE U1 AOS1 KS9 (e7 of C04, e3 of C04)
- 11 · read_answer · WS · 读写 · core · guided use — Mingming has drafted a reply to the student council, but it is weak. Read it, answer the questions and help him fix it. — codes: VC2LC10U02, VCE U2 AOS1 KS2, VCE U2 AOS1 KS4, VCE U2 AOS1 KS5 (e2 of U02)
- 12 · write_paragraph · WT · 读写 · core · freer use · follows 11 — Write an email replying to the item 6 notice (150 to 200 characters): answer both questions; give your view with two reasons linked to the notice … — codes: VC2LC10C05, VC2LC10U03, VC2LC10U02, VCE U2 AOS1 KS2, VCE U2 AOS1 KS3, VCE U2 AOS1 KS4, VCE U2 AOS1 KK4 (e4 of C05, e1 of U03, e2 of U02)

### B4U4 历史和文化 — culminating: Presentational written: walking-tour leaflet with pictures, informative (VCE Unit 1 AoS3 form)

Kind sequence: true_false → match → listen_answer → fill_blank → write_sentence → read_answer → write_paragraph → translate → ask_answer → draw_label → speak → write_paragraph

- 1 · true_false · UT · 读写 · core · notice — Read the text. Tick if true, cross if false. — codes: VC2LC10C03, VCE U1 AOS2 KS1 (e7 of C03, e1 of C03)
- 2 · match · RC · 读写 · core · notice — Old signs in Chinatown often use full-form characters. Use the parts to guess, match each word to its meaning, then write the simplified form … — codes: VC2LC10U02, VC2LC10U03 (e3 of U02, e5 of U03)
- 3 · listen_answer · UL · 听说 · core · notice — Listen to the museum audio guide. Your teacher reads it twice; note the numbers. Answer in English. — codes: VC2LC10C03, VC2LC10U01, VCE U1 AOS2 KS2 (e1 of C03, e8 of U01)
- 4 · fill_blank · FG · 读写 · core · practise — Fill the blanks to tell Xiaohong’s trip to Xi’an in time order. Use each word once: 以前 · 过 · 了 · 那时候 · 已经 · 后来 · 现在. — codes: VC2LC10U02, VCE U1 AOS3 KS2 (e5 of U02)
- 5 · write_sentence · FG · 读写 · L · practise — Join each pair of sentences into one with 不但……而且……. — codes: VC2LC10U02, VCE U1 AOS3 KS2 (e7 of U02)
- 6 · read_answer · UR · 读写 · core · understand — Read this leaflet and answer in full Chinese sentences. — codes: VC2LC10C04, VC2LC10C03, VCE U2 AOS1 KS1 (e8 of C04, e1 of C03)
- 7 · write_paragraph · WS · 读写 · core · guided use · follows 6 — Next week a student from your sister school in China arrives in Melbourne. Send them an invitation message (about 100 characters) to visit the … — codes: VC2LC10C05, VCE U2 AOS1 KS2, VCE U2 AOS2 KS2 (e4 of C05)
- 8 · translate · ME · 听说 · L · guided use — A student from China and a friend who speaks only English both ask you about these three terms. Explain each in Chinese for the student from … — codes: VC2LC10C04, VCE U1 AOS3 KS5, VCE U2 AOS3 KS1 (e5 of C04, e8 of C04)
- 9 · ask_answer · SI · 听说 · core · guided use — Interviewing an elder. In pairs, one plays a grandparent and one a reporter, talking about an old object or an old place. The reporter asks the … — codes: VC2LC10C01, VC2LC10U04, VC2LC10U01, VCE U1 AOS1 KS7 (e2 of C01, e2 of U04, e1 of U01)
- 10 · draw_label · DL · 读写 · core · freer use — Draw a small map of a half-day walk in Chinatown: three stops, labelled in characters with the time you arrive at each. — codes: VC2LC10C05 (e6 of C05)
- 11 · speak · SP · 听说 · L · freer use · follows 10 — Be a guide for one minute: with your item 10 map, “walk” your classmates through the route. At each stop, say what it is and why it is worth seeing. — codes: VC2LC10C05, VC2LC10U01, VCE U2 AOS3 KS4, VCE U2 AOS3 KS8 (e4 of C05, e9 of U01)
- 12 · write_paragraph · WT · 读写 · core · freer use · follows 10 — Write a leaflet, "Half a Day in Chinatown", for visiting students from your sister school (200 to 250 characters; pictures welcome). Include: a … — codes: VC2LC10C05, VC2LC10C03, VC2LC10U04, VCE U1 AOS3 KS1, VCE U1 AOS3 KS2, VCE U1 AOS3 KS3, VCE U1 AOS3 KS4, VCE U1 AOS3 KS5 (e6 of C05, e7 of C03, e9 of U04)

### B4U5 学习和工作 — culminating: Interpersonal spoken: formal role-play, job interview (VCE Unit 1 AoS1 form, formal register)

Kind sequence: read_answer → listen_answer → match → speak → write_sentence → choose → write_sentence → read_answer → write_paragraph → ask_answer → speak → write_paragraph

- 1 · read_answer · UT · 读写 · core · notice — Mingming’s letter answers this job advertisement. Read the advertisement, then the letter in the text, and answer in full sentences. — codes: VC2LC10U03, VC2LC10C03, VCE U2 AOS1 KS2 (e2 of U03, e1 of C03)
- 2 · listen_answer · UL · 听说 · core · notice — Listen to the manager’s voicemail to Mingming: the interview time has changed. Your teacher reads it twice; note the times. Answer in English. — codes: VC2LC10U01, VCE U1 AOS2 KS2 (e8 of U01)
- 3 · match · RC · 读写 · core · notice — These words appear in the advertisement, the text and item 2. Use the parts to guess: 聘 and 职 both contain 耳, 薪 has 艹 on top, 验 has 马 on the left. … — codes: VC2LC10U02, VC2LC10U03 (e5 of U03)
- 4 · speak · SP · 听说 · L · practise · follows 2 — Now you are the manager. Like the message in item 2, leave a voicemail for another applicant saying the interview time has changed. Be polite and … — codes: VC2LC10U01, VCE U1 AOS1 KS7 (e1 of U01, e3 of U01)
- 5 · write_sentence · FG · 读写 · core · practise — These lines are fine with a friend but not polite enough for a manager. Rewrite them. — codes: VC2LC10U01, VC2LC10U02, VCE U1 AOS1 KS7 (e1 of U01, e1 of U02)
- 6 · choose · FW · 读写 · core · practise — Choose 适合, 合适, 可以 or 能 for each blank. Some words are used twice. — codes: VC2LC10U02, VCE U1 AOS1 KK2 (e1 of U02)
- 7 · write_sentence · WS · 读写 · L · guided use — The manager asks you to do two things. Agree to one; politely decline the other, giving a reason and offering something else. — codes: VC2LC10U01, VCE U1 AOS1 KK5 (e1 of U01, e3 of U01)
- 8 · read_answer · MZ · 读写 · L · understand — Read this unit’s culture text. An exchange student from England wants to know why exams matter so much in China. Answer their questions in English. — codes: VC2LC10C03, VCE U1 AOS1 KS8 (e4 of C03)
- 9 · write_paragraph · WS · 读写 · core · guided use — Write a résumé for the bookshop (60 to 80 characters): what you have studied, what you have done and what you can do, with one example for each. — codes: VC2LC10C05, VCE U1 AOS3 KS3 (e4 of C05)
- 10 · ask_answer · SI · 听说 · core · guided use — Interview practice. In pairs, one plays the manager and one the applicant. Make answers specific with 第一, 第二 or 例如; the applicant checks one of … — codes: VC2LC10U01, VC2LC10C01, VCE U1 AOS1 KS3, VCE U1 AOS1 KS4 (e4 of U01, e2 of C01)
- 11 · speak · SP · 听说 · core · freer use — The interview. With the role card below, interview for the weekend job at the bookshop for three to four minutes. Your teacher or a classmate … — codes: VC2LC10U01, VC2LC10C04, VCE U1 AOS1 KK5, VCE U1 AOS1 KS4, VCE U1 AOS1 KS7, VCE U1 AOS1 KS9 (e1 of U01, e3 of U01, e4 of C04)
- 12 · write_paragraph · WT · 读写 · core · freer use — After the interview the manager says you can start next Saturday. Write an email to the manager (80 to 100 characters): thank them, confirm the … — codes: VC2LC10U02, VC2LC10C05, VCE U2 AOS1 KS4 (e2 of U02, e4 of C05)

### B4U6 跨文化身份 — culminating: Interpretive: extended written response using information from texts — reflective article, evaluative and personal (VCE Unit 2 AoS2 form)

Kind sequence: read_answer → match → listen_answer → choose → fill_blank → write_sentence → read_answer → ask_answer → speak → translate → write_sentence → write_paragraph

- 1 · read_answer · UT · 读写 · core · notice — Read the text and look at how the essay is built. Answer in full sentences. — codes: VC2LC10U03, VC2LC10U04, VCE U2 AOS2 KS4 (e2 of U03, e8 of U04)
- 2 · match · RC · 读写 · core · notice — This unit has many words about identity. Guess from the parts: 侨 has 亻, 籍 has ⺮ on top, 裔 contains 衣, 移 has 禾 on the left, 根 has 木 on the left. … — codes: VC2LC10U02, VC2LC10U03 (e5 of U03)
- 3 · listen_answer · UL · 听说 · core · notice — Listen to a radio talk. Your teacher reads it twice. Answer in Chinese, one full sentence for each question. — codes: VC2LC10U01, VC2LC10C03, VCE U2 AOS2 KS1 (e5 of U01, e1 of C03)
- 4 · choose · FW · 读写 · L · notice · follows 3 — In item 3, 外婆 and 姥姥 mean the same person. These words are also different names for the same things. Where are you most likely to hear each one? … — codes: VC2LC10U04, VCE U1 AOS1 KS8 (e8 of U04, e2 of U04)
- 5 · fill_blank · FG · 读写 · core · practise — Fill the blanks to set out different views and your own. Use each once: 有人认为 · 也有人觉得 · 我同意 · 既 · 也 · 既然 · 就. — codes: VC2LC10U02, VCE U2 AOS2 KK3 (e7 of U02)
- 6 · write_sentence · FG · 读写 · L · practise — Combine each pair into one sentence with 的, e.g. 爷爷给我起了一个名字。这个名字很好听。→ 爷爷给我起的名字很好听。 — codes: VC2LC10U03, VCE U2 AOS2 KK2 (e4 of U03)
- 7 · read_answer · MZ · 读写 · core · understand — Three writers, three views. Read the text 你是哪里人 (the essay), then the story and the reader’s letter below. Answer in English. — codes: VC2LC10C03, VCE U2 AOS2 KS1, VCE U2 AOS2 KS2 (e2 of C03, e3 of C03)
- 8 · ask_answer · SI · 听说 · core · guided use — Interview a classmate or someone at home about the story of their name. Add one question that helps you understand them better. Think about which … — codes: VC2LC10C04, VC2LC10U04, VC2LC10C01 (e7 of C04, e8 of U04, e2 of C01)
- 9 · speak · SP · 听说 · L · guided use · follows 8 — With their permission, introduce the name of the person you interviewed in item 8 to the class in one minute: who gave it, what it means, and how … — codes: VC2LC10C01, VCE U2 AOS3 KS2 (e2 of C01)
- 10 · translate · ME · 听说 · core · guided use — A classmate who speaks no Chinese asks you what these three words mean, and your grandmother asks you what ABC means in English. Explain the three … — codes: VC2LC10C04, VC2LC10U04, VCE U2 AOS2 KS4 (e5 of C04, e7 of U04)
- 11 · write_sentence · WS · 读写 · core · guided use — Plan before you write. Using the three texts in item 7 and your item 8 interview, complete these lines. Write every piece of evidence in your own … — codes: VC2LC10C03, VCE U2 AOS2 KS2, VCE U2 AOS2 KS3 (e3 of C03)
- 12 · write_paragraph · WT · 读写 · core · freer use · follows 11 — The school magazine is running an issue on "Our Names". From your item 11 plan, write an article (250 to 300 characters) with your own title (e.g. … — codes: VC2LC10U04, VC2LC10C05, VCE U2 AOS2 KS2, VCE U2 AOS2 KS3, VCE U2 AOS2 KS4, VCE U2 AOS2 KS6 (e4 of U04, e7 of U04, e8 of U04)

### B4U7 文学和艺术 — culminating: Presentational written: review for the class magazine, evaluative (VCE Unit 1 AoS3 form)

Kind sequence: listen_answer → read_answer → choose → write_sentence → speak → read_answer → read_answer → ask_answer → translate → write_paragraph → write_sentence → write_paragraph

- 1 · listen_answer · UL · 听说 · core · notice — Your teacher reads two pieces: first 登飞来峰, which you recited in Unit 1, then the words of a song. Listen for the rhyming words and the pauses. … — codes: VC2LC10U01, VCE U2 AOS3 KS8 (e9 of U01)
- 2 · read_answer · UT · 读写 · core · notice — Read the text and answer in full sentences. — codes: VC2LC10U03, VC2LC10U02 (e1 of U03, e6 of U03, e5 of U03)
- 3 · choose · FW · 读写 · core · practise — Which technique does each line use? Choose from the box. — codes: VC2LC10U03 (e1 of U03, e5 of U03)
- 4 · write_sentence · FG · 读写 · core · practise — These three lines only tell. Rewrite them so the reader can see it: use description, 像……一样, or an idiom (人山人海, 车水马龙). Then say which version … — codes: VC2LC10C05, VC2LC10U03, VCE U1 AOS3 KS4 (e7 of C05, e6 of U03)
- 5 · speak · SP · 听说 · L · practise · follows 1 — Using the pauses and rhymes you heard in item 1, read 登飞来峰 to your partner, then recite it. — codes: VC2LC10U01, VCE U2 AOS3 KS8 (e9 of U01)
- 6 · read_answer · UR · 读写 · core · understand — Read this short review from the class magazine and answer in full sentences. — codes: VC2LC10U03, VC2LC10C04, VCE U1 AOS3 KK3 (e2 of U03, e6 of C04)
- 7 · read_answer · MZ · 读写 · L · understand — Translating a poem means keeping the poet’s feeling, not just the words. Read the two pairs of lines and answer in English. — codes: VC2LC10C04, VCE U1 AOS2 KS4 (e1 of C04)
- 8 · ask_answer · SI · 听说 · core · guided use — Bring a work: a poem, a song or a photo of a painting. In groups of four, each person says in one minute what makes it good, with an example. … — codes: VC2LC10C02, VC2LC10C03, VCE U1 AOS1 KS1 (e3 of C02, e9 of C03)
- 9 · translate · ME · 听说 · L · guided use — Your friend speaks no Chinese and wants to tell Ms Wang about an English song. Say it to Ms Wang in Chinese for your friend, using this unit’s terms. — codes: VC2LC10C04, VC2LC10U03, VCE U1 AOS3 KS5 (e1 of C04, e1 of U03)
- 10 · write_paragraph · WT · 读写 · core · freer use — Look at a landscape painting with blank space (留白). What is in the empty part? Write a four-line poem or a short story of eight to ten sentences … — codes: VC2LC10C05, VCE U1 AOS3 KS1 (e7 of C05, e2 of C05)
- 11 · write_sentence · WS · 读写 · core · guided use · follows 6 — Choose a work to recommend (a poem you have recited, a song, a painting or a piece of calligraphy) and plan your review, following the four parts … — codes: VC2LC10C03, VCE U1 AOS3 KS1, VCE U1 AOS3 KS2 (e9 of C03)
- 12 · write_paragraph · WT · 读写 · core · freer use · follows 11 — Write a review (200 to 250 characters) for the class magazine column 好作品推荐, from your item 11 plan. Include a headline; what the work is and who … — codes: VC2LC10C03, VC2LC10C04, VC2LC10U03, VCE U1 AOS3 KS2, VCE U1 AOS3 KS3, VCE U1 AOS3 KS4, VCE U1 AOS3 KS5 (e9 of C03, e6 of C04, e1 of U03)

### B4U8 演讲和表达 — culminating: Presentational oral: three-minute talk on an aspect of culture, with questions (VCE Unit 2 AoS3 form)

Kind sequence: listen_answer → choose → reorder → write_sentence → read_answer → write_sentence → translate → write_paragraph → speak → ask_answer → speak → write_paragraph

- 1 · listen_answer · UL · 听说 · core · notice — Listen to your teacher perform the opening of a storyteller’s tale. Notice where the teacher pauses. Answer in English. — codes: VC2LC10U01, VC2LC10C04, VCE U2 AOS3 KS1 (e9 of U01, e9 of C04)
- 2 · choose · UT · 读写 · core · notice — The text is a speech of seven paragraphs. What does each paragraph do? Choose from the box. — codes: VC2LC10U03, VCE U2 AOS3 KK4 (e1 of U03)
- 3 · reorder · FG · 读写 · core · practise — The sentences in each paragraph are out of order. Use 首先, 其次, 例如, 而且, 其实 and 总之 to put them in order. — codes: VC2LC10U02, VCE U2 AOS3 KS4 (e7 of U02)
- 4 · write_sentence · FG · 读写 · L · practise — In a talk, saying where your information comes from makes listeners trust you more. Rewrite each sentence with 根据……. — codes: VC2LC10U02, VCE U2 AOS3 KS2 (e7 of U02)
- 5 · read_answer · UR · 读写 · core · understand — Read the speech contest notice and answer in full sentences. — codes: VC2LC10C03, VCE U2 AOS3 KK5 (e1 of C03)
- 6 · write_sentence · WS · 读写 · core · guided use — Write three different openings for your talk, and one sentence in Chinese acknowledging the Traditional Owners of the land. — codes: VC2LC10U04, VC2LC10C05, VCE U2 AOS3 KS5 (e9 of U04, e4 of C05)
- 7 · translate · ME · 听说 · L · guided use — Choose one term: 气口, 面子 or 拜年. Explain what it means in English to a parent who speaks no Chinese, then tell your grandmother in Chinese how you … — codes: VC2LC10C04, VCE U2 AOS3 KS1 (e5 of C04, e3 of C04)
- 8 · write_paragraph · WS · 读写 · core · guided use · follows 6 — Write an outline for your talk, opening with one of your item 6 openings: key words and examples only, not the full text. — codes: VC2LC10C05, VCE U2 AOS3 KS2, VCE U2 AOS3 KS4 (e4 of C05)
- 9 · speak · SP · 听说 · L · guided use · follows 8 — Using your item 8 outline, give your partner the opening and first point of your talk (one minute). Your partner draws a line each time you pause, … — codes: VC2LC10U01, VCE U2 AOS3 KS8 (e9 of U01, e6 of U01)
- 10 · ask_answer · SI · 听说 · core · guided use — In pairs, your partner plays a parent and asks two questions about your topic. Answer them; if you do not understand, first check with 您是说……吗？, … — codes: VC2LC10C01, VC2LC10U01, VCE U1 AOS1 KS4 (e2 of C01, e4 of U01)
- 11 · speak · SP · 听说 · core · freer use · follows 8 — The contest. Using your item 8 outline and following the item 5 notice, give a three-minute talk on "Chinese culture around me", then answer two … — codes: VC2LC10U01, VC2LC10C05, VC2LC10U04, VCE U2 AOS3 KS1, VCE U2 AOS3 KS2, VCE U2 AOS3 KS3, VCE U2 AOS3 KS4, VCE U2 AOS3 KS6, VCE U2 AOS3 KS8 (e9 of U01, e4 of C05, e9 of U04)
- 12 · write_paragraph · WT · 读写 · core · freer use · follows 11 — After listening to a classmate’s item 11 talk, write an evaluation (six to eight sentences) using the three criteria in the item 5 notice: what … — codes: VC2LC10C02, VCE U2 AOS3 KK5 (e3 of C02)

## Text changes made

| Unit | Change |
|---|---|
| B4U1 | 王老师的两条路 paragraphs 1–2 printed as the passage of item 7 (extension kept whole). **Text fix**: paragraph 1 said 家里人也希望她当老师, which contradicts the paragraph (she wanted to be a painter; her mother bought drawing paper); now 家里人也希望她当画家. Extension questions rewritten to cover paragraphs 3–5 so they do not repeat item 7. Phone-message script (≈130 characters). |
| B4U2 | Text B, newspaper short report 网上的“明星画”原来是广告 (≈170 characters: date line, high-school student drew it, posted on his own page, a computer company posted it first with its own caption, 30,000+ forwards in two days, the paper's advice). School radio script (≈150). |
| B4U3 | 学生会通知 (≈150, notice layout, two questions, one rhetorical question, deadline, email address). Voice-message script (two views and a compromise). A flawed draft reply as the item 11 model to fix. |
| B4U4 | Heritage leaflet for a generic 唐人街历史小馆 (hours are the leaflet's own, not presented as a real museum's). Audio-guide script: 1855 law, £10 poll tax, Robe, 1857 "more than 10,000", more than 400 km, "several weeks, some five". |
| B4U5 | Job advertisement 明月书店招聘 (≈95; matches the letter: hours 10–4, three requirements, apply by 20 Dec; the letter is dated 19 Dec). Voicemail script with 三点一刻. |
| B4U6 | Reader's letter (≈140, opposing view). Excerpt of 我有两个名字 (paragraphs 2 and 5). Radio-talk script on two names and 外婆/姥姥. Extension question 5 replaced (it repeated item 8). |
| B4U7 | Model review 好作品推荐｜《静夜思》 (≈160). Listening script: 登飞来峰 plus an original four-line lyric. Picture need unchanged (a landscape with 留白, item 10). |
| B4U8 | Speech-contest notice (≈120: topic 我身边的中华文化, audience, three minutes, a picture or object, two questions, three judging points). 说书 opening script. |

No 课文 was rewritten.

## Take-home, per unit (listen-speak days 1–5 / read-write days 1–5)

- U1: read Ms Wang's lines for how she opens and closes; first recording of the plan; ask someone their childhood ambition (English OK); retell it in Chinese; re-record and compare with day 2. / Mark Ms Wang's three pieces of advice; finish 王老师的两条路; plan on the door with a dot per action done; three sentences on the week; letter to yourself in ten years.
- U2: read like a newsreader; watch 5 minutes of Chinese news; three sentences with 虽然……但是……; ask someone about their news habits; one-minute 我家新闻. / Three-day media diary (2 days); extension reading; three sentences from the diary; a short comment recommending a programme (seed for U7's review).
- U3: two voices; recite; 我支持/我反对 about a local problem; ask about a problem in your street; one-minute view + compromise. / Find a local sign; extension reading; rewrite the sign politely; minutes of a family meeting; a family notice from the minutes.
- U4: slow at dynasty names; recite; 以前……后来……现在 about the family; ask the oldest family member about an old object; one-minute guide to it. / Mark time words; family timeline; extension reading; a sign in full-form characters with its simplified form; an interview record (采访记录).
- U5: read the letter formally; recite; timed interview answers; ask about someone's first job; retell it. / An advertisement for something you can teach; extension reading; a parent's likely questions; reply email; self-correct and rewrite the email.
- U6: read; recite; three sentences on a name (yours or someone else's); ask which words the family says differently; one-minute 名字的故事. / A tree with three roots; extension reading; three sentences with 既……也…… / 既然……就……; reply to the reader's letter; title and two more lines.
- U7: recite 论诗 with pauses and rhyme; listen to a Chinese song; three sentences on its best line; ask a favourite song or poem; one-minute recommendation. / Mark Ms Wang's three passages; extension reading; three good sentences collected; translate two song lines and say what was lost; four lines about an old family photo.
- U8: read with real pauses at 停一下; recite; timed rehearsal marking breaths; explain the topic in English and answer two questions in Chinese; record, add a pause, re-record. / Mark sequence words; extension reading; cue card; rewrite the three openings; write the closing paragraph with 总之.

## Check results (my copy, Book 4)

| Check | Result |
|---|---|
| `exercise_check.py --book 4` | 0 fail, 0 advisory (ED13 0; TH6/TH7 0; ED11/ED12 0) |
| `vcaa_check.py 4` | 0 fail, 0 advisory (V1 0; V4 maps 12/12 in every unit) |
| `validate_governance.py content_b4.json` | 0 errors, 0 warnings; 12 items per unit; S density 3.9–6.9% (cap 20%) |
| `r5_check.py` | 0 failures |
| `cfcs_ladder_check.py` | 1 FAIL: "B4 items per unit = 16" (see below); B4 open share 49% PASS |
| `pedagogy_check.py` | 0 locations (M10: every must-know word is now used in its unit's exercises; 36 were missing after the template match items went, all woven back into answers, scripts and stems) |
| `r6_structure_check.py` | 0 failures, 0 notes |
| `pinyin_sync.py content_b4.json` | 1958 pairs, 0 sandhi, 0 drifted |
| `build_backmatter.py` twice | second run changes nothing |
| Render (copy in /tmp, `render_design.py --book 4`) | builds; Kaiti scan clean; 149 pages (was 150); exercise blocks about 4–6 pages a unit. The layout planner reports 20 unit pages more than 30 mm short (layout lane; the book needs the planned re-render and layout review). |

Books 1–3 in my copy are untouched (their ED13 fails are expected).

## Not resolved, or rules I think need changing

1. **Renderer: `listen_answer` does not print `questions_en`.** `render_design.py` prints `questions_en` only for `read_answer` (line ≈1861). Five Book 4 listening items ask in English, as VCE Section 1A does (U1 item 1, U3 item 2, U4 item 3, U5 item 2, U8 item 1); on the current render their questions are missing. The fix is the same 3-line block in the `listen_answer` branch. I did not edit the renderer (outside the content lane).
2. **`cfcs_ladder_check.py` "B4 items per unit = 16"** is a template count; the run-4 plan replaces fixed counts. It prints FAIL (exit 0). Suggest retiring it or making it "≥ 12" to match governance.
3. **Governance needs ≥ 12 exercises per Band 4 unit** (`DOC[4]['ex']`), while the spine's paths have 8–10 steps. I reached 12 by splitting steps that hold two distinct tasks and by adding steps that the outcomes need (self-correction, the chair's report, minutes, mediation, rehearsals, planning tables); each addition is listed in the record's `author_changes`. No padding items. If John prefers 9–10 items, the governance floor must change first.
4. **Spine vs brief on component work**: the spine has a component step in every unit; the brief says "not in every unit". I followed the brief (see above) and said so in each record.
5. **Facts to confirm**: £10 poll tax under the 1855 Act and "more than 10,000" landing at Robe in 1857 (commonly cited ≈16,000); "several weeks, some five" for the walk; the Acknowledgement wording 我们向这片土地的传统主人——库林族人致敬 (sample answers only; John may prefer naming the Wurundjeri Woi-wurrung and Bunurong peoples); regional words in U6 item 4 (的士 Hong Kong, 计程车/公车 Taiwan; the answer note says the words travel); 姥姥 north / 外婆 south.
6. **Supported characters**: new passages, scripts and items add 105 supported characters across the book (largest: U4, with the eight full-form characters of item 2; U7, the poem lines). They print with pinyin from `support_pinyin.json`; the language reviewer may want some replaced.
7. **Language review**: every new string is listed in `changed.jsonl` (3,075 rows, answers and teacher notes included so keys can be checked). Strings I am least sure of: U1 item 4 option labels (开头 · 接着说 · 问对方 · 问明白 · 结束); U2 item 6 options (给读者的办法 / 具体的事实); U7 lyric 小路弯弯到我家…; U8 说书 opening.
