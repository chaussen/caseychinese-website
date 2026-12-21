# CFCS progression spine: Book 1 and Book 4 anchors

Run 4, step 1 (curriculum architect), 20 December 2026. Teacher-side planning document. Nothing here prints in a student book: no code, standard or curriculum explanation goes on a student page.

Sources: Victorian Curriculum F–10 v2.0, Chinese, Second Language Learner F–10 Sequence (`vcaa/vc2_chinese_f10.json`, `vc2_elaborations.json`); VCE Chinese Second Language Study Design (`vce_chinese_sl.json`, `vce_sl_task_forms.md`); the books as they stand; `character_progression_v2.json` (fixed). The sixteen Unit of Work records are in `units/` (b1u01.json … b4u08.json). They are generated from `_build/data_b1.py` and `_build/data_b4.py` by `_build/gen_units.py`, which copies every achievement standard, content description, elaboration, outcome, key knowledge and key skill verbatim from the source files and recomputes §3. If an author changes a step, edit the data file and re-run `python3 -I _build/gen_units.py`; it reports any code that does not exist and any coverage gap.

Notation. `VC2LC2C02/e4` is the fourth elaboration of that content description in the order the VCAA site lists them; its words are in the unit record. `VCE U1 AOS2 KS3` is the third key skill of Unit 1 Area of Study 2 (KK = key knowledge). `AS7` is the seventh sentence of the level's achievement standard as split in the source file.

## 1. Anchor end states

### End of Book 1 (Level 2 achievement standard)

| A learner at the end of Book 1 can … | AS |
|---|---|
| hear and copy the four tones and the light tone in known words, and tell sound-alike words apart by ear (红色/黄色, 妈/马) | AS1, AS3, AS5 |
| notice that Chinese sounds and looks different from English and the class's other languages; recognise loan words (kāfēi, 澳大利亚) and different animal sounds | AS2 |
| greet, introduce themselves and ask name, age, family and likes in formulaic language, choosing 你 or 您 for the person | AS3, AS10, AS13 |
| match Hanzi, Pinyin, words and pictures, and label a drawing (family, classroom, map) | AS4 |
| find familiar words in short texts of several kinds: a talk, a dialogue, a menu, a card, two short texts side by side | AS7, AS10 |
| explain in simple words why 妈 has 女, 笔 has ⺮, a fish is 一条, and 书在桌子上面 puts the table first | AS8, AS11 |
| copy Hanzi in stroke order in a 田字格, then write three or four sentences by copying and changing a model (riddle card, New Year card) | AS9, AS6, AS12 |
| take part in guided play: a survey, an information gap, a café role-play | AS3, AS6, AS10 |
| show and explain a cultural practice (拜年, lucky colours and numbers, the zodiac, 你吃了没有) and say where Chinese is spoken, Melbourne included | AS13, AS14 |

### End of Book 4 (Level 10 achievement standard, VCE Chinese Second Language Units 1–2 forms)

| A learner at the end of Book 4 can … | AS | VCE Units 1–2 |
|---|---|---|
| hold an unscripted conversation and a formal interview, adjusting register to the other person's status, using several question forms, checking meaning and correcting themselves | AS1, AS8, AS9 | U1 AOS1 (KS3, KS4, KS5, KS7) |
| interpret two or three texts on one subtopic, tell general from specific meaning, link ideas across texts, and answer exactly in English and in full sentences in Chinese | AS2, AS10 | U1 AOS2 (KS1–KS5); U2 AOS2 (KS1–KS3) |
| explain how language choices work on a reader or listener: urgency words, the framing of a sign, showing rather than telling, pauses in a talk | AS3, AS11 | U1 AOS3 KS4; U2 AOS3 KS5 |
| write for a named audience and purpose in at least eight text types and all five writing styles, with the layout each needs | AS4, AS9 | U1 AOS3; U2 AOS1; U2 AOS2 |
| use complex structures to sequence and connect: condition, concession, 被, 的 clauses, intention and aspect (打算, 了, 过) | AS5, AS6 | key knowledge 2 in every area |
| predict the meaning of a new character from its parts and the sentence, and choose characters correctly (homophones, near-synonyms) | AS7, AS10 | U1 AOS2 KS6; U2 AOS1 KS4 |
| explain an aspect of culture orally to an audience, with a visual and with answers to questions | AS8, AS12 | U2 AOS3 |
| reflect on their own identity and explain terms with no English equivalent (华裔, 面子, 气口) | AS12 | U1 AOS1 KS8; U2 AOS2 KS4 |

