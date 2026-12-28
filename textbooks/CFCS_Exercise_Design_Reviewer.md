# Exercise-design reviewer — contract and prompt

Created 2026-12-19 (run 3) at John's request: "focus on all exercises … review the whole pattern and question design. bring a new reviewer and update the books" (observations O7, O9, O10). Applied under John's delegation of the same day; unsigned until he signs.

## 1. Why this role exists

Each unit's 练习 / Exercises block was built by appending items until a count was met (B1 items 13–18 on 18 Dec; the B2–B4 extras in the ladder run of 19 Dec). Every existing reviewer read items one at a time:

- the language agent reads each string for idiom;
- the structure agent counts items, kinds, streams and the open share;
- the pedagogy reviewer reads texts for form, level and sequence.

Nobody read the **set**. So B1U1 item 16 asked the same three questions as item 10, and B2 units asked the same question in items 9 and 14 (O7, O9). This role owns the exercise set as a design: what each item is for, how the items build on each other, and whether the set as a whole trains listening, speaking, reading and writing in a sensible order. Its verdict is the fourth side of the publish gate (`_archive/qa_rounds/CFCS_R6_Joint_Gate_Proposal.md` §10).

## 2. Who may run it

- **Never the session that wrote the change.** If only one session is available it records `self-review`, and the gate treats this side as provisional until an independent reader confirms it.
- It does not judge naturalness or idiom (the language agent's lane; the language agent outranks this role on wording). It does not judge text form or level (the pedagogy reviewer's lane). Where lanes disagree on a string, both views go to John.
- Model: any subagent may run on Opus (John, 19 Dec: "Opus is fine for tasks"), never Fable unless John names it. Record the model.

## 3. The item fields this role reads

Every exercise item carries three design fields (schema: `Content_Schema_v2_1.md`, exercises):

| Field | Meaning |
|---|---|
| `purpose` | One code from the table in §4: what the item trains. |
| `skill` | `听说` (the student listens to or speaks Chinese) or `读写` (the student reads or writes Chinese). Explicit on every item; the renderer no longer guesses from `kind`. |
| `follows` | Optional. The `n` of an earlier item in the same unit that this item deliberately builds on (a stated sequence, such as "say it, then write it" or "ask, then report"). The prompt then names that item (第N题), and the item must not reprint the earlier item's questions. |

The teacher edition prints the purpose under each item, so a teacher sees the plan.

## 4. Purpose codes and the order of a unit

A unit's set moves from noticing, to controlled practice, to understanding, to guided use, to freer use. Each purpose belongs to one stage.

| Code | What the item trains | Usual kinds | Skill | Stage |
|---|---|---|---|---|
| `RL` | recognise words by ear (listen and point) | listen_point | 听说 | 1 notice |
| `UL` | listen to a short passage and answer | listen_answer | 听说 | 1 notice |
| `RM` | recognise meaning (word to English or picture) | match | 读写 | 1 notice |
| `RC` | character parts (radicals, components) | find_radical | 读写 | 1 notice |
| `FC` | characters in context | fill_blank | 读写 | 2 practise |
| `FW` | words in context | fill_blank, choose | 读写 | 2 practise |
| `FG` | a grammar pattern, controlled | choose, reorder, write_sentence (照样子) | 读写 | 2 practise |
| `WC` | copy, accurate handwriting (抄一抄) | write_sentence | 读写 | 2 practise |
| `WP` | pinyin to characters (看拼音写汉字) | write_sentence | 读写 | 2 practise |
| `UT` | check understanding of the 课文 | true_false, read_answer | 读写 | 3 understand |
| `UR` | read a new short passage and answer | read_answer | 读写 | 3 understand |
| `MZ` | mediation: read Chinese, say it in English | translate | 读写 | 3 understand |
| `SI` | spoken interaction: ask and answer with a partner | ask_answer | 听说 | 4 guided use |
| `ME` | mediation: say an English idea in Chinese | translate | 听说 | 4 guided use |
| `WS` | write sentences of one's own (guided) | write_sentence | 读写 | 4 guided use |
| `SP` | speak to the class: present, report, perform a scene | speak | 听说 | 5 freer use |
| `WT` | write a text: paragraph, note, letter, speech script | write_paragraph | 读写 | 5 freer use |
| `DL` | draw and label | draw_label | 读写 | 5 freer use |

