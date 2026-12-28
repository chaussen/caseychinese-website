# Curriculum and progression review: Books 1 and 4 (run 4)

Reviewer: curriculum and progression reviewer (contract `CFCS_Curriculum_Reviewer.md`, this folder), first run. Independent: did not write the spine, the records or either book. Model: Opus 5.5 (claude-opus-5-5). 20 Dec 2026.

Read: `work_b1/textbooks/content_b1.json` and `vcaa/units/b1u01–08.json`; `work_b4/textbooks/content_b4.json` and `vcaa/units/b4u01–08.json`; both author reports; the spine; the plan; `vc2_chinese_f10.json`, `vc2_elaborations.json`, `vce_chinese_sl.json`, `vce_sl_task_forms.md`; John's observations and wording rulings. Every exercise item of both books was read beside its `exercise_map` entry and the text of each cited elaboration. No file was edited.

Findings: `curriculum.jsonl` (31: **A 1, B 18, C 12**).

## Verdict

| Book | Machine checks | Judgement | Side |
|---|---|---|---|
| Book 1 | C1–C5, C7, C8 clean | 0 A, 8 B, 4 C | **Not yet**: no blocker; eight B to fix or answer |
| Book 4 | C1–C8 clean | 1 A, 10 B, 8 C | **Fail** until B4U3 item 3 is fixed; ten B to fix or answer |

Both rewrites are a real upgrade. Book 4 in particular now takes the VCE Units 1–2 forms in earnest: notices, voice messages, a flawed draft to repair, two- and three-text tasks answered in English and Chinese, a formal interview, a leaflet, a review and a talk with questions, each with stated audience and length. The weaknesses are in the joins: some cited elaborations are not taught, a few culminating tasks do not yield the evidence the records claim, and each book still repeats a few moves.

## 1. Machine checks (C1–C8)

Run in the copy that holds each book.

| Check | Book 1 (`work_b1`) | Book 4 (`work_b4`) |
|---|---|---|
| `vcaa_check.py 1` / `4` (V1–V7) | 0 fail, 0 advisory | 0 fail, 0 advisory |
| `exercise_check.py --book N` (ED13 and the rest) | 0 fail, 0 advisory | 0 fail, 0 advisory |
| Cross-copy runs | `vcaa_check 4` in `work_b1` fails V4 ×8; `vcaa_check 1` in `work_b4` fails V4 ×8: each copy holds the other book's old content (expected) | |

## 2. Coverage is real (C9, C10)

At least three entries per unit sampled; most units were read in full. Verdict per cited elaboration: **M** met, **P** partial, **N** not met.