## 2. Skill threads

Book 1 steps are given per pair of units, Book 4 per unit. Book 2 and Book 3 lines are targets for the later fit. Codes in Book 1 rows are F–2 codes (VC2LC2…), in Book 4 rows Level 10 codes (VC2LC10…), shortened to the last three characters.

### 2.1 Interacting (C01, C02; E03 in F–2; VCE interpersonal)

| Where | Step | Codes |
|---|---|---|
| B1U1–2 | Greet with 你好, 您好, 老师好; ask and give a name; ask one partner three family questions and draw the answers | E03 e1 e5; C01 e8; C02 e1 e3 |
| B1U3–4 | Ask many classmates one question and count; compare two people (长不长？); describe so that a partner can draw | C02 e4; C01 e9; U04 e8 |
| B1U5–6 | Zodiac and pet questions; café role-play: ask, refuse politely, thank | C01; C02 e1 e2 |
| B1U7–8 | Give classroom instructions; information gap with place words; 拜年 to an elder with 您 | E03 e2 e3; C01 e1 e8; U05 e9 |
| Book 2 | Initiate exchanges and answer modelled questions about self, others and school; surveys and information gaps that add a reason | VC2LC4C01, C02; into VC2LC6C01 |
| Book 3 | Sustain modelled exchanges on routines and preferences; discuss and plan an event together; adjust to the partner | VC2LC6C01, C02; VC2LC8C01, C02 |
| B4U1 | Unscripted informal conversation: open, hold the floor, ask back, check meaning, close | C01 e1 e2; U01 e4; VCE U1 AOS1 |
| B4U2 | Media-habits survey; report a contrast | C01 e2 e3 |
| B4U3 | Group discussion with opposing views that must reach an agreed plan; disagree without loss of face | C02 e1 e2 e4; C04 e3 |
| B4U4 | Interview an elder; follow-up question | C01 e2 |
| B4U5 | Formal interview with a person of higher status; accept or decline a request | C01 e2; U01 e1 e3 e4; VCE U1 AOS1 KK5 |
| B4U6 | Interview on names, asking to understand and avoiding offence | C04 e7; C01 e2 |
| B4U7 | Respond to others' judgements of a work | C02 e3 |
| B4U8 | Answer audience questions after a talk; ask for clarification | C01 e2; U01 e4 |

### 2.2 Mediating and interpreting (C03, C04; VCE interpretive)

| Where | Step | Codes |
|---|---|---|
| B1U1–2 | Answer 是/不是 about a text; find key facts in two short family texts and put them in one table | C03 e2 |
| B1U3–4 | Read a text into a chart; listen to a description and draw it; say a cultural line in English | C03 e2 e3; U05 |
| B1U5–6 | Order picture cards from a heard story; read a menu; hear loan words and link them to English | C03 e5 e6; C04 e1 e2 |
| B1U7–8 | Mark a seating plan from a text; order diary events; read a New Year card | C03 e5 e6 e8 |
| Book 2 | Locate and respond to key information in spoken, written and multimodal texts (timetables, messages, signs); explain a word or custom in English | VC2LC4C03, C04 |
| Book 3 | Interpret information and opinions in a text and across two short texts; retell in English, summarise in Chinese | VC2LC6C03, C04; VC2LC8C03, C04 |
| B4U1 | Exact details in English from a phone message; compare the 课文 with 王老师的两条路 in English | C03 e1; C04 e1; VCE U1 AOS2 KS2–KS4 |
| B4U2 | Two texts on one subtopic, answered in English and in Chinese; precise rendering; general and specific | C03 e1 e2; C04 e1; VCE U1 AOS2 |
| B4U3 | Two views in a voice message; how signs frame a request | C03 e2; C04 e2 |
| B4U4 | Audio guide with numbers and dates; a leaflet turned into an invitation | C03 e1 e7; C04 e8; VCE U2 AOS1 KS2 |
| B4U5 | Link an advertisement to a letter; explain 科举 and 高考 in English | C03 e1 e4 |
| B4U6 | Three texts with opposing perspectives, evaluated and used in an extended Chinese text | C03 e2 e3; VCE U2 AOS2 |
| B4U7 | Translate poetry so the feeling survives; read a model review | C04 e1 e6 |
| B4U8 | Explain culture-bound terms to an English-speaking and a Chinese-speaking listener; hear a storyteller's hook | C04 e5 e9 |

### 2.3 Creating text: text types and writing styles (C05; VCE presentational)

