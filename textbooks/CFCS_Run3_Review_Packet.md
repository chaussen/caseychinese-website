# Run 3 review packet · exercise design (19 Dec 2026)

For John. Everything here is provisional until you sign it.

## What you raised
B1U1 items 10 and 16 asked the same questions in different strands; items 9 and 16 were close; the same pattern ran on through the books (O7, O9, O10). Cause: each unit's exercise set was built by adding items to reach a count, and no reviewer read the set as a whole (`_run2/DECISION_LOG.md` E31).

## What changed
- **A fourth reviewer.** `CFCS_Exercise_Design_Reviewer.md` and `exercise_check.py`. Every item now states its purpose (shown in the teacher key), its skill (听说 or 读写), and, where it builds on an earlier item, which one (第N题). The check fails a unit when a question is asked twice anywhere in the unit (exercises, 课文 questions, 拓展阅读, extension writing, take-home), when the order goes backwards, or when listening and speaking fall below one third of the items. Joint Gate §10; gate status field `exercise_design`.
- **All 32 units redesigned.** Same item counts, same core and L split, same open share. Each unit runs notice → practise → understand → guided use → freer use. The second interview became one interview followed by a write-up or a talk to the class (new kind `speak`, 说一说). Real listening items with teacher-only scripts. B3–B4 translation items now print their English (they printed nothing before).
- **B1U1 now:** 13 asks a partner 你叫什么名字？你姓什么？你是不是中国人？; 16 writes three sentences about that partner; 17 introduces the partner to the class. 你叫什么名字 appears once in the exercises (it used to appear in seven items).
- **A back-matter bug fixed.** The 复习 recycle-word lists had included words a unit never uses.
- **Book 4** is no longer held (LEDGER-0326, your words).

## Who read it
Authors: one Opus session per book. Then, none of them authors: 8 Opus readers (language and design, per book) → fix sessions → 4 Opus rereads → 1 Opus delta check. All four books pass language, structure, pedagogy and exercise design on the committed hashes (`CFCS_R6_Gate_Status.json`). Changed strings: `_run2/changed_strings_run3.jsonl`. Reader notes: `_run2/run3/`.

## For you to decide (none blocks publication)
1. Each book still uses one item template in all eight units, and the early items do not get harder from unit 1 to unit 8. Changing that means changing item kinds or counts.
2. Book 3 no longer has draw-and-label; its radical item moved to L. Book 4's English-to-Chinese item is now spoken in every unit, so it has no written one.
3. The ladder counts every 写一写 item as open, copying included (real open share in B1 is about 22%).
4. 第15题 (exercises) and 第十五题 (take-home) styles; 吧 and 才 in B2 before a 课文 models them; 首先/例如 in B4 with no 课文 model.
5. Signing: the run-3 strings, the new reviewer and Gate §10, and the earlier LEDGER-0204/0206 items.

## Run 3b · take-home (same day)
You asked: "Review take-home too". The exercise-design reviewer now covers take-home (§9, checks TH1–TH7). All 64 weeks (4 books × 8 units × 2 tracks) were redesigned: each day has a purpose, each track builds day 1 → day 5, nothing is set twice in a week or set again from class, and day 5 is the child's own talk or text. B2–B4 front matter no longer promises recordings. Independent Opus readers found 22 more problems; all were fixed and a final independent check passed all four books. Left for you: `_run2/DECISION_LOG.md` E41 (祝你 vs 祝您 in the B3U8 课文, 拓展阅读 set as homework, a few days that need someone at home to talk to, 19 characters on B4 day 1).

## Book 1 design render (same day)
`textbooks/design/`: Book 1 in full (265 A4 pages, HTML and PDF) with 115 labelled picture placeholders; `book1/PROMPT_PACKAGE.md` and `illustrations/prompts.csv` hold a ready prompt for every picture and 8 character sheets; drop `images/<id>.png` in and re-run `python3 textbooks/design/render_design.py` to swap. No pictures were generated (no image tool here). For you: the B1U3 blue card (`_run2/DECISION_LOG.md` E44).
