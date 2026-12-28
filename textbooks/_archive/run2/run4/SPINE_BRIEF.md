# Run 4 · Progression spine (curriculum architect)

You are the curriculum architect for an upgrade of the CFCS Chinese textbook series (Casey Foundation Chinese School, a Melbourne community language school). Four student books, eight units each. Book 1 ≈ Victorian Curriculum Foundation–Level 2 (ages about 5–8). Book 2 ≈ Levels 3–4 (into 5). Book 3 ≈ Levels 5–6 (into 7–8). Book 4 ≈ Levels 9–10, the bridge to VCE Chinese Second Language.

## What John (the senior teacher who owns the books) asked, in his words

> "exercise progression: book4 has very similar template as book 1, which is already a problem. in book 4 exercises are closer to VCE like registers, text types. new characters are generally not for foundation, but for application. i need review of ALL exercises in ALL books against the VCAA docs. eg in accreditation for VCE, we have to ensure 'key skill and knowledge' is taught and learning outcomes are met. in lower levels, there are also objectives and elaborations (examples). i feel that they got lost in iterations. so next task is content again: reopen everything and redesign exercises. must use VCAA as references. must consider progression, so later exercises are built on earlier ones while still sticking to requirements. this task is the true challenge as it can may touch everything from texts to design. standardized templates are NOT applicable any more. it has to drive deeper. … consider it an upgrade instead of just review"
> "book 1 and 4 are 'anchor' from lowest to highest, so we can plan progression accordingly."
> "textbooks shouldn't show those vcaa codes anywhere. in fact no curriculum explanation at all. these belong to teacher book. but don't build too much. focus on student book 1, 4 first"

The approved plan: /home/user/caseychinese-website/textbooks/CFCS_Upgrade_Plan_VCAA.md (read it; §2 "done", §4 anchors, §5 threads, §6 unit method).

## Your job (this step only: plan the units, do not edit any book)

Design the progression spine from the two anchors, and a Unit of Work record for each of the 16 units of Books 1 and 4. Two authors (one per book) will then rewrite the units from your records, so your records must be specific enough to write from.

### Sources (data; read them)
- /home/user/run4/vcaa/vc2_chinese_f10.json — achievement standards (split into numbered sentences AS1…) and content descriptions with codes, all levels.
- /home/user/run4/vcaa/vc2_elaborations.json — every content description's elaborations, verbatim, plus band descriptions.
- /home/user/run4/vcaa/vce_chinese_sl.json — VCE Chinese Second Language study design: Units 1–4 areas of study, outcomes, key knowledge, key skills; themes/topics; text types; writing styles; character list; grammar.
- /home/user/run4/vcaa/vce_sl_task_forms.md — what Units 1–2 tasks and the exam look like, examiners' notes, twelve exercise forms for Levels 9–10.
- The books: /home/user/caseychinese-website/textbooks/content_b1.json and content_b4.json (and b2, b3 for the middle). Digests: /home/user/run4/digest_b1.txt, digest_b4.txt.
- /home/user/caseychinese-website/textbooks/character_progression_v2.json (which characters each unit teaches; FIXED, never changes), CFCS_Can_Do_Ladder_v1.md (band map, J-rulings; J1: Book 4 is Years 9–10, not VCE), CFCS_Pedagogy_Reviewer.md (text types by band), CFCS_Exercise_Design_Reviewer.md (purpose codes, the existing exercise reviewer), CFCS_John_Observations.md (everything John has said), Content_Schema_v2_1.md (what a unit can contain; exercise kinds), CLS_Template_VCL_UnitPlanner_2025.docx (a text file despite the name: the Unit of Work template community language schools use for accreditation) and CLS_Sample_VCL_UnitPlanner_2025.pdf.

