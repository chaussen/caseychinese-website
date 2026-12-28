# Run 4 · Unit author brief (one book per author: Book 1 or Book 4)

You are rewriting the student book of ONE book of the CFCS Chinese textbook series (Casey Foundation Chinese School, a Melbourne community language school; Book 1 ≈ Victorian Curriculum F–2, ages about 5–8; Book 4 ≈ Levels 9–10, the bridge to VCE Chinese Second Language). The owner, John, is a senior Chinese teacher with 20+ years of VCE experience.

## What John asked (his words)
> "book4 has very similar template as book 1, which is already a problem. in book 4 exercises are closer to VCE like registers, text types. new characters are generally not for foundation, but for application. i need review of ALL exercises in ALL books against the VCAA docs. eg in accreditation for VCE, we have to ensure 'key skill and knowledge' is taught and learning outcomes are met. in lower levels, there are also objectives and elaborations (examples). i feel that they got lost in iterations. so next task is content again: reopen everything and redesign exercises. must use VCAA as references. must consider progression, so later exercises are built on earlier ones while still sticking to requirements … standardized templates are NOT applicable any more. it has to drive deeper … consider it an upgrade instead of just review"
> "you can go, but textbooks shouldn't show those vcaa codes anywhere. in fact no curriculum explanation at all. these belong to teacher book. but don't build too much. focus on student book 1, 4 first"