| Where | Step | Codes |
|---|---|---|
| B1U1–2 | Trace and copy; name card; labelled family drawing; copy-and-change sentences | C05 e1 e5 e7 |
| B1U3–4 | Copy-and-change sentences reporting a survey; labelled creature | C05 e1 e4 e5 |
| B1U5–6 | Riddle card of three or four sentences; a spoken transaction | C05 e1 e6 |
| B1U7–8 | Labelled classroom plan with three sentences; New Year card | C05 e1 e2 e3 |
| Book 2 | Short texts from models with their conventions: message, invitation, plan, description, short recount | VC2LC4C05; VC2LC6C05 |
| Book 3 | Texts with text-type conventions for an audience: email, diary, short report, instructions, story | VC2LC6C05; VC2LC8C05, U02 |
| B4U1 | Plan (personal); conversation | C05; VCE U1 AOS1 |
| B4U2 | Message to grandparents (informative, abbreviated); chart; headline | C05 e4 e5; VCE U1 AOS2 KS5 |
| B4U3 | Formal email reply (persuasive); minutes | C05 e4; VCE U2 AOS1 |
| B4U4 | Invitation; interview record; walking-tour leaflet with map (informative) | C05 e4 e6; VCE U1 AOS3 |
| B4U5 | Résumé; follow-up email; advertisement (take-home) | C05 e4 |
| B4U6 | Reflective article (evaluative and personal) | C05; VCE U2 AOS2 |
| B4U7 | Poem or story (imaginative); review (evaluative) | C05 e2 e7; VCE U1 AOS3 |
| B4U8 | Script of a talk (informative, persuasive); peer report (evaluative) | C05 e4; C02 e3; VCE U2 AOS3 |

### 2.4 Pronunciation and fluency (E02, U01, U02 in F–2; U01 at Level 10)

| Where | Step | Codes |
|---|---|---|
| B1U1–2 | Clap syllables; tone arms; the light second syllable of 爸爸, 妈妈 | E02 e1 e4; U01 e1 e2 e5; U02 e2 |
| B1U3–4 | Sound-alike colour words by ear; two-syllable words | U01 e3; E02 e4; U02 e1 |
| B1U5–6 | Same sound, different tone (妈/马); animal sounds; the sound of loan words | U01 e4; E02 e6; C04 e1 |
| B1U7–8 | The homophone pun 福倒/福到 | U01 e4 |
| Book 2 | Sound combinations, tone changes (一, 不, two third tones), question intonation; reading aloud in phrases | VC2LC4U01; VC2LC6U01 |
| Book 3 | Stress and phrasing for fluency; reading to an audience; hearing regional accents | VC2LC6U01; VC2LC8U01 |
| B4U1 | Fillers and self-correction; record, listen, improve | U01 e6 e8 |
| B4U2 | Newsreader pace, pauses and stress; homophones in listening | U01 e7 e9 |
| B4U3 | Polite and firm tone in a discussion (carried by the step 4 lines) | C02 e2 |
| B4U4 | Numbers, dates and distances by ear | C03 e1 |
| B4U5 | Formal register aloud; clock times by ear; paraphrase to confirm | U01 e1 e3 e4 e8 |
| B4U6 | Regional variation (外婆 and 姥姥) | U01 e5 |
| B4U7 | Rhyme and rhythm in poetry and song | U01 e9 |
| B4U8 | Pauses (气口), stress and eye contact in a talk | U01 e9 |

### 2.5 Hanzi and language systems (E01, U02–U04 in F–2; U02, U03 at Level 10)