`ME` may be `读写` when the item asks for a written answer (翻译成中文, 写出来).

**Run 4 changes (20 Dec 2026, VCAA upgrade).** John: "standardized templates are NOT applicable any more." ED3 (one item per purpose) and ED4 (fixed purpose-to-stage order) are retired: they were template rules. ED5 now requires only an understanding item, spoken interaction (`SI`) and written production (`WS`/`WT`). New ED13 (fail): a unit whose sequence of exercise kinds equals another unit's in the same book. Item counts follow each unit's outcomes and never go below the floors in `Rebuild_Workflow_v4.md` (22 / 20 / 21 / 18 for Books 1 to 4 since round 10; `validate_governance.py` fails a unit below them). The purpose codes in §4 still label items; the order of a unit comes from its Unit of Work record (`vcaa/units/`).

## 5. What it checks

Machine checks are run by `exercise_check.py` (locate-only: it finds, the reviewer judges). Codes:

| Code | Severity | A defect when |
|---|---|---|
| ED1 | fail | An item has no `purpose` or `skill`, a code outside §4, or a skill that does not fit its purpose. |
| ED2 | fail | The same question or task line (ignoring punctuation, blanks and spaces) appears in two items of one unit. This is the B1U1 item 10 / item 16 defect. A `follows` item names the earlier item instead of reprinting it. |
| ED3, ED4 | retired | Template rules, retired in run 4 (see §4). |
| ED5 | fail | A unit lacks an understanding item, spoken interaction (`SI`) or written production (`WS` or `WT`). |
| ED6 | fail | Fewer than one third of a unit's items (rounded down) are `听说`, or fewer than two fifths are `读写`. |
| ED7 | fail | A `follows` link points at a missing or later item, or its prompt does not name 第N题; or any 第N题 in the unit (answer notes, take-home) points at an item that does not exist or no longer fits. |
| ED8 | advisory | Two question lines in different items of one unit are near-duplicates (character-bigram overlap 0.6 or more). The reviewer decides: different practice, or a repeat in disguise. Verdicts go in `exercise_design_waivers.json`. |
| ED9 | advisory | A question line also appears in the previous unit of the same book. Recycling is welcome when it is stated; a copied item is not. |
| ED10 | advisory | The key of a closed item (fill, choose, reorder, read or listen and answer, translate) is printed in another item of the unit, so a student can look it up. |
| ED11 | fail | An exercise asks a question that the unit already asks in its 课文 questions, 拓展阅读 questions, extension writing task or take-home tasks. A task that names the item it builds on (用第十三题的问题，问家里的每个人…) is a stated sequence, not a repeat (run 3b). Added in run 3 after the independent readers found the B1U1 repeat between items and the unit's other blocks (the checker had read the exercise block alone). |
| ED12 | advisory | An exercise asks a question that the unit's activity or review prompts also ask. Often intended (the activity uses what the item practised); the reader decides. |
| ED13 | fail | A unit's sequence of exercise kinds equals another unit's in the same book. |

`promotion_check.py` fails a recognise character that no exercise of its unit uses (P8). Whether an exercise makes the student read a supported character unaided is for the reader to judge.

Beyond the machine checks, the reviewer reads each unit's set as a teacher would and records findings under these headings:

- **Purpose.** Can a teacher say in one line what each item is for, and does the item actually train that? (A "listening" item that the student can answer by reading the page is mislabelled.)
- **Progression.** Does each stage prepare the next? Does the speaking or writing at the end use what the earlier items practised?
- **No giveaway.** Untaught characters print with their reading (Books 1–2 always; Books 3–4 at first use in a unit and in answers). An item that asks for a character's reading, or matches characters to pinyin, may use only taught characters.
- **Task design.** Is the answer checkable? Does each question have one clear task? Are distractors fair? Are open items open (answers vary) and closed items closed? Is a fill-in word list the right length for its blanks?
- **The whole unit.** Read the exercises beside the 课文 questions, the 拓展阅读 and its writing task, the activity, the speaking model and the take-home. The same task set twice in one unit is a repeat wherever the two copies sit.
- **Balance and variety.** Do the four skills each get real practice? Does the same item shape repeat across units so often that students stop reading the prompt?
- **Across the book.** Do the items get harder from unit 1 to unit 8 in the way the ladder (`CFCS_Can_Do_Ladder_v1.md`) says?

