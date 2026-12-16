# Round 6 exercise audit — plan

> **For the session that runs this:** start fresh, and use `superpowers:executing-plans`. Do not open an exercise key before Task 2 says so.

**Goal:** decide, for all 384 exercise items, whether each is correct, has one answer, is not leaked, and is worth asking.

**Architecture:** a script makes answer-free unit sheets; the auditor answers them cold, commits those answers, then reveals the keys and judges. The audit reports; it edits no book.

**Spec:** `CFCS_QA_Oracle_v1_3.md` (two-phase rule; D2), `CFCS_R6_Joint_Gate_Proposal.md` section 7 (severity).

## Division of work (John, 2026-12-16)

Anything about idiomatic language goes to the language agent. Everything else ("structure") is the structure agent's.

| Structure agent (this audit) | Language agent |
|---|---|
| Is the key right? Is it the only defensible answer? | Is the instruction, stem or option natural Chinese? |
| Is the answer leaked? | Register of instructions (Oracle D2 item 5) |
| Is the item valid: not redundant, not meaningless? | New wording for any fix that needs it |
| Answerable from taught material; progression; coverage | |

If the audit notices wording, pass it on as a note with no verdict.

## Global constraints

- "Scripts are permitted only for locating and counting — never for deciding." (Oracle)
- No content, reader or ledger edits. Fixes are field patches that wait for John's signature.
- Books 1–3 first (288 items, shipped). Book 4 (96 items, retained draft) is reported separately and does not block.
- Locators in Oracle form, using the printed `n`: `B2U7 › exercises › items[3]`.

## Review focus

1. A key that is defensible while a second answer is too (`choose`, `fill_blank`, `reorder`, `match`).
2. An item answerable without the skill it tests (answer visible in the prompt, a neighbouring item, the layout or the pinyin). Finding an answer in the 课文 during reading comprehension is not a leak.
3. `true_false` and `choose` items no student could get wrong.
4. Two items testing the same point with the same sentence, within a unit or across units.
5. `listen_point` / `listen_answer`: the script does not settle the answer, or the page prints what should be heard.

## Known before starting

`render_r5.py` (`render_exercises`, lines 257–285) prints the answer and the listening script under every item, and prints `match` pairs side by side in stored order, which the schema defines as answer order. It has no student mode and is the only exercise renderer in this folder. The student has one book, text and questions together (John, 2026-12-16; do not ask about a separate student copy). The PDF is to be printed from this reader, so as it stands every item would be leaked on the page (S-A). John has not said whether or where answers appear. Report this once as a renderer finding and judge items on their content.

## Tasks

### Task 1: Answer-free sheets

**Files:** create `textbooks/r6_exercise_blind.py`.

**Interface:** `r6_exercise_blind.py sheet BOOK UNIT` and `r6_exercise_blind.py reveal BOOK UNIT`, printing to stdout.

- [ ] `sheet` prints the unit's taught blocks, then each item's `n`, `kind`, `stream`, prompts, stems, questions, options and `script_zh`; never `answer`, `answer_note` or `note_en`; `match` right column shuffled with a fixed seed.
- [ ] `reveal` prints `n`, `answer`, `answer_note`, `note_en`.
- [ ] Check: over all 32 sheets no `answer`, `answer_note` or `note_en` field is emitted, and every `match` item's right column differs from stored order. Commit.

### Task 2: Cold pass, then reveal (one unit at a time, B1U1 → B3U8)

**Files:** create `textbooks/_r6_exercise_audit/cold_b1.json` … `cold_b3.json`, shaped `{"U1": {"1": "answer", …}}`.

- [ ] Run `sheet`; record an answer for all 12 items, including "no answer" or "two answers: …".
- [ ] Commit the cold answers for that unit before running `reveal`.
- [ ] `reveal`; classify each item: agrees, disagrees, or more than one defensible answer.
- [ ] Apply D2 items 1–4, 6, 7 and the Review focus list; then check the unit's 12 items against each other and against core characters, must-know words and patterns (D2 item 8).

### Task 3: Across units

- [ ] List repeated stems and sentences across all units by script; read each hit and decide whether it is redundant.
- [ ] Check exercise quotations against the current 课文 (73 patches changed text on 2026-12-16).

### Task 4: Book 4

- [ ] Repeat Task 2 for B4U1–U8 into `cold_b4.json`, reported in its own section.

### Task 5: Report and hand over

**Files:** create `textbooks/CFCS_R6_Exercise_Findings.md`; modify `CFCS_R6_Joint_Gate_Proposal.md` section 7, `CFCS_R5_DECISIONS_OPEN.md`.

- [ ] One row per finding: locator, class (wrong key, second answer, leaked, untaught, meaningless, redundant, coverage), severity (S-A/S-B/S-C), current, wanted, owner (structure, language, John).
- [ ] Where a fix needs new Chinese, state what it must achieve and give it to the language agent.
- [ ] Replace "not audited" in the gate table with counts; write the handoff note; commit, push, and stop for John's signature.