| Where | Step | Codes |
|---|---|---|
| B1U1–2 | Hanzi, Pinyin and English told apart; strokes and stroke order; 女 marks meaning; 有 and 没有 | E01 e8; U03 e1; U04 e2 e5 e6 |
| B1U3–4 | Strokes of numbers; measure words; pictographs 目 耳 手 足; no 'is' in 头发很长 | U03 e2 e3; U04 e2 e3 |
| B1U5–6 | 犭, 艹, ⺮; 只 or 条 with a reason; who loves whom; meanings inside compounds | U03 e1 e4; U04 e7; U02 e3 |
| B1U7–8 | Writing in the 田字格; place-word order; 火 in 灯; 我今年八岁了 | U04 e2 e9; U03 e1 e4 |
| Book 2 | Radicals and components as a reading aid; 比, 因为……所以……, 吗 (from B2U7); comparison with English | VC2LC4U02, U03; VC2LC6U02 |
| Book 3 | Semantic-phonetic compounds; connectives and cohesion; structures compared with English using metalanguage | VC2LC6U02, U03; VC2LC8U02, U03 |
| B4U1 | Predict new characters from components; intention and condition (打算, 只要……就……) | U02 e5; U03 e5 |
| B4U2 | Media-word components; formal and informal written forms (和/与); structure of an article | U02 e1; U03 e1 e2 e5 |
| B4U3 | 讠 family; 被; rhetorical questions | U02 e6; U03 e1 e5 |
| B4U4 | 纟 family; traditional and simplified forms; 了, 过 and time words | U02 e3 e5 |
| B4U5 | Components 耳 and 艹; 适合/合适, 可以/能; letter and email conventions | U02 e1 e2; U03 e2 |
| B4U6 | 既……也……, 既然……就……; 的 clauses; identity-word components | U02 e7; U03 e4 e5 |
| B4U7 | Showing and telling; spoken and written (人很多, 人山人海); terms for analysis | U03 e1 e6; C05 e7 |
| B4U8 | Signposts and sequence connectives; the structure of a talk | U02 e7; U03 e1 |

### 2.6 Culture, identity and intercultural comparison (E04, U05, U06 in F–2; U04 at Level 10)

| Where | Step | Codes |
|---|---|---|
| B1U1–2 | 您 and 老师 against Mr and Ms; family name first; two sets of grandparents; 阿姨 | U05 e1 e3 e4 e10 |
| B1U3–4 | Lucky numbers and colours against team colours; thinking with the heart | E04 e2 e7; U05 e7 |
| B1U5–6 | The zodiac race; 你吃了没有 as a greeting; Chinese cafés in Melbourne | E04 e5; U05 e6; U06 e2 e4 |
| B1U7–8 | Starting a lesson in China and here; Lunar New Year in Melbourne and around the world; 拜年 | U05 e2 e3 e9; U06 e1 e2 e3; E04 e6 |
| Book 2 | Identity, language and culture in festivals and life in Australia; same and different | VC2LC4U04 |
| Book 3 | Explain a custom with its reason; how language reflects practices and values | VC2LC6U04; VC2LC8U04 |
| B4U1 | Names that carry a family's hopes (望子成龙, 大名 and 小名), against English names (culture block) | U04 (culture block) |
| B4U2 | 春晚 and the time difference, 粉丝 as a loan word (culture block); media habits compared | C01 e3 |
| B4U3 | Face in disagreement; rubbish sorting in Shanghai and here | C04 e3 e7 |
| B4U4 | Chinese heritage in Victoria; an Acknowledgement of Country; old signs | U04 e2 e9; U02 e3 |
| B4U5 | 科举, 高考 and VCE: beliefs about study | C03 e4 |
| B4U6 | 华人, 华侨, 华裔; names and identity; diversity among Chinese speakers | U04 e4 e7 e8 |
| B4U7 | 留白, calligraphy and poetry as cultural products | C04 e6; C03 e9 |
| B4U8 | 说书, 相声 and 气口; an aspect of culture explained to an audience | U04 e9; C04 e5; VCE U2 AOS3 |

### 2.7 The culminating ladder

Each culminating task stands one step above the one before it, and Book 4's tasks rest on Book 1's.

| Unit | Culminating task | Unit | Culminating task |
|---|---|---|---|
| B1U1 | Greeting circle | B4U1 | Unscripted informal conversation (U1 AOS1) |
| B1U2 | Show and tell with a labelled family drawing | B4U2 | Two texts, answered in English and Chinese (U1 AOS2) |
| B1U3 | Class colour survey and report | B4U3 | Group discussion, then a formal email reply to a notice (U2 AOS1) |
| B1U4 | Describe and draw (information gap) | B4U4 | Walking-tour leaflet for visitors (U1 AOS3) |
| B1U5 | Riddle card written and read aloud | B4U5 | Formal job interview (U1 AOS1, formal) |
| B1U6 | Café role-play with a menu | B4U6 | Reflective article from three texts (U2 AOS2) |
| B1U7 | Labelled classroom plan and information gap | B4U7 | Review of a work (U1 AOS3, evaluative) |
| B1U8 | New Year card, 拜年 and a culture share | B4U8 | Three-minute talk on an aspect of culture, with questions (U2 AOS3) |

Cross-book links the authors must keep: B1U2's two family texts in one table → B4U1 step 6 → B4U2's two-text task → B4U6's three texts. B1U2 recites 静夜思 → B4U7's model review is of 静夜思. B1U8 tells the class how Lunar New Year is celebrated in Melbourne → B4U4 explains Chinatown's history to visitors → B4U8 explains an aspect of culture in a talk. B1U1's culture block (family name first) and name card → B4U6 (names and identity).