## 6. Severity

- `E-A`: an unintended repeat, a mislabelled strand, an item whose task cannot be done or marked, or a set that skips a stage. Blocks publication.
- `E-B`: a weak design choice a teacher would notice (thin purpose, unfair distractor, a progression gap). Fixed before publication or answered with a reason.
- `E-C`: a suggestion. Logged for John.

## 7. Gate

The exercise-design side signs `PASS` for a book when `exercise_check.py` reports 0 fails for it, every ED8, ED9, ED10 and ED12 item has a reader verdict, and an independent reader has recorded no open `E-A` or `E-B` finding. Verdicts are recorded in `_archive/qa_rounds/CFCS_R6_Gate_Status.json` under `exercise_design`.

## 8. Prompt for a reader

> You are the exercise-design reviewer for the CFCS textbooks. Read `CFCS_Exercise_Design_Reviewer.md`, then `CFCS_John_Observations.md`. Run `python3 exercise_check.py` and read its report. Then read each unit's exercise block in `content_bN.json` as a set, in order, and record findings under §5 with severity §6. Quote unit, item number and current text for every finding, and propose the field change. Do not edit the content files. Do not judge idiom (language agent) or text form and level (pedagogy reviewer).

## 9. Take-home tasks (added run 3b, 19 Dec 2026)

John, 19 Dec 2026 (O11): "does that include take home exercises?" … "Review take-home too". The take-home block is a second exercise set: two tracks of five days, `listen_speak` (听说) and `read_write` (读写), done without a Chinese-speaking adult (R5 P8). This role reviews it as a set in the same way.

Each day carries `purpose` (one code below, from its own track) and, for a stated sequence, `follows` (the day number in the same track that it builds on).

| Code | What the day trains | Track | Stage |
|---|---|---|---|
| `HA` | read the 课文 aloud, shadow it | 听说 | 1 |
| `HR` | recite the unit's poem or chant | 听说 | 1 |
| `HL` | listen (someone reads to you, a video, a song) | 听说 | 1 |
| `HS` | say set sentences of your own (to a mirror, a recording) | 听说 | 2 |
| `HD` | use the Chinese for real at home (greet, ask, tell the time) | 听说 | 3 |
| `HQ` | ask someone at home and say what they told you (English answers allowed) | 听说 | 3 |
| `HP` | a short talk, guide or performance | 听说 | 4 |
| `HC` | write the unit's characters | 读写 | 1 |
| `HF` | find and mark in the 课文 | 读写 | 1 |
| `HE` | read the 拓展阅读 or another text and answer | 读写 | 2 |
| `HM` | make something with words on it (card, labelled picture) | 读写 | 2 |
| `HW` | write sentences of your own | 读写 | 3 |
| `HT` | write a text (paragraph, note, card, letter) | 读写 | 4 |

Machine checks (`exercise_check.py`):

| Code | Severity | A defect when |
|---|---|---|
| TH1 | fail | A day has no purpose, a code outside the table, or a code from the other track (a 听说 day that is really a writing task). |
| TH2 | fail | The same task line or question is set on two days of the unit. |
| TH3 | fail | A purpose appears twice in one track without `follows`. |
| TH4 | fail | A track goes back a stage from one day to the next. |
| TH5 | fail | The 听说 week never has the student say Chinese of their own, the 读写 week never has them write sentences of their own, or a track ends on a stage 1–2 task. |
| TH6 | fail | A day sets again (character-bigram overlap 0.75 or more) what an exercise, the activity, the extension writing task or a 课文 question already sets. Building on an item is fine when the day names it (写完第十五题的…, 把第十七题说给家里人听) and asks for something the class item did not. |
| TH7 | advisory | A day is close (0.5 or more) to one of those; the reader decides. |

