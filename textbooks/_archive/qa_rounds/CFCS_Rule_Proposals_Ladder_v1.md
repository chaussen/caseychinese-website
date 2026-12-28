# Rule-file proposals from the ladder run (UNSIGNED, AGENTS.md rule 7)

Date: 2026-12-19. All of P1–P8 are **applied** (P1–P4 write down John's own rulings; P5–P8 were applied after John said on 2026-12-19 that he signs only the final product and that I decide everything in between). One edit: P5 went into `Content_Schema_v2_1.md` as a marked v2.2 addition, not a new file; P6 became Oracle D11–D13; P7 is the opt-in `--ladder` flag on `validate_governance.py`; P8 is done (stale gate entries removed). John's sign-off on the final product signs these too. To reverse any of them, `git revert` the commit that made it. Each item is a diff against the current governing file. They are listed in `CFCS_R5_DECISIONS_OPEN.md`. John signs, edits or strikes each one. Source: `CFCS_Can_Do_Ladder_v1.md`.

## P1. `CFCS_QA_Oracle_v1_3.md`, D3 register note (line 223): remove the VCE assumption (John, J1)

```diff
-should, and still be pitched below the people reading it. Band 4 runs to Year 12 and includes
-students preparing for VCE; prose written at Band 2's level there is a defect, not a style
+should, and still be pitched below the people reading it. Band 4 covers Years 9–10 (VCAA
+Levels 9–10, reaching back into Level 8); prose written at Band 2's level there is a defect, not a style
```
(The rest of the sentence stays as it is.)

## P2. `Rebuild_Workflow_v4.md` line 44

```diff
-- Band 4 Stream L adds VCE-style tasks. Band 3 does not.
+- Band 4 Stream L adds extended-response tasks pitched at Years 9–10 (letter, report, speech, review). Band 3 does not.
```

## P3. `Rebuild_Workflow_v4.md`: per-band exercise amounts and open share (J3, J5)

Add, beside the existing floor of 12 items per unit (the floor itself is unchanged):

| Band | Items per unit | Open share (`ask_answer`, `write_sentence`, `write_paragraph`) |
|---|---|---|
| B1 | 18 | ≥ 33% |
| B2 | 15 | ≥ 33% |
| B3 | 15 | ≥ 33% |
| B4 | 16 | ≥ 44% |

Open share does not fall from one band to the next.

## P4. `Rebuild_Workflow_v4.md`: pacing (J8)

Add one line: "36 teaching weeks a year is a guideline, not a rule. Units may be paced across more or fewer weeks, and a book may continue across school years."

## P5. `Content_Schema_v2_1.md` → v2.2: text declaration

Add to the `text` block, both forms:
- `text_type` (string, required): one of `dialogue | description | narrative | diary | article | essay | letter | speech | report | interview | notice`. The run used the first eight plus `report`.
- `setting` (`{zh, en}`) becomes **required for prose** too (it is already required for dialogue). One or two sentences saying who is speaking or writing, where, and why.

`render_r5.py` ignores both fields for prose today (the reader prints them for dialogue only). The check `cfcs_ladder_check.py` reads them.

## P6. `CFCS_QA_Oracle_v1_3.md`: three new defect families (counted by script, judged by readers)

- **D11 Text as communication.** Declared `form` and `text_type` against what a blind reader perceives; speaker, situation and function are clear; every sentence has a point in its situation.
- **D12 Vertical progression.** Open-item share does not fall between bands; text-type spread (no type above 50% of a band); interaction share per band (≥25%, B3 ≥50%); mean sentence length rises from U1–3 to U6–8 within a band, and does not fall by more than 1.0 between one band's U8 and the next band's U1.
- **D13 Grammar and function load.** An exercise item may rely on a pattern only if an earlier or same-unit 课文 contains it.

The counting half lives in `cfcs_ladder_check.py` and `grammar_sequence.json`. The judging half stays with readers.

## P7. `validate_governance.py`

Fold the count-only checks of `cfcs_ladder_check.py` in behind a flag (not on by default). The existing checks must behave as before.

## P8. Stale gate (no edit proposed, for information)

`CFCS_R6_Gate_Status.json` records B1–B3 as publishable on content hashes that no longer match. All four content files changed in this run, and B1's did before it. The verdicts must be re-run; nobody should read "publishable" from that file for the current content.