## 3. Coverage

T = taught in an exercise step; A = assessed in the culminating task (and taught). Generated from the records.

### 3.1 Book 1, F–2 content descriptions × units

| Code | U1 | U2 | U3 | U4 | U5 | U6 | U7 | U8 | T units | A units |
|---|---|---|---|---|---|---|---|---|---|---|
| VC2LC2E01 | A |  |  |  | T |  |  |  | 2 | 1 |
| VC2LC2E02 | T |  | A |  | T |  |  |  | 3 | 1 |
| VC2LC2E03 | A | T | T | T |  | T | T |  | 6 | 1 |
| VC2LC2E04 |  |  | A |  | A |  |  | A | 3 | 3 |
| VC2LC2C01 | A | T | A | T | T | T | T | T | 8 | 2 |
| VC2LC2C02 | T | A | A | T | T | A | T |  | 7 | 3 |
| VC2LC2C03 | T | T | T | A | T | A | A | T | 8 | 3 |
| VC2LC2C04 |  |  |  | T |  | A |  |  | 2 | 1 |
| VC2LC2C05 | A | A | A | A | A |  | A | A | 7 | 7 |
| VC2LC2U01 | T | T | A |  | T |  |  | T | 5 | 1 |
| VC2LC2U02 |  | A |  | T |  | T | T |  | 4 | 1 |
| VC2LC2U03 | T | T | T | T | T | T | A | T | 8 | 1 |
| VC2LC2U04 | T | A | T | A | A | T | A | T | 8 | 4 |
| VC2LC2U05 | A | T | T | T |  | T | T | A | 7 | 2 |
| VC2LC2U06 | T |  |  |  |  | A |  | A | 3 | 2 |

Every one of the 15 content descriptions is taught in at least two units and assessed in at least one.

### 3.2 Book 1, achievement standard sentences and their evidence

| AS | Sentence (opening words) | Culminating evidence |
|---|---|---|
| AS1 | By the end of Level 2, students identify the … | U3 |
| AS2 | They compare these sounds and tones with other languages, … | U1, U6 |
| AS3 | They explore Chinese through play, first imitating sounds and … | U1, U3, U6 |
| AS4 | They recognise that Chinese is represented by Hanzi and … | U2, U7 |
| AS5 | They develop and expand their vocabulary, from simple sounds … | U3, U5 |
| AS6 | They expand their repertoire of Chinese words and phrases … | U2, U4, U5, U8 |
| AS7 | Students identify familiar words and phrases to obtain meaning … | U4, U6 |
| AS8 | They begin to explain their understanding of the features … | U5, U7 |
| AS9 | They start to develop written competence by copying frequently … | U2, U5, U7, U8 |
| AS10 | They respond to texts using frequently used words, phrases … | U1, U2, U3, U4, U6 |
| AS11 | They apply their understanding of some of the conventions … | U7, U8 |
| AS12 | They use common grammatical structures to create their own … | U2, U3, U4, U5, U7, U8 |
| AS13 | Students explore and recognise the influence of culture on … | U1, U8 |
| AS14 | They recognise that Chinese is spoken in communities and … | U6, U8 |

### 3.3 Book 4, Level 9–10 content descriptions × units

| Code | U1 | U2 | U3 | U4 | U5 | U6 | U7 | U8 | T units | A units |
|---|---|---|---|---|---|---|---|---|---|---|
| VC2LC10C01 | A | T |  | T | A | T |  | A | 6 | 3 |
| VC2LC10C02 |  |  | A |  |  |  | T | T | 3 | 1 |
| VC2LC10C03 | T | A | T | A | T | A | A | T | 8 | 4 |
| VC2LC10C04 | T | A | T | T | A | T | A | A | 8 | 4 |
| VC2LC10C05 | T | A | A | A | T | A | A | A | 8 | 6 |
| VC2LC10U01 | A | T |  |  | A | T | T | A | 6 | 3 |
| VC2LC10U02 | A | A | A | A | T | T | T | T | 8 | 4 |
| VC2LC10U03 | T | T | A | T | T | T | A | T | 8 | 2 |
| VC2LC10U04 |  |  |  | A |  | A |  | A | 3 | 3 |

Every one of the 9 content descriptions is taught in at least two units and assessed in at least one.

### 3.4 Book 4, achievement standard sentences and their evidence

