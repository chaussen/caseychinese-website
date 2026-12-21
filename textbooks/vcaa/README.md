# vcaa/ — teacher-side curriculum data (never printed in a student book)

John, 20 Dec 2026: "textbooks shouldn't show those vcaa codes anywhere. in fact no curriculum explanation at all. these belong to teacher book. but don't build too much."

| File | What |
|---|---|
| `vc2_chinese_f10.json` | Victorian Curriculum F–10 v2.0, Chinese, Second Language Learner F–10 Sequence: achievement standards (split into numbered sentences AS1…) and content descriptions with codes, F–2 to 9–10. From `../Chinese_F_10_Sequence__Foundation_Level_10.docx` (a text copy), checked against the VCAA site |
| `vc2_elaborations.json` | Every content description's elaborations and each band description, read from f10.vcaa.vic.edu.au on 20 Dec 2026 (51 content descriptions, 358 elaborations) |
| `vce_chinese_sl.json` | VCE Chinese Second Language study design (Units 1–2 from 2019, 3–4 from 2020): areas of study, outcomes, key knowledge, key skills, themes, text types, writing styles, character list, grammar |
| `vce_sl_task_forms.md` | Units 1–2 task forms, the written exam's task forms (2025 paper) and examiners' notes 2023–25, twelve exercise forms for Levels 9–10 |
| `CFCS_Progression_Spine.md` | Book 1 and Book 4 end states, six skill threads across all 32 units, coverage matrices, culminating-task ladder |
| `units/bNuMM.json` | One Unit of Work record per unit (community-language-school template fields: achievement standards, content descriptions and elaborations, VCE outcome for Book 4, essential question, learning intentions, success criteria, key language, culminating task, exercise path) plus `exercise_map`: each printed item's codes and what it builds on |

Checked by `../vcaa_check.py` (contract: `../CFCS_Curriculum_Reviewer.md`). Books 2 and 3 have no records yet.