## Read first
- The approved plan: `textbooks/CFCS_Upgrade_Plan_VCAA.md`.
- The progression spine: `/home/user/run4/spine/CFCS_Progression_Spine.md` (especially §2 threads, §4 text changes, §5 author instructions) and your book's eight Unit of Work records `/home/user/run4/spine/units/bNu01.json … bNu08.json`. These are your design. Follow each unit's `exercise_path`, `culminating_task`, `text_changes` and `take_home_intent`. You may improve a step when you find a better way to reach the same outcome; say so in your report.
- VCAA data (teacher side): `textbooks/vcaa/` (content descriptions, elaborations, VCE study design, `vce_sl_task_forms.md`).
- Repo rules and reviewers: `textbooks/AGENTS.md`, `textbooks/Content_Schema_v2_1.md`, `textbooks/CFCS_Exercise_Design_Reviewer.md` (purpose codes §4; NOTE: ED3 and ED4 are retired in run 4, ED5 now requires only understanding, SI and WS/WT; new ED13 fails a unit whose kind sequence equals another unit's), `textbooks/CFCS_Pedagogy_Reviewer.md`, `textbooks/CFCS_John_Observations.md` (everything John has said; read all of it), `textbooks/CFCS_Can_Do_Ladder_v1.md`.
- John's wording rulings: `/home/user/run4/john_wording_rulings.md`. They are standing rules for every new string (e.g. 把你的教室画出来, not 画你的教室; 哪个班, not 几班; short textbook instructions, no chatty explanations).

## Where you work
Only in `/home/user/run4/work_bN/textbooks/` (N = your book). Edit `content_bN.json` and write your book's records in `vcaa/units/bNu01.json … bNu08.json` there. Never touch `/home/user/caseychinese-website`, never run git, never edit `character_progression_v2.json` or `CFCS_QA_Decisions_Ledger.json`, never call any `mcp__hearthbot__` tool. Use `python3` for most scripts and `/home/user/venv-py/bin/python` for `pinyin_sync.py`, `pinyin_gen.py` and `r6_structure_check.py`.

## What to change, per unit
1. **Exercises**: replace the unit's exercise set with the one its record designs. No template: kinds, number and order follow the record; no two units share a kind sequence (ED13). Every item has `n`, `kind`, `prompt_zh`, `prompt_en`, `purpose`, `skill`, `stream` (`core` or `L`), its payload and `answer` (and `answer_note` for open items; `script_zh` for listening items, read by the teacher). Use `follows` for a stated sequence inside the unit and name the earlier item as 第N题 in the prompt. Printable kinds: listen_point, listen_answer, match, fill_blank, ask_answer, speak, find_radical (Book 1 only, never Book 4), reorder, read_answer, write_sentence, write_paragraph, translate, draw_label, true_false, choose. New in run 4 for read_answer: `passages` = [{"label_zh": "新闻", "zh": "…" or ["para", …]}] for two or more short texts, and `questions_en` = ["…"] for questions answered in English (both print in the book now).
2. **Take-home** (both tracks, 5 days each), **activity**, **speaking** model and **i_can** statements: rebuild them from the same record so the whole unit pulls one way, and so they do not repeat an exercise (ED11, TH6). I-can statements are the learner's own "我会…" lines; they are fine as long as they contain no curriculum wording.
3. **Texts**: make exactly the text changes the record lists (a second short text usually goes into the read_answer item's `passages`). Keep the main 课文 unless the record says otherwise.
4. **Book-specific rulings to apply now**: Book 1 Unit 3: 明明's ten cards become 3 red, 2 yellow, 2 green, 1 blue, 1 white, 1 black (fix the 课文 sentence, its pinyin and anything that counts cards). Book 4 Unit 5: 小红 is 15 wherever her age is stated.
5. **No curriculum in the student book**: no VCAA/VCE codes, no "achievement standard", "content description", "elaboration", "key skill", "learning intention", "success criteria", 课程标准 or similar anywhere in content_bN.json. All of that goes in the records. `python3 vcaa_check.py N` fails on it (V1).
6. **The records**: for each unit, write `vcaa/units/bNuMM.json` = the spine record (copy it, update anything you changed) plus `"exercise_map": [{"n": 1, "step": 1, "codes": ["VC2LC2C01", …], "builds_on": "this unit item N | B1U2 item 5 | …"}, …]` covering every exercise item one to one. For Book 4 also add the VCE outcome or key skill an item practises to its `codes` as text, e.g. "VCE U1 AoS2". Quote VCAA wording exactly (vcaa_check V3).

## Book 1 rules
- Concrete, playful, oral first, guided and modelled; the F–2 elaborations are your idea bank. Every item carries `prompt_pinyin`; 听说 items carry pinyin for what the student hears or says (`questions_pinyin` / `stem_pinyin` / `options_pinyin`). Pinyin in the book's own style (lowercase after a colon; V不V as "bu" neutral, e.g. shì bu shì; 一/不 tone sandhi). Run `/home/user/venv-py/bin/python pinyin_sync.py content_b1.json` and fix by hand what it reports; do not trust `--fix` blindly.
- Use only the characters each unit allows (`validate_governance.py`, `cfcs_ladder_check.py` tell you). Where a needed word is not yet available, Pinyin plus a picture slot is the book's practice.
## Book 4 rules
- Levels 9–10 language, VCE Chinese Second Language Units 1–2 forms (interpersonal; interpretive on two texts answered in Chinese and English; presentational in a named text type and writing style for a stated audience and purpose). Registers matter: informal message vs notice vs article vs formal letter.
- New characters are met in reading and used in writing for a purpose; component work only as meaning prediction inside reading, and not in every unit. No `find_radical`, no copying drills.
- Texts for interpretive tasks about 80–200 characters each; culminating writing 100–300 characters; talks about three minutes (spine §5.20).

## Language
Write natural, classroom-real Chinese, the way a good mainland primary or secondary textbook would. An independent language reviewer reads every string you change and its verdict outranks yours.

## Checks (run in your copy until clean for your book)
```
cd /home/user/run4/work_bN/textbooks
python3 exercise_check.py --book N
python3 vcaa_check.py N
python3 validate_governance.py content_bN.json
python3 r5_check.py
python3 cfcs_ladder_check.py
python3 pedagogy_check.py
/home/user/venv-py/bin/python r6_structure_check.py
/home/user/venv-py/bin/python pinyin_sync.py content_bN.json
python3 build_backmatter.py content_bN.json   # run twice; the second run must change nothing
```
Books 2 and 3 are not part of this run; their ED13 fails are expected. Only your book's results are yours. If a check enforces an old template rule that blocks the design, do not game it: say which rule and why in your report.
The exercise block should stay about four to six printed pages per unit (Book 1 fewer, larger items; Book 4 more text per item).

## What to return
Write `/home/user/run4/out_bN/report.md` (per unit: the new set, one line per item: n · kind · purpose · skill · what it is for · codes; the text changes; take-home summary; check results; anything you could not resolve or a rule you think is wrong) and `/home/user/run4/out_bN/changed.jsonl` (one JSON object per changed student-facing string: {"locator": "BNUu exercises item n field", "before": "...", "after": "...", "reason": "..."}; new: before ""; removed: after ""). Keep your final reply under 200 words.
