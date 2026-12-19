# John's observations on the books — intake log

Every observation John makes about the books, in any chat or channel, is written here the same day with a locator and a status, so that no reviewer can miss it (CFCS_Pedagogy_Reviewer.md §6). A reviewer reads this file before starting. The pedagogy side of the gate cannot sign `PASS` while an observation in its lane is `open`.

Status values: `open`, `fixed (unsigned)`, `fixed (signed)`, `answered` (no change needed, reason given), `not applied` (reason given).

| ID | Date | Where John said it | Locator | Observation (John's words where available) | Lane | Status |
|---|---|---|---|---|---|---|
| O1 | 18 Dec 2026 | claude.ai chat "Chinese textbook review pipeline" | B1U1 text and review | "book1 first text - is it a conversation or monologue or just a paragraph? feels like a conversation, but 你会说什么中文 is definitely not something on lesson 1, book 1. similar issues with other texts." | pedagogy | fixed (unsigned), run 2: B1U1 课文 rewritten as one meeting; the review block holding 你会说什么中文 removed; 15 other texts fixed for form (see `_run2/changed_strings.jsonl`) |
| O2 | 18 Dec 2026 | same chat | B4 vs B1 | "book4 is meant to be significantly harder from text to exercise in relation to book1 … it spans three year levels, up to year 10" | structure / ladder | fixed (unsigned), ladder run of 19 Dec (B4 16 items, 44% open, four authentic text types) |
| O3 | 19 Dec 2026 | 学校 channel | B1U1 | "the lesson 1 text still has the same issue i raised … i need to know why QA didn't find it or more importantly which agent should be responsible" | pedagogy | answered: no role owned form or level; this file and CFCS_Pedagogy_Reviewer.md are the fix |
| O4 | 19 Dec 2026 | 学校 channel | B1U1 review | "how can lesson 1 have revision content? address that with the new reviewer" | pedagogy (D14) | fixed (unsigned), run 2: block removed; `r5_check.py` and `validate_governance.py` now fail any review block in B1U1 and any review of current-unit characters, recognise row included |
| M1 | 19 Dec 2026 | `manual_audit.txt` item 1 | B1 front matter | 支持字 / 书上跟你说话的字 sound odd | structure | fixed (unsigned) before run 2: now 带拼音的字 and 书上叫你做什么的字 |
| M2 | 19 Dec 2026 | item 2 | B1U1 review find_task, other units | "在这一页找一找…人" is not a fair question; same in unit 2 and others | pedagogy | fixed (unsigned): B1U1 task removed with its review block; U2–U8 tasks look in the previous unit's characters |
| M3 | 19 Dec 2026 | item 3 | every 课文 | the end of each 课文 must be obvious | structure | fixed (unsigned): the reader prints 课文完 · End of text |
| M4 | 19 Dec 2026 | item 4 | B1U1/U6 reorder | encoded characters ['名字 in the PDF | structure | fixed (unsigned): 0 in the current reader |
| M5 | 19 Dec 2026 | item 5 | i_can closing line | "我最喜欢这一课：" — what is the student meant to write? | structure | fixed (unsigned): now 这一课里，我最喜欢的一个字是＿＿。 |
| M6 | 19 Dec 2026 | item 6 | B1 写一写 | repeats earlier single-character work; should ask for whole sentences | structure | fixed (unsigned), run 2: in all eight B1 units the 写一写 item now asks questions answered in whole sentences, with sample answers |
| M7 | 19 Dec 2026 | item 7 | B1 listening/speaking items | listening and speaking items need pinyin | structure | fixed (unsigned): ask_answer and translate items carry pinyin |
| M8 | 19 Dec 2026 | item 8 | take-home | "听课文录音" is impossible without recordings | structure | fixed (unsigned): no listening-to-a-recording task remains (录下来 tasks ask the child to record themselves) |
| M9 | 19 Dec 2026 | item 9 | all books | more exercises, in class and at home | structure | fixed (unsigned): B1 18, B2 15, B3 15, B4 16 per unit |
| M10 | 19 Dec 2026 | item 10 | all books | vocabulary is the strong part; texts and exercises should catch up | structure (vocabulary coverage) | open: texts now have one clear form; vocabulary-in-text coverage is unchanged from baseline (B1 19, B2 24, B3 18, B4 64 words absent from their 课文) |
| M11 | 19 Dec 2026 | 学校 channel | front matter, all books | "书上叫你做什么的字 is very mouthy. also 写给学生 and all its content need better language, headings. try to follow what real textbooks may use in china for students" | language | fixed (unsigned): headings now 致同学们 / 题目里的字 / 怎样用这本书 (supersedes the M1 wording); the four letters rewritten in textbook register with all facts kept (B3 now states 11 write + 8 recognise a unit, matching its English; B4 states 104/13); pinyin 0/0, all validators 0 |