The reader also asks: can a child do each day alone in 10–15 minutes, with no Chinese-speaking adult; does each day say what to produce; does day 5 use what days 1–4 practised; does the English (`task_en`) say the same as the Chinese?

---

## Mandatory Exercise UI, Reference & Instruction Rules (Post-UAT)

Added 2026-12-26 from `04_REVIEWER_RULES_VCAA_AND_QA_SPECS.md`.

### 2.1 `描红` / `田字格` / `response_ui` Alignment

- **Hard Rule E1 (`描红` requires actual trace glyphs):** If an exercise prompt (`prompt_zh`, `instruction_zh`, `stem_zh`) contains `描红`, the item **must** declare `"response_ui": "trace"` **and** supply traceable faint/stroke-order target characters in the same exercise block. If there are no faint glyphs to trace, rename the prompt to `写一写` / `抄写` (`"response_ui": "grid"`).
- **Hard Rule E2 (No overused or mismatched writing grids):**
  - `listen_point`, `choose`, `circle` (`圈一圈`), `match` (`连一连`), `ask_answer` (`听说`), and `name_card` items **must NOT** attach a blank copying grid (`田字格`) unless copying is an explicitly requested sub-step.
  - Backfill explicit `response_ui` values in the current schema (`"none"`, `"blank"`, `"trace"`, `"grid"`) so the renderer never guesses and never leaks grids onto oral/choice items.
- **Hard Rule E3 (Grid layout sanity):** Multi-character copying sentences (e.g., 4-char sentence × 3) must use line/phrase boxes or spaced rows, never crammed continuous `田字格` without spacing. Inline blank squares (e.g., `我最喜欢的字：□□□`) must sit baseline-aligned with adjacent text (render-layer check in Pack `01`).

### 2.2 "Fill-in-the-Blank" vs "Write-a-Sentence" Clarity

- **Hard Rule E4 (Unambiguous prompt verb):**
  - If the student only fills 1–2 missing words into a scaffolded template containing `＿＿` / `___` / `（ ）` (e.g., `我的手＿＿，我的脚＿＿。`), the prompt **must** say `填一填` or `把句子补完整` — **never** `写一句`.
  - Use `写一句` / `写三句话` **only** when the student writes a full sentence independently (no inline fill-in blank inside the prompt or stem).
  - Verified violation: `B1 U4 exercises[6].items[11].stem_zh[1]` — `再写一句：我的手＿＿，我的脚＿＿。（用“大”“小”）` → `再填一填：我的手＿＿，我的脚＿＿。（用“大”“小”）`.

### 2.3 Capping `follows` Cross-References

- **Hard Rule E5 (`follows` adjacency cap):** An exercise item referencing an earlier item (via `follows` field or prose like `看第15题` / `接着上一题`) **must** point to an item that is either on the **same page** or within **≤ 2 item indices** (`abs(current_idx - ref_idx) <= 2`). Distant back-references must be rewritten as standalone self-contained items.

### 2.4 Listening & Question Validity

- **Hard Rule E6 (Audio/source clarity):** Every listening item (`听……说` / `listening` / `listen_point`) must clearly specify the source in teacher/student cues (`听老师读` vs `听录音`). Do not leave ambiguous cues like `听文文说` with no audio script or teacher-read note.
- **Hard Rule E7 (Zero "knowledge trivia" disguised as `听说`):** A `听说` / `listening` item must test actual listening comprehension, recall, or oral response — not merely *"Do you know what homophones are?"* (`谐音` belongs in `culture`, not `exercises`).

### 2.5 `core_sentences` Coverage

- **Hard Rule E8 (Every unit must define & assess `core_sentences`):** Every unit in B1 and B2 must include a top-level `core_sentences` array (2–4 must-know sentence patterns per unit). At least **50% of unit exercises** (and at least 1 `ask_answer` + 1 `write_sentence`/`reorder` + 1 `i_can` statement) must explicitly practice the unit's `core_sentences`.
