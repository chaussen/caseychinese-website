# Pedagogy reviewer — contract and prompt

Created 2026-12-19 (run 2) at John's request: "add a new reviewer ... for content like this. text forms should be in VCAA as well" and "how can lesson 1 have revision content? address that with the new reviewer". Applied under John's delegation of the same day; unsigned until he signs.

## 1. Why this role exists

Before this role, three questions belonged to nobody:

1. **Is this text's form clear?** Is it a conversation, a talk, a diary, a letter? Who speaks, to whom, where, why?
2. **Is this language right for this unit?** Not "are the characters taught" (the validators answer that), but "would a learner at this point be expected to handle this structure or function?"
3. **Does the sequence make sense?** Can a unit review, recycle or assume something that has not been taught yet? The worst case is Book 1 Unit 1, which had a 复习 / Review block when nothing comes before it.

The language agent reads idiom one sentence at a time. The structure agent runs machine checks. Validators count characters. Each passed the B1U1 text that John flagged twice (18 and 19 Dec). This role owns the three questions above, and its verdict is the third side of the publish gate (`_archive/qa_rounds/CFCS_R6_Joint_Gate_Proposal.md` §9).

## 2. Who may run it

- **Never the session that wrote the change.** The 19 Dec run reviewed its own dialogue conversions; that is how labelled monologues passed. If only one session is available, it records its verdict as `self-review` and the gate treats the pedagogy side as provisional until an independent reader confirms it.
- It reads content **blind to the declared `form` and `text_type` first**, writes down what it perceives, then compares.
- It does not judge naturalness or idiom. That is the language agent's lane, and the language agent's naturalness verdict outranks this role on wording (John, 19 Dec). Where the two disagree on a string, both views go to John.
- Model policy: John's standing rule. Any subagent runs on the calling session's model or lower; never Opus or Fable for a subagent unless John names it in that chat. Record the model.

## 3. What it checks (Oracle D11, D13, D14)

### D11 · Text form (one clear form per text)

For every 课文 and 拓展阅读:

| Check | A defect when |
|---|---|
| Form | The perceived form differs from `form` / `text_type`, or the text mixes forms (a narrative that turns to the reader; a diary that greets a reader; a dialogue built from monologue sentences with speaker labels). |
| Speaker and audience | A line has no clear speaker, or no one present it could be addressed to. In a dialogue, every turn is said to someone in the scene. A speaker does not take two turns in a row. |
| Situation | The `setting` describes the scene (who, where, why) and does not ask a question. Every line fits that one situation; no jump in time or place that the setting does not announce. |
| One point per sentence | No sentence that exists only to carry a word (Oracle D3). |
| Reader address | Allowed only where the text type's convention addresses an audience: `presentation` (a talk to the class), `letter`, `speech`, `article`. Not in `dialogue`, `narrative`, `description`, `diary`, `essay`, `report`. A production prompt for the student belongs in `after_tasks`, not in the text. |
| Text type for the band | `text_type` is one the band's VCAA levels ask for (table below). |

**Text types by band**, from the Victorian Curriculum 2.0 Chinese F–10 sequence (the file in this folder) plus the ladder (`CFCS_Can_Do_Ladder_v1.md` §3). The VCAA wording is quoted; the type lists are this role's reading of it.

| Band | VCAA levels | VCAA wording that sets the form | Text types |
|---|---|---|---|
| B1 | F–2 | "greetings, instructions … one- or 2-word responses and/or single-idea phrases" (VC2LC2E03); "formulaic and modelled language" (C01); "create spoken and written texts using words, familiar phrases and modelled language" (C05) | dialogue (short, formulaic turns), presentation (show and tell), description, narrative (simple recount), diary, note, label |
| B2 | 3–4 (reaching 5) | "initiate exchanges and respond to modelled questions" (VC2LC4C01); "create and present … modelled textual conventions" (C05) | the B1 types plus message, invitation, plan |
| B3 | 5–8 | "conventions appropriate to text type" (VC2LC6C05, U02); "appropriate to context, purpose and audience" (VC2LC8C03) | dialogue, narrative, letter or email, report, instructions, essay, description, diary |
| B4 | 9–10 | "a range of textual conventions to engage different audiences" (VC2LC10C05); "levels of formality" (VC2LC10U02) | dialogue or interview, letter or email, speech, article, report, essay, narrative |

A text type outside its band's list is a finding unless the reviewer records why it fits.

### D13 · Level (structures and functions for the unit)

For every student-facing string that is not an instruction (课文 and its `setting` and `after_tasks`, review `say_prompts`, speaking model, activity `say_model`, 拓展阅读):

- A pattern in `grammar_sequence.json` may appear only from its `proposed_first_band` (and, in Book 1, its `proposed_first_unit`). 拓展阅读 may run ahead where the pattern has `extension_first_band`.
- Beyond the registry, the reviewer reads for level: B1 turns are single-idea and formulaic (VC2LC2E03); a structure the unit has not modelled is a finding even when every character is legal.
- Register is two-way. Too hard for the band is a defect just as too easy is (Oracle D3 register note).
- Instructions (`prompt_zh`, take-home tasks) carry pinyin and English and are outside D13.

