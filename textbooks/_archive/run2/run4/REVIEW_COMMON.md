# Run 4 · independent review (common part)

Context: the CFCS Chinese textbook series (Casey Foundation Chinese School, Melbourne community language school). Book 1 ≈ Victorian Curriculum F–2 (ages about 5–8); Book 4 ≈ Levels 9–10, bridging to VCE Chinese Second Language. John, a senior Chinese teacher with 20+ years of VCE experience, owns the books. He asked for an upgrade: every exercise redesigned against VCAA documents (content descriptions and elaborations; VCE key knowledge, key skills, outcomes for Book 4), real progression where later exercises build on earlier ones, no standard templates, Book 4 in VCE-like registers and text types, new characters in Book 4 used for application, not foundation. The student book must show no VCAA codes and no curriculum explanation (those are teacher-side, in `vcaa/units/`).

Authors have just rewritten Books 1 and 4. You did not write them. Read, judge, report; do not edit any book.

Files:
- Book 1 after the change: /home/user/run4/work_b1/textbooks/content_b1.json; records /home/user/run4/work_b1/textbooks/vcaa/units/b1u01–08.json; author report /home/user/run4/out_b1/report.md; changed strings /home/user/run4/out_b1/changed.jsonl.
- Book 4 after the change: /home/user/run4/work_b4/textbooks/content_b4.json; records /home/user/run4/work_b4/textbooks/vcaa/units/b4u01–08.json; author report /home/user/run4/out_b4/report.md; changed strings /home/user/run4/out_b4/changed.jsonl.
- Before the change: /home/user/caseychinese-website/textbooks/content_b1.json, content_b4.json (read-only).
- Plan, spine and data: /home/user/caseychinese-website/textbooks/CFCS_Upgrade_Plan_VCAA.md; /home/user/run4/spine/CFCS_Progression_Spine.md; /home/user/caseychinese-website/textbooks/vcaa/ (VCAA content descriptions, elaborations, VCE study design, vce_sl_task_forms.md).
- Repo rules: /home/user/caseychinese-website/textbooks/AGENTS.md, CFCS_John_Observations.md (everything John has said; read it), /home/user/run4/john_wording_rulings.md (his wording rulings, standing rules).

Severity: A = blocks publication (wrong Chinese, a task that cannot be done or marked, a curriculum claim the item does not meet, a repeat, curriculum wording in the student book); B = a weakness a teacher would notice, fix before publication or answer with a reason; C = suggestion.

Rules: never edit the books or records; never run git; never edit character_progression_v2.json or the ledger; never call any mcp__hearthbot__ tool; write only your own output files. Quote unit, item number, field and the exact text for every finding, and give the fix you propose (exact wanted text for wording findings). Keep your final reply under 150 words: counts by severity and the three most important findings.