| AS | Sentence (opening words) | Culminating evidence |
|---|---|---|
| AS1 | By the end of Level 10, students contribute to … | U1, U3, U5, U8 |
| AS2 | They interpret texts by identifying and evaluating information, ideas … | U2, U6, U7 |
| AS3 | They show understanding of how features of language can … | U2, U3, U7, U8 |
| AS4 | They create texts, selecting and manipulating language for a … | U2, U3, U4, U6, U7 |
| AS5 | They apply and use complex sentences and structures to … | U1, U3, U5, U6, U8 |
| AS6 | They use a variety of tenses to sequence events … | U1, U4, U6 |
| AS7 | They select and use a variety of Hanzi appropriate … | U2, U4, U7 |
| AS8 | Students incorporate the features, conventions and phrasing patterns of … | U1, U5, U8 |
| AS9 | They demonstrate understanding of the conventions of spoken and … | U3, U4, U5, U8 |
| AS10 | They apply their knowledge of Hanzi form and function, … | U2, U6 |
| AS11 | They analyse Chinese texts using metalanguage. … | U7 |
| AS12 | They reflect on their own cultural perspectives and identity, … | U6, U8 |

### 3.5 Book 4, VCE Units 1–2 outcome types

C = the unit's culminating task takes this form; P = practised in a step.

| VCE outcome type | U1 | U2 | U3 | U4 | U5 | U6 | U7 | U8 |
|---|---|---|---|---|---|---|---|---|
| U1 AOS1 | C |  | P |  | C |  |  |  |
| U1 AOS2 | P | C |  | P | P |  |  |  |
| U1 AOS3 |  |  |  | C |  |  | C |  |
| U2 AOS1 |  | P | C | P | P |  |  |  |
| U2 AOS2 |  |  |  | P |  | C |  |  |
| U2 AOS3 |  | P |  | P |  |  |  | C |

All six outcome types of Units 1–2 are culminating tasks, and each is either practised in at least one other unit or is the culminating task of two units (Unit 1 AoS3). The interpersonal spoken form appears twice (B4U1 informal, B4U5 formal) and the written presentational form twice (B4U4 informative, B4U7 evaluative), each time one step harder.

### 3.6 Book 4, text types and writing styles

R = read or heard, P = produced. Types named as in the VCE list.

| Unit | Read or heard | Produced | Writing style |
|---|---|---|---|
| B4U1 | conversation (dialogue); personal narrative | conversation; plan; informal letter (take-home) | personal |
| B4U2 | article; news report; radio news | note/message; chart/table | informative |
| B4U3 | conversation (discussion); public notice | report (minutes); email | persuasive |
| B4U4 | narrative; leaflet; audio guide | invitation; interview record; brochure and itinerary | informative |
| B4U5 | advertisement; formal letter | personal profile (résumé); role-play (interview); email; advertisement (take-home) | personal, persuasive |
| B4U6 | essay; personal story; reader's letter | interview; article | evaluative, personal |
| B4U7 | narrative; review | story or poem; review | imaginative, evaluative |
| B4U8 | script of a speech; notice; storytelling | script of a talk; report (peer evaluation) | informative, persuasive, evaluative |

Of the 21 VCE text types, 18 are read or produced in Book 4 (advertisement, article, brochure, chart/table, conversation, email, interview, invitation, letter formal and informal, note/message, personal profile, plan/itinerary, public announcement/notice, report, review, role-play, script of a speech, story); 15 are produced. Not used: biography, blog, journal entry. Book 1 already has a diary (B1U8); Books 2–3 should carry journal entry and blog, and biography fits B3U5 (stories and legends) or B3U4. All five writing styles are produced.

### 3.7 No template

No two units of a book share a sequence of exercise kinds (checked by the generator).

| Unit | Items | Kind sequence |
|---|---|---|
| B1U1 | 10 | listen_point → listen_point → match → choose → write_sentence → true_false → translate → ask_answer → draw_label → speak |
| B1U2 | 10 | listen_point → listen_answer → find_radical → match → choose → read_answer → ask_answer → draw_label → write_sentence → speak |
| B1U3 | 10 | listen_point → match → listen_answer → write_sentence → choose → read_answer → translate → ask_answer → write_sentence → speak |
| B1U4 | 10 | listen_point → match → choose → fill_blank → choose → read_answer → translate → ask_answer → draw_label → speak |
| B1U5 | 11 | listen_point → find_radical → listen_answer → choose → fill_blank → read_answer → translate → reorder → ask_answer → write_paragraph → speak |
| B1U6 | 10 | listen_point → listen_answer → find_radical → choose → fill_blank → read_answer → read_answer → translate → ask_answer → speak |
| B1U7 | 10 | listen_point → find_radical → match → choose → write_sentence → read_answer → translate → ask_answer → draw_label → speak |
| B1U8 | 9 | listen_point → match → find_radical → fill_blank → reorder → read_answer → ask_answer → write_paragraph → speak |