### Fixed constraints
- Characters taught per unit, unit count and order are fixed by character_progression_v2.json. Unit themes stay unless a theme cannot carry the outcomes (say why if you change one).
- Texts may be rewritten or a short second text added where an outcome needs a text type or a second text; name exactly what each text change is for.
- Student book shows no VCAA codes and no curriculum explanation. All curriculum data lives in your records (teacher side).
- Exercise kinds the books can print: listen_point, listen_answer, match, fill_blank, ask_answer, speak, find_radical (Books 1–3 only), reorder, read_answer, write_sentence, write_paragraph, translate, draw_label, true_false, choose. New for this run: read_answer may carry `passages` (two or more short texts, each with a label like 通知 / 电子邮件 / 博客) and `questions_en` (questions answered in English). Each exercise has `purpose` (codes in the exercise reviewer §4) and `skill` (听说/读写).
- No template: kinds, number and order of exercises follow each unit's outcomes. A unit may have fewer or more items than now (the page budget roughly holds: a unit's exercise block is about 4–6 printed pages).
- Book 4: new characters are met in reading and used in writing for a purpose; their components can be used to predict meaning (VC2LC10U02); no foundation drilling of them. Book 4's culminating tasks take VCE Chinese Second Language Units 1–2 forms (interpersonal, interpretive on two texts answered in Chinese and English, presentational in a named text type and writing style), at a Levels 9–10 language level. Default VCE target: Second Language.
- Book 1: concrete, playful, oral first; Pinyin support; guided and modelled; F–2 elaborations are the main source of task ideas.

### Write these files

1. /home/user/run4/spine/CFCS_Progression_Spine.md (target 2,500–4,000 words):
   - §1 Anchor end states: what a learner can do at the end of Book 1 and at the end of Book 4, each line tied to an achievement-standard sentence (and for Book 4 to VCE outcomes/key skills).
   - §2 Skill threads: at least these: interacting; mediating/interpreting; creating text (text types and writing styles); pronunciation and fluency; Hanzi and language systems; culture, identity and intercultural comparison. For each thread a table: Book 1 units 1–8 (step per unit or per pair), Book 2 and Book 3 targets (one line each, for later), Book 4 units 1–8. Each step names its codes.
   - §3 Coverage plan: matrix of content description × unit for Books 1 and 4 (taught T / assessed A), showing every content description of the level taught in ≥2 units and assessed in ≥1; every achievement-standard sentence with its evidence unit(s). For Book 4 also: every VCE Units 1–2 outcome type practised, text types and writing styles spread across units (aim: at least 10 different text types produced or read across Book 4).
   - §4 Text changes: a list of every text change you require (unit, what, why).
   - §5 Instructions for the authors that apply book-wide (e.g. how Book 4 treats new characters; how Book 1 builds to its culminating tasks).
2. /home/user/run4/spine/units/b1u01.json … b1u08.json and b4u01.json … b4u08.json, one per unit:
```
{"unit": "B1U1", "title_zh": "...", "levels": "F–2",
 "achievement_standards": [{"n": "AS3", "text": "...verbatim...", "applies": true}, ...all sentences of the level...],
 "content_descriptions": [{"code": "VC2LC2C01", "text": "...verbatim...", "role": "taught|assessed", "elaborations": ["...verbatim, only the ones this unit uses..."]}],
 "vce": null | {"unit_area": "Unit 1 AoS2 interpretive", "outcome": "...verbatim...", "key_knowledge": ["..."], "key_skills": ["..."], "theme": "...", "topic": "...", "subtopic": "..."},
 "essential_question": "...", "unit_overview": "2–3 sentences",
 "learning_intentions": ["We are learning to ..."], "success_criteria": ["I can ..."],
 "key_language": ["words and patterns from the unit's own vocabulary and text"],
 "culminating_task": {"form": "...", "description": "...", "evidence_for": ["AS..", "VC2LC.."], "builds_on": "B1U? culminating task or item"},
 "exercise_path": [{"step": 1, "stage": "notice|practise|understand|guided use|freer use", "what_students_do": "...", "suggested_kind": "...", "purpose": "...", "skill": "听说|读写", "codes": ["..."], "builds_on": "this unit step N | earlier unit/book step"}],
 "text_changes": [], "take_home_intent": "one or two lines", "notes_for_author": "..."}
```
   The exercise_path is a design, not a script: give the steps and their reasons; the author writes the Chinese.

Rules: quote VCAA wording exactly as in the source files. Work only in /home/user/run4/spine/. Never edit the books, never run git, never edit character_progression_v2.json or the ledger, never call any mcp__hearthbot__ tool. Use Opus-level care; you are the one mind holding the whole progression.

Reply in under 200 words: files written, the threads, how coverage came out, the text changes you require, and any constraint that blocked an outcome.
