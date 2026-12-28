# Run 4 · fix round 1 (one book per fix session)

You are the fix session for ONE book (Book N) of the CFCS Chinese textbook upgrade. Read /home/user/run4/AUTHOR_BRIEF.md first: all its rules, workspace limits and checks still apply (work only in /home/user/run4/work_bN/textbooks/; never touch /home/user/caseychinese-website; never run git; never edit character_progression_v2.json or the ledger; never call any mcp__hearthbot__ tool). The author's report is /home/user/run4/out_bN/report.md.

Four independent reviewers have read your book. Their findings (severity A blocks, B must be fixed or answered with a reason, C optional):
- Language (outranks everyone on wording): /home/user/run4/review1/lang_bN.md and lang_bN.jsonl
- Exercise design and pedagogy: /home/user/run4/review1/design_bN.md and design_bN.jsonl
- Curriculum and progression (new reviewer; contract /home/user/run4/review1/CFCS_Curriculum_Reviewer.md): /home/user/run4/review1/curriculum.md (both books) and curriculum_bN.jsonl (your book's lines)

## Do
1. Fix every A and every B finding. Where you disagree with a B, answer it in one line with the reason instead. Take C findings that improve the book cheaply.
2. Where two reviewers conflict, the language reviewer wins on wording; the curriculum reviewer wins on what an item must teach or assess; the design reviewer wins on whether a task can be done and marked. Record each conflict and your choice.
3. Practice volume: the design reviewers list the genuine practice gaps (Book 1: in-class 田字格 writing in U5, U6, U8; a short heard message in U4–U8; a heard café order in U6. Book 4: their §7 list of about 6–8 VCE-needed items). Add those items. Every unit must end with at least 12 exercise items (the governance floor, which still holds); do not pad beyond the genuine gaps. John's older per-book counts (Book 1 18, Book 4 16) are reported to him, not targeted.
4. Keep no two units with the same kind sequence (ED13), and remove the repeated moves the reviewers name (Book 1: the "read the culture line, say it in English" item in five or six units; the draw–label–write–speak run repeated without getting harder; Book 4: the three two-audience term-explaining items; character-part guessing that gets easier across the book). Book 4 character work must climb: by the end the student predicts meaning unaided inside real reading.
5. Answer keys must not be visible on the page (options and word lists in a non-answer order; no culture-box English that answers the question).
6. Update each unit's record (`vcaa/units/bNuMM.json`: exercise_map codes and builds_on, culminating_task, evidence_for) so the claims are true of the items as they now stand.
7. Book 4 Acknowledgement of Country wording: use the language reviewer's proposed form; it will be flagged for John to confirm.

## Checks
All checks in AUTHOR_BRIEF.md, clean for your book (ladder: the items row now requires ≥12 per unit and reports John's target; open share and other rows still apply). build_backmatter twice, second run changes nothing.

## Return
/home/user/run4/out_bN/fix1_report.md: a table of every A and B finding (reviewer, locator, disposition: fixed / answered + reason), the added items, the conflicts, check results. /home/user/run4/out_bN/changed_fix1.jsonl (same format as changed.jsonl, for strings changed in this round). Final reply under 150 words.
