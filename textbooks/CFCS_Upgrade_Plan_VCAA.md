# CFCS textbook upgrade: exercises redesigned against VCAA

Plan, 20 December 2026. John said go the same day (O19): no curriculum wording in student books, light teacher-side material, Books 1 and 4 first.

**Status, 21 December 2026:** phases 0–5 done for all four books: Books 1 and 4 in run 4 (DECISION_LOG E62–E70), Books 2 and 3 in run 5 with John's higher counts on all four (E71–E80). The cross-book language review waits for John's word; then phase 6 (pictures).

John (O17): "reopen everything and redesign exercises. must use VCAA as references. must consider progression, so later exercises are built on earlier ones while still sticking to requirements … standardized templates are NOT applicable any more … plan out what the best way for this round. consider it an upgrade instead of just review."
John (O18): "priority is content as images may change. book 1 and 4 are 'anchor' from lowest to highest, so we can plan progression accordingly. also there are lots of data to pull."

## 1. Where the books stand today

Measured on main at d2d903c.

| Finding | Evidence |
|---|---|
| No exercise, text or unit carries a VCAA code | `VC2LC` appears 0 times in `content_b1`–`content_b4`. The codes live only in `CFCS_Can_Do_Ladder_v1.md` and the pedagogy reviewer's text-type table |
| One template runs through all 32 units | Books 2 and 3 use the identical sequence of exercise kinds in all 8 units; Book 4 uses 2 sequences and Book 1 uses 7 close variants. Almost every kind occurs exactly 8 times per book, once per unit. Every unit of every book has the same blocks in the same order |
| Book 4's exercise kinds are Book 1's kinds | Book 4 uses match, fill_blank, choose, reorder, true_false, translate, ask_answer, write_sentence: the same drill kinds as Book 1. New characters meet the learner mostly as words to fill in or choose, not in reading and writing for a purpose |
| Book 4 text types are narrow for VCE | B4 texts: dialogue 2, narrative 2, article 1, letter 1, essay 1, speech 1. The VCE Chinese Second Language study design lists 21 text types and 5 writing styles (§3) |
| Book 4 characters and the VCE list overlap little | Of Book 4's 152 new characters, 54 are on the VCE Second Language character list. Across the series, 281 of the 464 characters are on it, and 224 list characters are never taught. `character_progression_v2.json` is byte-exact; changing it is John's ruling (§9) |
| The unit planning frame that accreditation uses is missing | The community-language-school Unit of Work template (`reference/CLS_Template_VCL_UnitPlanner_2025.docx`) asks for numbered achievement standards, content descriptions with codes copied word for word, key language, learning intentions and assessment. No unit records any of this |

## 2. What "done" means

1. Every unit has a **Unit of Work record** in the community-language-school template: the achievement standards it works towards (numbered, VCAA wording), the content descriptions with codes, the elaborations it uses, an essential question, learning intentions, success criteria, key language and a culminating task. These records double as the school's accreditation planning documents.
2. Every exercise, activity, speaking task and take-home day carries the VCAA codes it teaches or assesses: content description and elaboration for all books; for Book 4 also the VCE outcome type and the key knowledge and key skills it practises.
3. **Coverage**: in each book every content description of its levels is taught in at least two units and assessed in at least one; every achievement-standard sentence has evidence in at least one culminating task.
4. **Progression**: every task names the earlier task it builds on (`builds_on`, which may point into an earlier book), and each skill thread climbs without steps back (§5).
5. **No template**: no two units in a book share the same sequence of exercise kinds, and the kinds a unit uses follow from its outcomes.
6. Book 4 tasks take the forms of VCE Chinese Second Language Units 1–2: interpersonal exchange, interpretive tasks on two texts answered in Chinese and in English, and written presentations in named text types and writing styles. New characters in Book 4 are met in reading and used in writing; their components are used to predict meaning (VC2LC10U02), not drilled.
7. All existing gates pass, plus the new curriculum reviewer (§6). The language agent's naturalness verdict still outranks wording choices. John's wording rulings in the ledger hold for any new item.
8. All four books are rendered and the layout reviewer signs them again.

## 3. Data to pull (phase 0)

Everything goes into `textbooks/vcaa/` as structured JSON: verbatim wording, code, source address and date read, plus a short README. A script checks that every code a unit cites exists there.

