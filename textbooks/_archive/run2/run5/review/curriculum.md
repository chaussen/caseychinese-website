# Run 5 · curriculum and progression review (series, Books 2–3 in depth)

Reviewer: independent curriculum and progression reviewer under `textbooks/CFCS_Curriculum_Reviewer.md`. Model: Opus (claude-opus-5-5). Not the author of any book, record or spine. Read-only: no book, record, spine, ledger or `character_progression_v2.json` touched; no git. Findings with exact wanted text: `curriculum.jsonl` (27: **A 1, B 21, C 5**).

Read: `REVIEW5_COMMON.md`, `run4/REVIEW_COMMON.md`, the contract, both spines, all 32 Unit of Work records, `content_b1–b4.json`, the B1 and B4 raise reports. Language and idiom are out of lane; no wording finding is made on Chinese.

## 1. Machine checks (C1–C8)

| Check | Result |
|---|---|
| `python3 vcaa_check.py 1 2 3 4` (V1–V7) | 0 fail, 0 advisory |
| `python3 exercise_check.py --book N`, N = 1–4 (ED13 and the rest) | 0 fail, 0 advisory for each book |
| Cross-book item references (my script: every `BxUy item/step N` in a record's `builds_on`, resolved against the current books) | 2 stale after the Book 1 raise (B2U1 n2, B2U3 n11 point to B1U8 item 12, which is now the New Year card; the diary is item 11). All others resolve to the item they describe. |
| Student-facing strings (prompts, I-can, take-home, activities, headings; answer notes and scripts excluded) searched for curriculum and marking words | Books 1–3 clean. Book 4: "informative/persuasive writing" in B4U3 I-can and item 16, "criteria" in B4U8 item 15 (the contest notice's own criteria). These are subject metalanguage a VCE-bridging student uses, not curriculum explanation; no finding. |

## 2. Alignment is real? (C9, sample of Books 2 and 3)

Seventy `exercise_map` entries read beside their items (four or five per unit; more where an entry is the only teaching of an assessed code). Verdict per entry on the cited elaborations.

| Book | Sampled | Met | Partial | Not met |
|---|---|---|---|---|
| Book 2 | 36 | 25 | 11 | 0 |
| Book 3 | 34 | 24 | 5 | 5 |

Per unit (item: verdict):

- **B2U1** 1 met (4C02/e3) · 3 partial (U01/e4 explains Pinyin as a tool; the item only matches) · 5 met · 10 partial (C03/e2 is "viewing images"; the item reads two texts into a table) · 15 partial (4C05/e5 is a nature scene or monster).
- **B2U2** 1 met (roll call, 4C01/e2) · 7 met (6U02/e8 squares and punctuation) · 9 partial · 10 met (eye exercises, U04/e9) · 15 partial (U02/e7 subject + 是 for a planned note).
- **B2U3** 2 met (C04/e6 gestures) · 3 met · 13 met (6C03/e2 and e7, predict then listen) · 16 partial (journal cited only as "writing the date").
- **B2U4** 4 met (rhyme from Pinyin) · 5 met (voicemail, C03/e3) · 6 partial (yāo cited as a word that does not translate) · 15 met (6C05/e6 week calendar).
- **B2U5** 1 met · 6 met (measure words against English) · 10 partial · 12 met (treasure hunt) · 16 partial (10 and 16 carry only the Aboriginal-languages elaboration).
- **B2U6** 1 met (贝, 買/賣) · 9 met (packaging, C03/e9) · 10 met (我要, U04/e10) · 18 partial (recount cited as SVO expansion).
- **B2U7** 1 met (half a story, C03/e4) · 3 met (吗 = 口 + 马, 6U03/e1, the elaboration's own example) · 11 met · 14 met.
- **B2U8** 4 met (哥哥 for an older friend, C04/e3) · 11 met (哪里哪里, 6U04/e1) · 12 met (birthday chart) · 15 met (language portrait) · 18 partial.
- **B3U1** 4 partial · 9 **not met** (a notice read, cited as creating texts) · 13 met (signs for a grandmother, 6C04/e2) · 16 met.
- **B3U2** 2 met (饣 + 反) · 3 met (一般来说, 8C03/e1) · 6 **not met** (verb-object pairs cited as two-syllable nouns) · 12 met (doctor visit, 6U04/e8) · 13 met (restaurant register, 8U02/e10).
- **B3U3** 1 met · 4 met (guess the meaning part in a sentence) · 9 met (brochure and timetable) · 10 **not met** (metro map cited as comparing social language).
- **B3U4** 3 met (traditional forms) · 6 **not met** (越……越 with a geography follow-up cited as a grammar comparison) · 10 met (penfriend email) · 11 met.
- **B3U5** 2 met · 3 met (纟 guess-then-check) · 9 partial (the VC2LC8U03 code on this item is not met) · 10 met · 12 met (diary as a character, 8C03/e5).
- **B3U6** 3 met (青 family, the elaboration's own example) · 7 partial (8U02/e5 tense not touched) · 8 met (machine translation) · 13 met.
- **B3U7** 1 met · 2 **not met** (bins cited as Aboriginal loan words) · 9 met · 15 partial.
- **B3U8** 2 met · 5 met · 7 partial · 10 met (praise and globalisation, 8U04/e1).

Judgement: alignment is real for the large majority; many items use the elaboration's own example. Two patterns account for most weak entries: Book 2 writing items cite a grammar elaboration instead of the creating-text description (one grouped B finding), and five Book 3 entries carry a second elaboration the item does not touch (five B findings with exact replacements). None changes coverage: V5 still passes after every proposed change.

## 3. Coverage and achievement-standard evidence (C10, C11)

Every code marked `assessed` in Books 2 and 3 was checked against its unit's checklist.

- **Level 4 (Book 2).** All ten sentences evidenced. AS9 is real only in B2U5 ("the order of place and direction explained"); the B2U8 claim has no comparison in its checklist (B). AS5's Pinyin half is thin in both claimed units (B; one checklist phrase fixes it).
- **Level 6 (across Books 2–3).** Ten of eleven sentences evidenced as claimed. **AS10** is claimed by B2U8 and B3U4, and neither checklist compares language structures with English (B3U4's "comparisons" compare places). B3U5 does record it but does not claim it. This is the one **A** finding: a record claim false in every unit that carries it. The fix is teacher-side only (move the claim; add the comparison to B2U8).
- **Level 8 (Book 3).** All nine sentences have a claimed unit. AS8 (metalanguage) rests on B3U5 alone, whose checklist names it, but **no item in B3U5 practises the analysis it asks for** (subject, verb, object of an idiom), and the map gives VC2LC8U03 to an item that only asks about the story (B, with a concrete item 4 addition). AS7's first half (role of character components) is recorded by no checklist (B; B3U6 checklist addition).
- Assessed codes not named in a checklist where another unit also assesses them: B2U8 VC2LC4U03 (covered by the B2U8 finding); B3U6 VC2LC8U02/e5 (C).

## 4. Progression (C14), thread by thread across 32 units

Junctions asked for:

- **B1U8 → B2U1.** B1U8: a copied-and-changed four-line card, 拜年, one spoken sentence. B2U1: six sentences of the child's own, in time order, presented, and a classmate's question answered. One clear step up. ✓
- **B3U8 → B4U1.** B3U8: three-minute recorded conversation from a key-word cue card, explaining customs with reasons, asking back, checking meaning, comparing; reviewed. B4U1: three minutes unscripted with a new partner, no cue card, Level 9–10 question forms, self-correction. One step. ✓ in substance, but the B4U1 record still rests on "Book 3" in general and names neither B3U8 nor B3U5's first guess-then-check (B), and B4U1 item 16 repeats B3U8 item 17 unchanged (B).

Threads:

| Thread | Verdict |
|---|---|
| 2.1 Interacting | Culminating tasks climb without a step back: answer one question (B2U1) → negotiate to agreement (B2U4) → haggle (B2U6) → visitors' own questions (B2U7) → interview with follow-ups (B2U8) → unprepared questions on a tour (B3U1) → two-text negotiation (B3U3) → chaired meeting (B3U7) → cue-card conversation (B3U8) → B4U1. One guided step steps back: B3U8 item 15 repeats B3U2's group plan after B3U7's chaired meeting (B). |
| 2.2 Mediating and interpreting | The two-text thread is real and climbs: B1U2 item 13 → B2U1 item 10 → B2U5 item 10 (three texts) → B2U8 item 8 → B3U3 item 9 and culminating task → B3U6 item 7 → B3U7 item 8 (written + heard) → B4U1 item 9 → B4U2 culminating task. English-medium work climbs from "say what it means" to judging a machine translation (B3U6 item 8). |
| 2.3 Creating text | Length and independence climb: captions and six sentences → four-part note → journal → invitation → six-to-eight-sentence introduction → profile → tour script cut to a cue card → recipe → itinerary → 150–200-character email → biography and play → 150–180-character blog and comments → 180–220-character proposal letter → reflective diary → Book 4. Two small dips (B2U2's note after B2U1's recount; B3U6's blog after B3U4's email) come with a new text type and audience; accepted. |
| 2.4 Pronunciation | Climbs (tone changes of 一 → initials → tone pairs → rhythm → regional forms → homophones and luck → own recording reviewed). The self-review step does not climb into Book 4 (B4U1 item 16 finding). |
| 2.5 Hanzi and systems | Components climb as the spine says, from a meaning part (日, 讠, 雨) to side forms (扌, 𧾷) to sound parts (吗, 饭, 青) to guess-then-check in a sentence (B3U5 item 3), which Book 4 uses for every new character. Metalanguage climbs except at B3U5 (finding). |
| 2.6 Culture and identity | Book 2 notices same and different, Book 3 explains a custom with its reason and reflects on identity, Book 4 evaluates. The Country thread is consistent across Books 2–4 (same Chinese names, Bunurong for the school). ✓ |

`builds_on` links: of the cross-book links, all but two resolve to the item they describe (the two stale B1U8 numbers, B). Four within-series links name a same-slot item that does not prepare the step (B, exact replacements given).

## 5. No template (C16)

ED13 and the kind-sequence check pass in all four books. Compared move by move (purpose, set-up, prompt):

- **Book 2, culture answered in English**: six of eight units (twice in B2U2). The spine says this move was capped; the `read_answer` items are the same move under another kind. B; the second B2U2 one is the one to change.
- **Book 2, whole-class mingle survey**: four units. Three add something; B2U7 item 12 does not. B, with an information-gap replacement on the item 10 poster.
- **Books 2–3, "build from cards, write the English under it, mark what moved"**: B2U4 item 8, B2U8 item 5, B3U3 item 5 (+ B2U5 item 7 variant). B; B2U8 item 5 becomes a "human sentence" move.
- **Book 1, true/false on the 课文**: the raise made it three units (U1, U2, U8) with one prompt. B; B1U2 item 12 becomes a picture task.
- Declared threads that do climb and are not templates: the component step in every unit, the two-text thread, diary or journal entries in B2U3, B3U2, B3U5, B3U8 (recount → imaginative → reflective), planning in groups in Book 3 (dish → cast list → chaired meeting), except the B3U8 item 15 step back.
- Book 3 returns to hearing the 课文 with books closed in four units after Book 2 moved to reading first (C).

## 6. Text types and writing styles (spine §5)

Book 2 produces recount, note, journal entry, forecast script, planner, invitation, labelled map with introduction, price board, list, poster, report on classmates, profile, reply card; styles personal, informative, imaginative (no persuasion, by design). Book 3 produces text message, tour script, recipe, diary entries, postcard, itinerary, pitch, email, biography, play script, blog, comments, vlog, minutes, proposal letter, riddle, WeChat message; all five styles. With Book 4's 18, the series now reaches all 21 VCE text types: Book 3 supplies blog, biography and journal entry, the three the anchor spine found missing. Writing tasks in Books 2–3 state reader, purpose and length; the persuasive line climbs from B3U3's pitch through B3U6's blog to B3U7's letter, which B4U3's formal reply builds on. ✓

## 7. No curriculum wording on student pages (C1, C17)

`vcaa_check.py` V1 passes for all four books; my wider search of student-facing strings finds nothing in Books 1–3. No I-can statement, heading or take-home line explains a curriculum or a marking scheme. ✓

## 8. Most important findings

1. **A · Level 6 AS10 evidence is false where claimed** (B2U8, B3U4) and unclaimed where real (B3U5). Record-only fix, plus one checklist step in B2U8.
2. **B · B3U5 assesses metalanguage it never teaches.** The only evidence for Level 8 AS8 asks students to explain an idiom with subject, verb and object; no item practises this, and item 9's VC2LC8U03 citation is not met. Add the analysis to item 4 (exact text given).
3. **B · Book 2 templates under new kinds**: culture answered in English in six units, mingle survey in four, the "cards + English gloss" move in three units across Books 2–3; plus Book 1's true/false now in three units after the raise.

## 9. Gate (contract §6)

| Book | C1–C6, C8 | Open A | Open B | Curriculum side |
|---|---|---|---|---|
| Book 1 | 0 fail | 0 | 1 (template) | not yet PASS: B open |
| Book 2 | 0 fail | 1 (shared with B3) | 9 (two shared with B3) | not yet PASS |
| Book 3 | 0 fail | 1 (shared with B2) | 11 (two shared with B2) | not yet PASS |
| Book 4 | 0 fail | 0 | 2 (B4U1 record links; item 16) | not yet PASS: B open |

Every B is either a record edit or one prompt change; none needs a text rewritten. Once fixed or answered by John, all four books can sign PASS on this side.