| Unit | Item · cited | Verdict and reason |
|---|---|---|
| B1U1 | 2 · U01/e2, U01/e5, E02/e4 | M: tone arms, then circle the syllable heard |
| | 4 · E01/e8 | M: sort into Hanzi, Pinyin, English and say what told them apart |
| | 9 · U05/e1, U05/e4, U04/e3 | M for family name first and 老师 for Ms; P for U04/e3 (question-word placement is only implicit in 你姓什么) |
| | 12 · C05/e7, U05/e3, E01/e1, E03/e1, C01/e4 | M for the first three; **N** for E03/e1 (no song) and C01/e4 (no time-of-day greeting) |
| B1U2 | 2 · U02/e2 | M: the light second syllable in kin words |
| | 3 · U03/e1 | M: 女 in female kin characters |
| | 4 · U05/e10 | **N**: Aboriginal terms of respect never come up |
| | 7 · C03/e2 | M; the spine's "one table" is only in the teacher note (C) |
| B1U3 | 1 · E04/e2, C01/e2, E03/e5 | M: number signs, groups of that size |
| | 3 · U01/e3 | M: 红色/黄色, 绿色/蓝色 by ear |
| | 4 · U04/e2, U03/e3 | M for tracing; **N** for U03/e3 (plasticine, sand) |
| | 7, 8 · E04/e7, U05/e7 | M for colours compared with team colours; **N** for U05/e7 (First Nations symbols, flags) |
| B1U4 | 2 · U03/e2, C04/e6 | M: pictographs; 大 and 小 made with the body |
| | 3 · U02/e1, U02/e3 | M: 目 and 眼睛, syllables with meaning |
| | 6 · C03/e2 | M, but the core item needs the optional extension reading (B) |
| | 8 · U04/e8 | M: V-not-V questions against English questions |
| B1U5 | 1 · E01/e5, E02/e6 | M |
| | 4 · U01/e4 | M: 妈/马 |
| | 8 · U04/e7 | M: 我爱妈妈 / 妈妈爱我 |
| | 9 · E04/e5, C03/e5 | M: zodiac race heard, cards ordered |
| B1U6 | 2 · C04/e1, e2, e7 | M: loan words by ear, café set-up, other languages |
| | 3 · U03/e4 | M: chopsticks and ⺮ |
| | 7 · C03/e6, U06/e2, U06/e4 | P: a menu is a label-type text; Chinese in Australia only through the café frame |
| | 11 · C02/e2, C04/e2 | M as a task; the checklist omits the loan word, the only assessment of C04 in the book (B) |
| B1U7 | 1 · E03/e2, C01/e1, E03/e6 | M: instructions, charades |
| | 7 · U05/e2, U05/e1 | M: 上课 routine compared with here |
| | 9, 10 · C05/e2, C05/e1 | M for labels; P for e2 (classroom displays of classroom language) |
| | 11 · C03/e3 | P: the listener places stickers rather than choosing a picture |
| B1U8 | 3 · E04/e6, U01/e4, U03/e1 | M for U01/e4; **N** for U03/e1 (no shared pictograph in a homophone item) |
| | 4 · E04/e6, U01/e4, U03/e1 | M for U03/e1; **N** for U01/e4 (no homophone in a radical item): the step-3 split copied both items' codes |
| | 5 · U04/e9 | M: 我今年八岁了, no 是 |
| | 10 · C05/e3, E04/e6 | M: New Year card from a model |
| B4U1 | 1 · C03/e1, U01/e8 | M: exact details from a phone message, in English |
| | 4 · C01/e1 | M: starters and fillers by function |
| | 5 · U02/e5 | **N**: question forms, not tense in a journal |
| | 8 · C01/e2, U01/e1 | M for e2; **N** for U01/e1 (peer interview, no status) |
| | 9 · U01/e6, U02/e5 | M for e5; **N** for U01/e6 (no recording) |
| B4U2 | 3 · U03/e1, U03/e2 | M: paragraph functions of an article |
| | 4 · C04/e1 | M: precise English for 逐条核对, 软广告 |
| | 7 · U02/e1, C05/e4 | M: one fact for three readers, 和/与 |
| | 9 · C05/e5 | P: no visual display |
| B4U3 | 3 · C02/e2 | **N as keyed**: the key contradicts the elaboration (A) |
| | 5 · C04/e2 | M exactly (足下留情, 小草常青 is the elaboration's own example) |
| | 10 · C04/e7, C04/e3 | P: 面子 not involved; no inclusive-language choice |
| | 12 · VCE U2 AoS1 KS2–KS4, KK4 | M: answers both questions, rhetorical question, layout |
| B4U4 | 1 · C03/e7 | M: 秦始皇-era history |
| | 2 · U02/e3 | M exactly: kinds of simplification |
| | 8 · C04/e5, C04/e8 | P: explains place terms, not values or everyday texts |
| | 12 · C05/e6 | P: brochure form met; First Nations Country only through the acknowledgement line |
| B4U5 | 5 · U01/e1, U02/e1 | M: friend-to-manager register |
| | 6 · U02/e1 | P: near-synonyms, not formality |
| | 8 · C03/e4 | M: 科举, 高考 and ATAR compared |
| | 11 · VCE U1 AoS1 KK5, KS7, KS9 | M: status, address, polite decline |
| B4U6 | 4 · U04/e8, U04/e2 | M: regional words for the same thing |
| | 6 · U03/e4 | M exactly: 的 relative clauses |
| | 7 · C03/e2, C03/e3 | M: three texts, three views, evaluated |
| | 8 · C04/e7 | M exactly: which questions to avoid |
| B4U7 | 1 · U01/e9 | M: rhyme and pause |
| | 4 · C05/e7, U03/e6 | M exactly: 人山人海 against 人很多 |
| | 7 · C04/e1 | M: which translation keeps the feeling |
| | 8 · C02/e3, C03/e9 | M: 你说得对，不过……, songs compared |
| B4U8 | 1 · U01/e9, C04/e9 | M for e9 of U01; **N** for C04/e9 (relationships, values) |
| | 3 · U02/e7 | P: sequence connectives in a talk, not procedural text with 既然/即使 |
| | 6 · U04/e9 | M exactly: an Acknowledgement of Country in Chinese |
| | 12 · C02/e3 | M exactly |

**Assessed is real (C10).** Two Book 1 codes are assessed in one unit only, and that unit's checklist does not name them: VC2LC2C04 (U6, loan word) and VC2LC2U03 (U7, explaining a label). V5 passes; the evidence would not. Both are one-line checklist fixes (B). Every other single-unit assessment (E01 U1, E02 and U01 U3, E03 U1, U02 U2) is named in its checklist.

Six Book 1 entries carry no elaboration at all (measure-word and place-word items; C).

## 3. Achievement-standard evidence (C11)

**Book 1.** Every sentence has a culminating task with a checklist a teacher could record, except as noted.

| AS | Evidence (unit) | Judgement |
|---|---|---|
| AS1 sounds, tones, intonation by listening | U3 | **Thin** (B): one sound-alike colour pair after the report; tones and intonation are in no checklist |
| AS2 compare with other languages; influence | U1, U6 | Thin: U1 hello in another language is checked; U6's loan word is not (B, with C04) |
| AS3 imitate, then formulaic responses | U1, U3, U6 | Sound |
| AS4 Hanzi and Pinyin matched with words, images | U2, U7 | Sound |
| AS5, AS6 vocabulary, modelled sentences | U2–U5, U8 | Sound |
| AS7 familiar words in multimodal texts | U4, U6 | Sound (listener draws; menu) |
| AS8 explain features, simple metalanguage | U5 (why 条), U7 | U5 sound; U7 needs its checklist line (B) |
| AS9 copy, then produce with support | U2, U5, U7, U8 | Sound |
| AS10 respond to texts | U1–U4, U6 | Sound |
| AS11 conventions of written Chinese | U7 (田字格), U8 (card) | Sound |
| AS12 own simple texts from cues | U2–U5, U7, U8 | Sound |
| AS13 culture, language and identity | U1 (您/老师好), U8 (拜年) | Sound |
| AS14 Chinese in communities here and worldwide | U6, U8 | U8 sound (one fact here or elsewhere); U6 only through setting |

**Book 4.**

| AS | Evidence (unit) | Judgement |
|---|---|---|
| AS1 extend interactions, unfamiliar contexts | U1, U3, U5, U8 | Sound: informal → group → formal → audience questions |
| AS2 interpret, evaluate perspectives | U2, U6, U7 | Sound (U2 validity weakened, B) |
| AS3 language features and audience | U2, U3, U7, U8 | Sound |
| AS4 create texts for contexts and audiences | U2, U3, U4, U6, U7 | Sound |
| AS5, AS6 complex structures; tenses and cohesion | U1, U3–U6, U8 | Sound |
| AS7 Hanzi appropriate to context | U2, U4, U7 | Sound |
| AS8 features of spoken Chinese, fluency | U1, U5, U8 | Sound |
| AS9 conventions, formal and informal | U3, U4, U5, U8 | Sound |
| AS10 Hanzi form and function to predict meaning | U2, U6 | **Not evidenced** (B): neither culminating task asks for prediction |
| AS11 analyse texts with metalanguage | U7 | Sound (描写, 比喻, 押韵, 留白 with evidence) |
| AS12 reflect on identity; how learning Chinese changes ideas | U6, U8 | **Half** (B): the second clause is in no task |

## 4. Book 4 and VCE Units 1–2 (C12, C13)

**Outcome types in authentic form.**

| Outcome | Culminating | Authentic form? | Practised elsewhere |
|---|---|---|---|
| U1 AoS1 interpersonal spoken | B4U1 informal conversation, 3 min, recorded; B4U5 formal interview, 3–4 min | Yes: turn-taking, question forms, checking meaning, self-correction; status and address in U5 | U3 item 7, U8 item 10 |
| U1 AoS2 two texts, Chinese and English | B4U2 items 11–12 | Form yes; **validity weak** (B): item 11's questions are answered in items 5–6 | U1 item 7 |
| U1 AoS3 written presentation | B4U4 leaflet (informative), B4U7 review (evaluative) | Yes; both feature a cultural product or practice, draft then self-correct | U1 item 10 |
| U2 AoS1 written reply to stimulus | B4U3 email to the notice | Yes: answers both questions, rhetorical question, date at head; close to item 11's model (C) | U5 item 12 |
| U2 AoS2 extended response from texts | B4U6 article, three texts | Yes: sources named, paraphrase, term explained, own view | U4 item 7 |
| U2 AoS3 oral on an aspect of culture | B4U8 talk, 3 min, visual, two questions | Yes: audience and criteria from a notice | U4 item 11 |

**Key skills.** Cited and practised across the book, with gaps: U2 AoS2 KS5 and KS7 (self-correction and accuracy in the article), U2 AoS3 KS7 (self-correction in the talk), U1 AoS2 KS7, U1 AoS1 KK3 (idioms) are never practised (C). Self-correction is well built in U1 (items 9, 11, 12) and drafting in U4 and U7, so the fix is a line each.

**Text types and writing styles.** Produced: plan, message, minutes, email (×2), invitation, map with times, leaflet, résumé, article, story or poem, review, talk outline, evaluation; letter and advertisement in take-home. Styles: personal (U1, U6), informative (U2, U4), persuasive (U3), evaluative (U6, U7, U8), imaginative (U7 item 10 only, and that item names no audience or length: B). Blog, journal entry and biography are left to Books 2–3 (C).

**New characters for application.** No copying, 看拼音写汉字, fill-in on new words or 写三遍 day anywhere in Book 4 (checked by search). New words are met in reading and used in the writing tasks. The one remaining foundation-style move is the gloss-matching list (next section).

## 5. Progression (C14, C15)

**Book 1 threads.**

- *Interacting*: greeting circle (U1) → show and tell plus one question (U2) → ask many, report (U3) → describe and draw (U4) → riddle read aloud plus one question (U5) → three-person café role-play (U6) → place-word information gap (U7) → 拜年 with 您 and a culture share (U8). Climbs; U7 reuses U4's form with new grammar (C).
- *Mediating*: 对/不对 on one text (U1) → two texts (U2) → text into chart (U3) → two texts (U4, but the second is the optional extension: B) → match people to animals (U5) → dialogue then menu (U6) → seating plan (U7) → order a diary, read a card (U8). Climbs.
- *Writing*: trace (U1) → label, copy and change (U2) → survey sentences (U3) → label plus two or three frames (U4) → riddle card (U5) → order slip (U6) → label plus three frames (U7) → card (U8). **U4 and U7 do not climb over U2** (B): the same draw–label–frame–speak cluster three times.
- *Pronunciation*: syllables and tones (U1) → light tone (U2) → sound-alike colours (U3) → 妈/马 (U5) → homophone 福倒/福到 (U8). Climbs; tones never reach a checklist (B).
- *Hanzi*: Hanzi/Pinyin/English (U1) → 女 (U2) → pictographs (U4, U5) → 犭, 艹, ⺮ (U5–U7) → 火 (U8) → 田字格 (U7). Climbs.
- *Culture*: 您 and 老师 (U1) → kin terms (U2) → lucky colours (U3) → heart words (U4) → zodiac (U5) → 你吃了没有 (U6) → lesson start (U7) → New Year here and abroad (U8). Climbs, but five units use the same "say it in English" move (B, §6).
- **builds_on**: every link resolves to a real item (checked by script), but about a dozen point at the item of the same kind in the previous unit rather than at the one that prepares the step (B). Examples: U6 item 8 (你吃了没有) "builds on" U5 item 8 (who loves whom); U8 item 2 (where the festival is celebrated) on U7 item 3 (compound words).

**Book 4 threads.**

- *Interacting*: informal conversation (U1) → group discussion that must agree (U3) → formal interview with a request to decline (U5) → audience questions after a talk (U8). Climbs clearly.
- *Interpreting*: one passage with the 课文 in English (U1) → two texts, English and Chinese (U2) → voice message and notice (U3) → audio guide and leaflet (U4) → three opposing texts (U6) → translation that keeps feeling (U7). Climbs.
- *Writing*: plan 80–100 (U1) → group message 80–100 (U2) → email 150–200 (U3) → leaflet 200–250 (U4) → article 250–300 (U6) → review 200–250 (U7). Climbs in length, conventions and style.
- *Pronunciation*: self-correction (U1) → newsreader stress (U2) → numbers by ear (U4) → formal register (U5) → regional words (U6) → rhyme and pause (U7) → 气口 in a talk (U8). Climbs.
- *Hanzi*: **steps back** (B). U1 asks students to find the parts; U5 and U6 print the parts and their meanings in the prompt; U8 has none. The book ends on its most supported form.
- **builds_on**: every link resolves; most name a reason that holds (U5 item 10 builds on U1 item 8's 你的意思是……吗？ "now formal"; U6 item 7 on the U2 two-text task "now three texts"). One weak link (U7 item 8, C).

**Book 4 rests on Book 1.** Visible in the records at nine points: U1 item 2 (女 in B1U2), U1 item 7 (B1U2's two family texts), U1 item 11 (B1U1 greeting circle, B1U3 survey), U4 item 10 (B1U7 labelled plan), U4 item 12 and U8 item 11 (B1U8 culture share), U6 item 12 (B1U1 name card, family name first), U7 item 6 (静夜思, recited in B1U2). All point at real Book 1 items.

**Book 1 moves in older clothes.** Three: the gloss-matching list in five units (B4U1, U2, U4 item 2; U5 item 3; U6 item 2; B), true/false on the 课文 in B4U4 item 1 (B), and the labelled map in B4U4 item 10 (acceptable: it is the leaflet's map, and the record says so).

## 6. No template (C16)

ED13 passes in both books. Read move by move:

**Book 1.** Every unit opens with a listening action and closes with its spoken culminating task, as the spine sets out (F–2 band description). The middle is close to fixed: read the 课文 (UT) → say culture lines in English (MZ) → partner questions (SI) → draw and label (DL) → copy and change (WS) → speak (SP).

| Move | Units |
|---|---|
| "读一读，用英文说一说" culture lines, label 用英文说 | U1, U3, U4, U6, U7 (B) |
| draw–label → frame sentences under it → speak from it | U2, U4, U7 (B) |
| teacher names a word, children point | U2, U6 (C) |

**Book 4.** Units open on their own stimulus (phone message, radio news, discussion text, history text, advertisement and letter, essay, poem and song, storyteller), and the culminating forms differ every unit. Repeats:

| Move | Units |
|---|---|
| match six or seven new words to printed English glosses | U1, U2, U4, U5, U6 (B) |
| explain terms to an English speaker and to a Chinese speaker | U4, U6, U8 (B) |
| "课文……一共七段。每一段是做什么的？从框里选一个" | U2, U8 (B) |
| "老师读两遍" listening, answers in English or Chinese | U1–U8 (accepted: this is the VCE listening form, and the content and answer language vary) |

## 7. No curriculum wording in the student book (C1, C17)

`vcaa_check.py` V1 is 0 in both books. A wider scan of every student-facing string (prompts, stems, questions, options, I-can, take-home, headings; answer notes and scripts excluded) for curriculum, assessment and marking words found nothing: the hits are etymologies ("女 marks a female person"), "tally mark", "mark the teacher" on a plan, "criteria" for a speech contest inside the B4U8 notice, the 高考/ATAR comparison in B4U5 item 8, and "which you recited in Unit 1" (the book's own unit). The I-can lines are the learner's own words, not success criteria. No VCAA, VCE or code anywhere.

## 8. Findings in order of importance

1. **A** · B4U3 item 3: the key puts 你应该 on the blunt side and 你最好 on the polite side; the elaboration it cites (C02/e2) groups them together. Replace the two stems (exact text in the JSONL).
2. **B** · Book 4 Hanzi-prediction thread: a gloss-matching list in five units, stepping back in U5–U6 and absent in U8; and so AS10 has no culminating evidence.
3. **B** · B4U2 culminating Part 1 re-asks what items 5 and 6 answered.
4. **B** · AS12's second clause (how learning Chinese changes ideas) is in no culminating task.
5. **B** · Book 1 repeated moves: five "say it in English" items; three draw–label–frame–speak clusters with no climb from U4 to U7.
6. **B** · Book 4 repeated moves: two-audience term explanations (U4, U6, U8); paragraph-function boxes (U2, U8); true/false (U4).
7. **B** · Book 1 evidence: C04 and U03 assessed in one unit each with no checklist line; AS1 tones never checked.
8. **B** · Mis-cited elaborations in b1u01, b1u02, b1u03, b1u08, b4u01 (the records double as accreditation documents).
9. **B** · Book 1 builds_on links that point at the same slot in the last unit rather than at what prepares the step.
10. **B** · B4U7 item 3 and item 6 key the same image two ways; B4U7 item 10 (the only imaginative task) has no audience or length; B1U4 item 6 needs the optional extension reading.

For John (outside this lane, from the reading): the B4U4 and B4U8 sample acknowledgements name 库林族人; the school may prefer to name the Wurundjeri Woi-wurrung and Bunurong peoples (C).