| Source | What it gives | Status |
|---|---|---|
| Victorian Curriculum F–10 v2.0, Chinese, Second Language Learner F–10 Sequence | Achievement standards and content descriptions, F–2 to 9–10 | In the repo as a text copy (`reference/Chinese_F_10_Sequence__Foundation_Level_10.docx`); to be parsed |
| Same curriculum, **elaborations** for every content description | The worked examples John says were lost | Not in the repo. The official site shows them only inside page sections; a helper reads them from the site with the browser, level by level (about 70 content descriptions, 3–8 elaborations each) |
| Same curriculum, band descriptions | What each level is about, text types and contexts | On the site; pulled with the elaborations |
| Chinese 7–10 Sequence | For comparison only (our learners follow the F–10 sequence) | In the repo |
| VCE Chinese Second Language study design (Units 1–2 from 2019, Units 3–4 from 2020; the VCAA page announces no replacement) | Outcomes, key knowledge and key skills for Units 1–4; themes, topics and subtopics; 21 text types; 5 writing styles; character list; grammar list; exam format | In hand, from John's VCE project |
| VCE Chinese Second Language exams 2022–2025 and examiners' reports | Real task formats and the errors examiners name | In John's VCE project; to be summarised for Book 4 |
| VCAA Advice for teachers, Chinese Second Language | Sample learning activities per outcome | On the VCAA site; pulled if reachable |
| Community-language-school Unit of Work template and sample | The planning frame | In the repo |

## 4. The two anchors

Book 1 and Book 4 are written first and fixed first, as John asked. Books 2 and 3 are then fitted between them.

- **Book 1 anchor (Foundation–Level 2).** The end state is the Level 2 achievement standard: recognise and respond to greetings and instructions, take part in guided activities with formulaic language, locate key words in texts with support, create short spoken and written texts from models using some Hanzi with Pinyin, imitate sounds and tones, notice how Chinese differs from English, and explore language and culture through play. Tasks stay concrete and playful: point, sing, act, sort, draw and label, say with a model.
- **Book 4 anchor (Levels 9–10, bridging to VCE Units 1–2).** The end state is the Level 10 achievement standard, shown through VCE Chinese Second Language task forms. Book 4 stays at Levels 9–10, as ruled in J1, and takes VCE Units 1–2 forms for its culminating tasks:
  - **Interpersonal** (VCE Unit 1 Area of Study 1): an informal conversation on a subtopic, with turn-taking, question forms, self-correction and forms of address.
  - **Interpretive** (Area of Study 2): two texts on one subtopic, summarised and combined in a written answer in Chinese and in English.
  - **Presentational** (Area of Study 3): a written text in a named text type and writing style for a stated audience and purpose.
  - Units take the VCE themes and topics (the individual; Chinese-speaking communities; the world around us). The current Book 4 unit themes are mapped onto them, and changed only where a unit has no fit.
- **Books 2 and 3.** Book 2 sits at Levels 3–4 and reaches into 5. Book 3 sits at Levels 5–6 and reaches into 7–8. This is the ladder's band map and its overlap rule (neighbouring books may overlap by up to one level).

## 5. Skill threads (the progression spine)

Before any unit is written, one table sets out how each skill climbs across all 32 units, from the Book 1 anchor to the Book 4 anchor. Each step names the VCAA code that justifies it. A first sketch of four threads:

| Thread | Book 1 | Book 2 | Book 3 | Book 4 |
|---|---|---|---|---|
| Interacting (C01, C02) | Formulaic greetings and one-word answers in guided play | Ask and answer modelled questions about self, others and the classroom | Sustain exchanges about routines and preferences, and discuss | Informal conversation that adjusts to the other speaker; negotiate a plan; VCE Area of Study 1 shape |
| Mediating meaning (C03, C04) | Find a known word in a picture text and point or say it | Locate key information in short texts and respond | Locate and interpret ideas across a text and respond to suit purpose | Interpret and evaluate two texts on one subtopic; answer in Chinese and English; VCE Area of Study 2 shape |
| Creating text (C05) | Label, copy and complete modelled sentences with Hanzi and Pinyin | Short texts from models (card, note, profile) | Texts with text-type conventions (diary, email, notice, description) | Texts for audience and purpose in VCE text types and writing styles |
| Systems of language (U01–U03) | Sounds and tones; Hanzi and Pinyin match; character components met | Components and radicals as a reading aid; sentence patterns | Comparison with English using metalanguage; cohesion | Components used to predict the meaning of new characters; register and formality |

The other threads (pronunciation and fluency, culture and identity, intercultural comparison) follow the same pattern. The spine also fixes the culminating task for each unit, so that each one stands one step above the last.