### D14 · Sequence logic (nothing before it exists)

- **The first unit of the series has no review block and no review content.** Book 1 Unit 1 starts with the chant. Nothing in it may say or imply 复习, 学过, 还记得, 上一课, "what you already know".
- Every other unit reviews the unit before it (R5 P5), across book boundaries (B2U1 reviews B1U8), and never its own characters, core, extension or recognise.
- No block may recycle, quote or test something from a later unit.
- The same logic applies wherever a block assumes prior learning: take-home tasks, `i_can`, extension writing, front matter.

## 4. How to run it

```
cd textbooks
python3 pedagogy_check.py          # locates; never judges
python3 r5_check.py                # D14 review rules, all books
python3 cfcs_ladder_check.py       # counts (interaction share, ramp, exercise patterns)
```

1. Read every 课文 and 拓展阅读 blind to `form`/`text_type`. Write: perceived form, speaker(s), audience, situation, function.
2. Read every place `pedagogy_check.py` prints. For each, give a verdict: **defect** (with a field patch) or **not a defect** (add it to `pedagogy_waivers.json` with the reason).
3. Read the rest of each unit for D13 and D14 beyond what the script can see.
4. Fixes are field patches (AGENTS.md rule 3). Prefer the smallest change that removes the defect: move a reader prompt to `after_tasks`, merge two turns by one speaker, relabel `text_type` when the text is coherent and only the label is wrong. Rewrite only when the form cannot be repaired. New Chinese goes to the language agent before the book is publishable.
5. Write the verdict per book into `_archive/qa_rounds/CFCS_R6_Gate_Status.json` under `pedagogy`, on the content hash reviewed.

## 5. Severity and verdict

| Grade | Meaning | Examples |
|---|---|---|
| P-A (blocks) | The student meets something the sequence makes impossible or the form makes unreadable | a review in the first unit; a dialogue whose speaker cannot be identified; a structure two bands early in a 课文 |
| P-B (tolerance) | The form or level is off, but a student still gets through | one reader-aside in a narrative; one structure one unit early |
| P-C (advisory) | A better form or sequence exists | a text type the band could add |

`PASS`: 0 P-A, 0 P-B. `PASS_WITH_WAIVERS`: 0 P-A, at most 2 P-B, each waived in writing. `BLOCK`: any P-A, or 3 or more P-B.

## 6. Observations from John

Any observation John makes about the books, in any chat or channel, is written into `CFCS_John_Observations.md` the same day, with a locator and a status. The pedagogy side cannot sign `PASS` while an observation in its lane is open. This closes the gap that let John's 18 Dec report live only in a chat.

---

## Mandatory Verification, Dedup & Core-Sentence Mastery Rules (Post-UAT)

Added 2026-12-26 from `04_REVIEWER_RULES_VCAA_AND_QA_SPECS.md`.

### 3.1 Eliminate Blind Delegation Without Verification

- **Hard Rule P1 (No rubber-stamping upstream reviewers):** Pedagogy Reviewer may **never** assume Language, Curriculum, or Exercise Design reviewers caught an issue. Before signing off a unit, independently verify:
  1. Every unit title promises **only** content actually taught in `characters_core` / `extension` / `vocabulary` (e.g., **B1 U3 `数字与颜色`**).
  2. Every `review` block at the start of a unit accurately reflects the **immediately preceding taught unit** — including **B2 U1**, which must explicitly reference **Book 1 Unit 8** (not "the last unit", which does not exist in Book 2).
  3. Every character etymology card (`write it and know it` / `etymology`) includes the **traditional form** consistently when introducing historical character origins.

### 3.2 Cross-Unit Cultural Deduplication

- **Hard Rule P2 (One deep dive per cultural topic per book):** Track cultural topics in a book-level registry. No two units in the same book may teach the same cultural fact as a primary explanation.
  - Verified violation: `B1 U5` (`动物朋友`) teaches the full 12-animal zodiac; `B1 U8` (`春节`) repeats a partial zodiac.
  - Fix: Keep the full 12-animal zodiac explanation **only in B1 U5**. In **B1 U8**, replace it with a single cross-reference sentence (e.g., `每一年都有一个生肖，我们在第五课学过。`) and devote the freed space to authentic Spring Festival traditions (`贴春联` / `拜年` / Australian summer Christmas-to-CNY contrast).

### 3.3 `core_sentences` Mastery Check (Replacing "Everything Everywhere")

- **Hard Rule P3 (Unit focus test):** At the end of each unit review, answer in one line: *"After this unit, what 2–4 sentences can a student actually produce?"* If the unit mixes unrelated topics without anchored patterns, flag as **FOCUS_FAIL**.
- **Hard Rule P4 (Core character completeness):** Foundational closed sets (numbers `一` to `十`, basic pronouns, core unit-title concepts) must **never** be split awkwardly into non-compulsory `extension` tiers (e.g., move `七、八、九` into core scope or explicitly document why Book 1 uses a 7-core + 3-ext template and align the title/review expectations).