| Unit | Items | Kind sequence |
|---|---|---|
| B4U1 | 9 | listen_answer → match → read_answer → choose → write_sentence → read_answer → ask_answer → write_paragraph → speak |
| B4U2 | 10 | listen_answer → match → choose → translate → read_answer → write_sentence → ask_answer → speak → read_answer → write_paragraph |
| B4U3 | 9 | read_answer → match → listen_answer → write_sentence → translate → read_answer → ask_answer → write_sentence → write_paragraph |
| B4U4 | 10 | reorder → match → listen_answer → fill_blank → read_answer → write_paragraph → translate → ask_answer → draw_label → write_paragraph |
| B4U5 | 9 | read_answer → match → listen_answer → write_sentence → read_answer → write_paragraph → ask_answer → speak → write_paragraph |
| B4U6 | 8 | read_answer → listen_answer → match → fill_blank → read_answer → ask_answer → write_sentence → write_paragraph |
| B4U7 | 9 | listen_answer → match → read_answer → write_sentence → read_answer → translate → ask_answer → write_paragraph → write_paragraph |
| B4U8 | 10 | listen_answer → match → choose → reorder → read_answer → write_sentence → translate → ask_answer → speak → write_paragraph |

Book 1 opens every unit with a listening action on purpose (the F–2 band description: learners "first engage with the language and culture through listening, speaking and action-related learning activities"); the action differs each time (point, act, sign numbers, guess animals, follow instructions). Book 4 openings vary with the unit's text.

## 4. Text changes required

All new Chinese goes to the language agent. Listening scripts are teacher-side (no audio is published) and are printed in the teacher notes, not on the student page.

| Unit | Change | Why |
|---|---|---|
| B1U2 | Use 小红的家 (now extension reading) as a core second passage in step 6 | Key information in a variety of texts (VC2LC2C03); first step of the two-text thread |
| B1U6 | Add a small picture menu (about eight items, unit palette, no prices) | A non-story text for locating information; stimulus for the café role-play |
| B1U8 | Add a model New Year card (three or four lines) | Model of the culminating text type and its conventions (VC2LC2C05 e3; AS11) |
| B4U1 | 王老师的两条路 used as a core second text; phone-message listening script (about 120 characters) | First two-text step (VCE U1 AOS2 KS3); exact details in English |
| B4U2 | Text B: newspaper short report on the same viral picture (150–180 characters); school radio script (about 150) | Two texts on one subtopic for the interpretive culminating task (VCE U1 AOS2) |
| B4U3 | Student council notice (120–150 characters); voice-message script (about 150) | The stimulus a Unit 2 AoS1 reply answers; notice text type |
| B4U4 | Heritage leaflet (130–150 characters, checkable facts or a generic place); museum audio-guide script (about 150, numbers consistent with the culture block) | Layout model and stimulus for the leaflet; leaflet-to-new-text-type step |
| B4U5 | Job advertisement (80–100 characters); voicemail script (about 120) | The letter answers an advertisement students never see; stimulus for the interview |
| B4U6 | Reader's letter with the opposing view (130–150 characters); 我有两个名字 excerpt as a core passage; radio-talk script (about 150) | A third perspective to evaluate (VC2LC10C03 e2; VCE U2 AOS2); current item 16 already answers an unprinted letter |
| B4U7 | Model review of 静夜思 (130–150 characters); a landscape painting with 留白 (picture list) | Model of the review text type and evaluative style; link to B1U2 |
| B4U8 | Speech-contest notice (100–120 characters); 说书 opening script (about 120) | Sets audience, purpose and criteria for the Unit 2 AoS3 talk |

No 课文 is rewritten and no unit theme changes: every theme carries its outcomes. B4U8 keeps its speech 课文 (why I learn Chinese) as the model of the form, while its culminating talk must be on an aspect of culture.

## 5. Instructions for the authors (book-wide)

**Both books**