## 6. How each unit is rebuilt

1. **Outcomes first.** From the spine, the unit's Unit of Work record is written: achievement standards, content descriptions, chosen elaborations, and the culminating task.
2. **Backwards from the culminating task.** The exercises are the steps a learner needs to reach that task. Exercise kinds are chosen per step, with no fixed slots. A unit may have a short exercise set or a long one, as long as it stays within the page budget the layout already handles.
3. **Texts follow the outcome.** If a unit's outcome needs a text type it does not have, or a second text for an interpretive task, the text is rewritten or a short second text is added. Changes stay within the unit's characters and vocabulary as `character_progression_v2.json` fixes them.
4. **Take-home, activity, speaking and I-can** are rebuilt from the same record, so the whole unit pulls one way.
5. **John's wording rulings** from the ledger (for example 把你的教室画出来, 哪个班, short textbook instructions) go into the author brief as standing rules.

## 7. Reviews and gates

| Gate | Who | New or existing |
|---|---|---|
| Curriculum reviewer | An independent Opus reviewer that did not write the unit. Checks codes, coverage, VCAA wording copied exactly, the achievement-standard evidence, and the VCE forms in Book 4. Writes `CFCS_Curriculum_Reviewer.md` and `vcaa_check.py` | New |
| Progression reviewer | Checks `builds_on` links, that threads only climb, and the no-template rule (it compares the kind sequences of units). Adds to `exercise_check.py` | New |
| Language agent | Naturalness verdict on every new or changed Chinese string; it outranks wording choices | Existing |
| Pedagogy and exercise-design reviewers | Their checks are updated: rules that enforced the template (fixed slots, one radical item per unit) are retired; the rest hold | Existing, updated |
| Validators | Governance, structure, pinyin sync, ladder, pedagogy, exercise checks | Existing |
| Layout reviewer | Re-signs all four rendered books | Existing |

`character_progression_v2.json` stays byte-exact. The ledger is never edited to match content; I write a list of ledger entries the upgrade supersedes, for John to sign.

## 8. Order of work

| Phase | Work | Output |
|---|---|---|
| 0 | Pull and structure the VCAA data (§3) | `textbooks/vcaa/` and its checker |
| 1 | The spine: anchor end states, skill threads, a coverage matrix for all 32 units, and a one-page Unit of Work outline per unit | `CFCS_Progression_Spine.md` and a matrix file. I post a short summary to John here and carry on unless he stops me |
| 2 | Rewrite the anchors: Book 1 and Book 4 in parallel, one author each, then independent review | Content for B1 and B4, Unit of Work records |
| 3 | Fit Books 2 and 3 between the anchors | Content for B2 and B3 |
| 4 | Cross-book review: progression, coverage, language, all gates, fixes until clean | Gate status clean |
| 5 | Render all four books; the layout engineer adds components the new tasks need (two-text spreads, email, notice and blog forms); the layout reviewer re-signs | Four PDFs and HTML files |
| 6 | Update the picture lists, then write the Gemini prompts, including the Book 1 openers already drafted | Prompt packs |

Every helper runs on Opus (run 2 only; superseded 1 Jan 2027: no Opus unless John asks for it by name). Run notes, decisions and model records go in `_archive/run2/` as in earlier rounds.

## 9. What it means for work already signed

- **Layout**: the layout engine, its planner and the layout reviewer's contract carry over. Page breaks will move, and new task forms need new components, so every book is rendered and reviewed again.
- **Pictures**: openers and vocabulary cards depend on unit themes and characters, which stay mostly as they are. Exercise and activity pictures will change. I'd hold picture generation until phase 6, except character reference sheets.
- **Ledger**: item-level rulings lapse for items that are replaced; John's wording rulings carry forward as rules.

## 10. Decisions I have made for John (he can change any)

1. **VCE target for Book 4: Chinese Second Language, Units 1–2**, using its outcomes, text types, writing styles and character list. Second Language Advanced or Language, Culture and Society can be added later as notes.
2. **Book 4 stays at Levels 9–10** (J1), with VCE Units 1–2 task forms for its culminating tasks.
3. **One Unit of Work record per unit**, in the community-language-school template, kept in the repo next to the content.
4. **Character list untouched**: the VCE list overlap (§1) is reported to John, not acted on, because `character_progression_v2.json` is his to change.
5. **Blue card (E59) and 小红 at 15 (E58)** are applied in this round.
