# Run 5 · Progression spine for Books 2 and 3 (curriculum architect)

Read /home/user/run4/SPINE_BRIEF.md first: the whole context, John's words, sources, constraints and record format apply. The difference: Books 1 and 4 (the anchors) are now written. Your job is to fit **Book 2** (Years 3–5) and **Book 3** (Years 6–8) between them so the series climbs without gaps or steps back.

Inputs in addition to that brief:
- The spine as built for the anchors: /home/user/caseychinese-website/textbooks/vcaa/CFCS_Progression_Spine.md (its §2 threads already carry one target line each for Books 2 and 3).
- The finished anchor records: /home/user/caseychinese-website/textbooks/vcaa/units/b1u01–08.json and b4u01–08.json, and the finished books content_b1.json and content_b4.json (what a Book 2 learner has done; what Book 4 will expect).
- Books 2 and 3 as they stand: /home/user/caseychinese-website/textbooks/content_b2.json, content_b3.json (same template in all eight units of each).

Levels (vcaa_check.py): Book 2 cites Level 3–4 and 5–6 codes and must teach every Level 3–4 content description in ≥2 units and assess it in ≥1, with every Level 4 achievement-standard sentence evidenced by a culminating task. Book 3 cites Level 5–6 and 7–8 codes and must cover every Level 5–6 **and** 7–8 content description the same way, with every Level 8 achievement-standard sentence evidenced. Use the elaborations of those levels (vcaa/vc2_elaborations.json) as the idea bank.

John's standing rules: no template (no two units with the same exercise kind sequence); real progression (each culminating task one step above the last, Book 2 Unit 1 above Book 1 Unit 8, Book 3 Unit 8 leading into Book 4 Unit 1); **exercise counts: at least 15 items per unit in Books 2 and 3, and where there is a choice, more** (John: "whenever there are options for lower or higher amount of questions, always go higher"); text types spread (Books 2–3 should carry journal entry and blog; biography fits Book 3, as the anchor spine noted); no curriculum wording in student books.

Write, in /home/user/run5/spine/:
1. `spine_b2_b3.md`: anchor-to-anchor threads filled in for Books 2 and 3 (one step per unit or pair, with codes), coverage matrices for both books, achievement-standard evidence, text types and writing styles per book, text changes required, book-wide author instructions.
2. `units/b2u01.json … b2u08.json` and `units/b3u01.json … b3u08.json` in the record format of the anchor records (copy the anchor records' field set; `exercise_path` with at least 15 steps per unit, stages, suggested kinds, purposes, skills, codes, builds_on that may point into Book 1 or earlier units).
Quote VCAA wording exactly. Check coverage with a script before you finish (you may copy records into a scratch copy of the repo and run `python3 vcaa_check.py 2 3`: it will fail V4 for lack of exercise_map, which is expected; everything else should pass).
Never edit the books or the repo, never run git, never call any mcp__hearthbot__ tool. Reply under 200 words.