1. The records are teacher-side. No code, standard, outcome or curriculum explanation appears in the student book; the essential question, learning intentions and success criteria do not print as such. Success criteria may be reworded into the unit's 我会 statements.
2. The exercise path is a design, not a script. Keep its steps, order and reasons; write the Chinese, the items and the answers. You may merge two adjacent steps into one item or split one into two, but do not drop a step that is the only T or A for a code in §3 without re-running the generator.
3. No template. Kinds, number and order follow the path; the current 18 (Book 1) and 16 (Book 4) items per unit are replaced. Keep the exercise block to about four to six printed pages.
4. Every item that builds on an earlier item in the same unit names it (第N题) and carries `follows`. Items that build on an earlier unit or book say so only in the teacher note.
5. Stages run notice → practise → understand → guided use → freer use, without going back. In Book 4 the first reading of a unit's own text is "notice", focused language work is "practise", and work on a second or new text is "understand". The exercise reviewer's pairing of purpose to stage (ED4) and its one-item-per-purpose rules (ED3, ED5) were template rules; the plan retires them. Use the purpose codes as given in the records.
6. Take-home weeks are rebuilt from `take_home_intent`: still two tracks of five days, done without a Chinese-speaking adult, but pulling the same way as the unit.
7. John's standing wording rulings hold: 把你的教室画出来 (LEDGER-0052), 哪个班 (LEDGER-0073), short textbook instructions without marking language on the student page (LEDGER-0121); 小红 is 15 in B4U5 (E58); the blue card (E59). The language agent's naturalness verdict outranks any wording in the records.
8. Characters stay as `character_progression_v2.json` fixes them. New texts use only characters legal for the unit; anything outside the palette appears as Pinyin with a picture.
9. Facts in new texts must be checkable or the place made generic. Keep numbers consistent across a unit (culture block, scripts, leaflet).

**Book 1**

10. Oral first, then reading, then writing; playful and concrete. Every unit opens with a listening action and ends with a spoken culminating task.
11. Writing climbs in fixed steps across the book: trace and copy (U1) → label (U2) → copy and change one word (U2–U4) → three or four modelled sentences (U5 riddle, U7 plan, U8 card). No free writing in Book 1.
12. Every instruction stays one short line inside the Band 1 instruction lexicon (LEDGER-0021) with Pinyin and English. Every new word on an exercise page carries Pinyin.
13. Each culminating task uses the one before it (see the builds_on field); keep those links visible in the teacher notes.
14. 它 arrives in U5 (U4 describes 他 or 她); 吗 arrives in B2U7, so Book 1 questions use 是不是, 有没有 and V-not-V; loan words (咖啡, 可乐), 福 and 倒 are heard and shown as Pinyin with pictures.
15. Each culture block names one comparison with the learner's own context (J6); the records tie each to a step.

**Book 4**

16. New characters are for application, not foundation (John, O17). They are met first in reading (the 课文, second texts, listening scripts), their meaning is predicted from components and context in one "predict, then check" step per unit (VC2LC10U02; never `find_radical`, which Band 4 does not use), and they are used in the unit's writing for a purpose. No 抄写, no 看拼音写汉字, no fill-in drills on new words, no take-home day of "每个字写三遍". The 我会 statement about writing thirteen characters goes.
17. Every writing task states its context, audience, purpose, text type, writing style and length in characters. Every speaking task states its audience and time.
18. Answers in English use `questions_en`; two- or three-text tasks use `read_answer` with `passages`, each labelled (文章, 新闻, 通知, 读者来信 …).
19. Teacher keys follow the examiners' reports: list every point a full answer needs, exact numbers and times, full sentences for Chinese answers, paraphrase not copying in replies, the date at the head of an email, register suited to the reader, homophone checks (名字/名子, 在/再, 的/得).
20. Book 4 stays at Levels 9–10 (J1) and takes VCE Units 1–2 forms at that language level: texts of about 80–200 characters for interpretive tasks, culminating writing of 100–300 characters, talks of about three minutes.
21. The extension readings stay extension unless a record moves one into the core (B4U1, B4U6). The current items 12–16 in every unit (translate, discuss, talk, two paragraphs) are replaced by the path.

**Constraints the records work around (for John's attention)**

- VCE Unit 1 AoS1 describes an informal, personal exchange; B4U5's formal interview stretches it through key knowledge 5 (expectations by age and status), as a bridge to the Units 3–4 role-play and interview.
- Of Book 4's 152 new characters, 54 are on the VCE Second Language character list (plan §1). The progression is fixed, so the records do not act on this.
- The site's wording of VC2LC10U01 differs slightly from the sequence document (the site adds "to" before "respond"); the records quote the sequence document, as `vc2_chinese_f10.json` holds it.
