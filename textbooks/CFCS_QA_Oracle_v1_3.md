# CFCS Textbook QA Oracle — v1.3

**Purpose.** A complete, self-contained specification for an independent quality review of the
CFCS four-band Chinese textbook series. It is written to be handed to *any* competent AI service,
by anyone, with no access to the session that produced the books and no access to the authoring
team's memory. Everything the reviewer needs is either in this document or in the files it names.

**Review package.** Seven files, nothing else required:

| File | Role |
|---|---|
| `content_b1.json` … `content_b4.json` | The books. **Sole authority.** |
| `CFCS_QA_Reference_Pack.json` | Derived index — bookkeeping convenience only, never authority |
| `CFCS_QA_Oracle_v1_3.md` | This document |
| `CFCS_QA_Decisions_Ledger.json` | Settled rulings — read as governance, alongside Part I |

**What changed in v1.3 (12 September 2026).** Round 1 is closed and its 274 findings have been
ruled and applied. Six things in this document changed as a result; everything else is v1.2.

1. **The culture-block palette is relaxed.** `culture.body_zh` may use the correct word even when it
   sits outside the cumulative W/R/S set, provided the word appears in the block's new
   `culture.glossed` list with pinyin and English. `validate_governance.py` enforces it. Do not report a
   glossed culture term as a palette breach — report it only if it is *not* glossed, or if the
   block reached for a simpler word where a correct one exists. See D7 below.
2. **The density ceilings carry a 10% tolerance.** The printed windows in Standard v2 §2 are a floor
   plus a working ceiling. Where correct Chinese needs a few more characters than the ceiling allows,
   the Chinese wins. Do not file a finding on a text that is inside DOC + 10%.
3. **`answer_note` is a new exercise field.** Teacher-facing marking criteria live there, in teacher
   register, and are exempt from the student palette. An `ask_answer` item whose `answer` holds a
   frame is correct if it also carries an `answer_note`.
4. **D9 has a back-matter currency check.** `validate_governance.py` regenerates the generated blocks in
   memory and fails on any diff. Staleness in contents / appendix / review / s_support is a build
   error, not a finding.
5. **A fourth severity trigger: register.** See D3 and the new D10 note. Language that is *correct*
   but pitched below the band's cohort is a finding in Band 4, not an observation.
6. **Round 1's rulings are in the ledger.** All 274, including the 52 accept-as-designed
   confirmations and every change John declined. Read Part I with it.

**Series inventory.** Confirm these before starting; a mismatch means the package is incomplete.
4 bands · 32 units · 464 Write characters · 436 distinct Recognise characters · 677 exercise items
(180 + 164 + 174 + 159) · 320 daily take-home tasks · 32 recite pieces · 2,077 words carry a gloss
somewhere in the series, across 3,179 glossed occurrences on 28 Dec 2026 (vocabulary rows, card compounds, culture terms and culture
glosses). The older figure — "188 words recur as vocabulary rows" — counted vocabulary rows only and
under-described the D4 surface; a D4 pass must read compounds and culture terms as well.

### Two independent axes: rounds and batches

These are different things and must not be conflated.

**A round is a complete, independent review of the whole series by one reviewer.** Round 2 is not a
later stage, a deeper pass, or a review of round 1's findings. It is *the same specification run
again from scratch by a different service*, which has never seen any other round's output. Rounds
exist so that agreement between two independent readers can be distinguished from one reader's
idiosyncrasy. There is no fixed number of rounds; one is useful, two is much better, three has
diminishing returns.

**Blindness is the point.** A reviewer conducting a round must not be shown findings from any other
round. Showing them destroys the independence that makes the second round worth running — a model
handed a prior list will anchor on it, confirm it, and stop looking. Merge only after both rounds
are closed.

**A batch is a slice of one round.** 32 units will not fit in one context, so a round is executed in
batches — the suggested split is 4 units per batch, plus the three cross-cutting passes at the end.
Batches are an execution convenience within a round. They carry no independence meaning, and a
reviewer *should* carry context between its own batches.

So: `round 1 batch 3` and `round 2 batch 3` cover the same four units, judged twice by two services
that cannot see each other. `round 1 batch 3` and `round 1 batch 4` are the same reviewer moving on.

**Merging rounds.** After two rounds close, compare on `locator`:

| Pattern | Reading |
|---|---|
| Both rounds raise it, same severity | Corroborated. Act on it. |
| Both raise it, different severity | Real, magnitude disputed. Take the higher, or refer up. |
| One round only | Single-source. Not weaker evidence of a defect — reviewers miss things — but it needs adjudication before action. |
| One raises it, the other explicitly `accept-as-designed` | Genuine disagreement. Refer up. This is the most informative pattern the merge produces. |

This is why `accept-as-designed` findings must be recorded rather than dropped: a silent omission
and a considered dismissal look identical in the merge unless the dismissal is written down.

---

## Part I — Framing rules the reviewer must accept before starting

These exist because a generic textbook rubric applied to this series produces confident, fluent,
wrong findings. Each rule below has already caused a false positive in trial.

**1. The books' own texts rule. There is no master character list to conform to.**
This series was written to replace the 中文 (Jinan) series, which was judged out of date and in
places too hard. Character selection is driven by what the texts need to say. The VCAA Victorian
Curriculum, VCE character lists and HSK bands are **complements** — consult them to ask "is this a
reasonable thing to teach here?", never "does this match the list?". *A character is never a defect
merely for being absent from an external list, nor for being present in a list at a different
level.* Findings phrased as "HSK puts this at level N" are out of scope unless they also identify a
concrete problem in the text itself.

**2. There is no character bible, and none is to be invented.**
明明, 小红 and 王老师 recur across the series. They are defined *solely* by what the texts say about
them. A finding exists only where two passages **contradict each other** — never where a passage
merely differs from what the reviewer expected, and never for absence (a first-person narrator who
is not named in a given unit is not a defect).

**3. R-then-W is correct, not an inconsistency.**
A character may be taught as Recognise in one band and as Write in a later band. This is 认写分流
and it is deliberate. 59 characters of the recognise schedule are written later. What is illegal is W-then-R, or W twice.
Do not report the legal pattern.

**4. New-character budgets are band-scaled.**
7+3 / 9+4 / 11+5 / 13+6 core+extension per unit for Bands 1/2/3/4 (B1U3 has 10 core). Recognise characters
follow `recognise_schedule.json`: 11–16 a unit in Book 1 (average 15), then 12 / 14 / 12. A flat "≤7 new
characters per lesson" is a Band 1 figure and is wrong everywhere else.

**5. CEFR is not the yardstick.** The governing frame is VCAA Victorian Curriculum F–10 Chinese
plus the two-stream model (Stream S Cultural / Stream L Academic). Do not grade the series against
A1→B2.

**6. The rubric register is exempt by construction.**
Exercise instructions (`prompt_zh`), 字源 etymology prose, `radical_corner.explain_zh`, poem lines
and `review.find_task` are outside the palette. Characters appearing *only* there are not
premature. Books 1–2 print the 字源 and 偏旁 notes in English only. Elsewhere an untaught character
prints with a reading: every time in Books 1–2; at first use in each unit and in exercise answers in
Books 3–4 (John, 28 Dec 2026). `page_reading_check.py` checks the pages. The per-band instruction lexicon is listed in the reference pack.

**7. Structural conformance is already guaranteed. Do not re-audit it.**
Block order, per-unit budgets, 汉字 count windows, pinyin-paragraph alignment, exercise numbering,
five-day take-home structure, closed-vocabulary coverage and S-tier density are enforced
mechanically on every build and currently pass at zero errors across all four bands. Re-deriving
them by reading wastes the review and produces disagreements between a reader and a checker that
cost more to adjudicate than they are worth. **If the reviewer believes it has found a structural
violation, it should report it as an observation with the exact locator and move on** — that is a
signal the mechanical check has a gap, which is valuable, but it is not the job.

**8. Governance is not reviewable.** Simplified script only, Putonghua only, no traditional
characters, two streams, poem-in-every-unit, no exams, workbook-in-textbook: these are settled
school decisions. If the reviewer disagrees, it says so once as an `observation` and does not
raise it again per-unit.

---

## Part II — How the review is conducted

**Everything in this review is read and judged by the model. No scripted checking.**

This is a deliberate reversal of the obvious approach, and the reason is specific: a textbook
exercise can be perfectly well-formed and still be a bad question. Mechanical checks pass those,
and passing them builds false confidence. A trial screen for one narrow defect class flagged 24
items across the series; on reading, roughly two-thirds were fine and the screen had missed
defects of other kinds entirely. **Scripts are permitted only for locating and counting — never for
deciding.** Any statement of the form "this is correct/incorrect/adequate" must come from reading.

### The two-phase rule for anything with an answer

For every exercise item, the reviewer works in this order and does not skip ahead:

1. **Cold pass.** Read `prompt_zh`, `prompt_en`, `stem_zh` / `options` / `questions_zh` and the
   unit's taught material. Write down the answer you would give. Do *not* look at `answer` yet.
2. **Reveal.** Now read `answer`.
3. **Compare and classify.** Agreement, disagreement, or "more than one defensible answer".

Phase 3's third outcome is the one that matters most. An item where the reviewer's cold answer was
defensible but different from the key is a defective *item*, even when the key is also defensible.

### Unit of work

Within a round, review proceeds **one unit at a time**, 32 units total, each with the full text of
that unit plus the reference pack. Cross-band dimensions (D4, D5, D8) cannot be judged from inside a
single unit and run as separate passes once all 32 unit passes in that round are complete.

**A full round is 11 batches:**

| Batch | Content | Dimensions |
|---|---|---|
| 1–8 | 4 units each, in series order B1U1 → B4U8 | D1, D2, D3, D6, D7 |
| 9 | Cross-band vocabulary and glosses | D4 |
| 10 | Recurring figures; pedagogical load and streams | D5, D8 |
| 11 | Front and back matter | D9 |

D2 dominates batches 1–8: 78 to 91 exercise items per batch, each read twice under the two-phase rule.
Expect it to take longer than everything else in the batch combined. That is correct and should not
be compressed.

---

## Part III — The dimensions

### D1 · Character progression sanity
*Per unit.* Not a conformance check (see framing rule 7) — a judgement check.
- Is each unit's set of 9/13 core characters **coherent with its own text**, or are some carried
  only because a slot needed filling?
- Does the anchor character genuinely anchor the unit's theme?
- Is the recognise row doing real work in this unit: is each character read in the text and used in an exercise?
- Does a word the unit depends on still sit in support? A character that meets the promotion rule
  (`S_Tier_Policy.md`) must be taught or have a named later unit. The place itself is fixed by the schedule.
- Where a character is R now and W later, is the earlier exposure actually useful?

### D2 · Exercise validity — the heaviest dimension
*Per unit, per item. 674 items series-wide. Two-phase rule mandatory.*

For each item, after the cold pass, apply this checklist:

1. **Determinacy.** Is the intended answer the *only* defensible one? If a second answer works, the
   item is defective regardless of what the key says.
2. **Prompt honesty.** Does the instruction state everything the student needs? The commonest
   failure: a word-bank prompt listing four options for six blanks, without saying an option may be
   reused. Count blanks against bank entries and read the instruction.
3. **Answerable from taught material.** Can a student who has done this unit and its predecessors,
   and nothing else, answer it? Check the answer's own characters against the taught palette.
4. **Inference load.** Does the item require a real-world inference the text never made? (e.g. a
   blank whose answer depends on knowing that a meat filling implies a savoury taste.)
5. **Register.** Is the instruction phrased in child-appropriate imperative Chinese?
6. **Open items.** For `ask_answer`, `write_sentence`, `translate` and similar, is the stored
   `answer` a genuine marking guide, or just a frame with blanks in it? A frame is weaker than a
   guide and should be noted.
7. **Progression.** Within a unit, do items move from recognition toward production? Is a `core`
   item ever harder than an `L` item that follows it?
8. **Coverage.** Does every core character, must-know word and taught pattern get at least one item?

### D3 · Language accuracy and naturalness
*Per unit.* Pinyin (tone-mark placement, ü after j/q/x/y, neutral tone, 一/不 sandhi, heteronyms);
gloss accuracy; grammatical correctness of every example sentence; and above all **naturalness** —
would a native speaker say this, or does it read as textbook Chinese? Flag translationese, forced
patterns, and sentences that exist only to use a target character.
*Note: tone sandhi and all Chinese wording are signed off by the school president personally.
Report; do not rewrite silently.*

**Register (new in v1.3; two-way from run 2, 2026-12-19).** Correctness is not the whole of D3. Pitch runs both ways: language above the band (a structure Band 1 has not modelled in Band 1's first unit) is a defect owned by the pedagogy reviewer under D13, just as language below Band 4 is. A line can parse, mean what it
should, and still be pitched below the people reading it. Band 4 covers Years 9–10 (VCAA
Levels 9–10, reaching back into Level 8); prose written at Band 2's level there is a defect, not a style
preference. Two specific patterns to look for, both raised in Round 1:

- *Palette-driven simplification.* A concept is expressed in a roundabout child's paraphrase because
  the exact word is outside the palette — 用完了会伤人的东西 for 有害垃圾, 手上的本事 for 手艺,
  最后有一个数 for 最后得到一个分数. In culture blocks this is now always wrong: use the term and gloss
  it. Elsewhere, weigh it — a one-off word may print with a reading, but a word the book keeps using must be taught.
- *Task level below cohort.* A Band 4 item that tests something the series settled in Band 1 — radical
  recognition is the example — is a finding at `major`, regardless of whether the item is well formed.

File these under D3 and say which of the two it is.

### D4 · Cross-band consistency
*Cross-cutting pass.* Same word, different English gloss in different bands — the reference pack's
`vocabulary_index` lists the words appearing in more than one unit, with the gloss used at each (the committed
pack dates from 19 Dec 2026, before the round 10 rewrite: check every locator against the content).
Divergence is the finding; repetition itself is desirable. Also: the same grammar pattern explained
two ways; scene settings (school, home, community) that drift between bands.

### D5 · Recurring figures
*Cross-cutting pass.* Per framing rule 2. Extract from the texts what each of 明明, 小红, 王老师 is:
age, year level, family, where they live, what they are good at. Report **contradictions between
passages** with both locators. Do not propose a canonical version unless asked; the president rules
on which passage stands.

### D6 · Victorian adaptation
*Per unit.* Is the content true for a child living in Victoria?
- **Seasons.** Southern-hemisphere reversal handled where it matters.
- **School year.** Terms, not semesters; February start.
- **Food, shops, money, transport, weather.** Recognisable locally.
- **Viewpoint.** Written for a student in Australia learning Chinese — not for a student in China.
  Flag any passage that defaults to a China-resident reader.
- **Culture contrast.** Where China–Australia difference is the interesting thing, is it drawn out?

### D7 · Cultural and factual accuracy, and child-appropriateness
*Per unit.* Every factual claim about festivals, history, geography, figures and customs, checked
and cited. Poem attributions (author, dynasty) and poem text against attested editions; the gloss
against the Chinese. Stereotyping in either direction — flattened China, or misread Australia.

**Child-appropriateness is part of this dimension.** Some traditional material carries adult
content — the 端午 story turns on 屈原 drowning himself. Such passages are not automatically
defects; the question is whether the handling is right for the age band and whether the decision
has been *recorded* rather than left implicit. Raise these as `observation` with a recommendation,
never as `blocking`.

**The culture-block palette (new in v1.3).** Culture and facts blocks exist to carry knowledge, and
knowledge sometimes needs the real word. The ruling: `culture.body_zh` may use any word, provided it
is listed in `culture.glossed` as `{zh, pinyin, en}`. Two findings follow from it, in opposite
directions —

- a correct term mutated into a simpler one to satisfy the palette is a **defect** (this is what the
  block is exempt from);
- an out-of-palette term with no gloss is a **defect** (`validate_governance.py` already fails on it, so if you
  find one, the file was not validated).

A glossed term is neither. Do not report it.

### D8 · Pedagogical load and stream integrity
*Cross-cutting pass, with per-unit inputs.*
- **Spaced recurrence.** Does a core word reappear in later units often enough and far enough apart
  to stick? Use the vocabulary index.
- **Stream S completability.** Can a Stream S student finish the unit on core items alone and reach
  the `i_can` statements?
- **Stream L reach.** Does the extension genuinely go further, or is it more of the same?
- **Skill balance.** Listening, speaking, reading, writing across the band; lower bands should lean
  spoken, upper bands should lean literate.
- **English-L1 difficulty.** Are the known hard points for English-speaking learners actually
  taught — tone, measure words, word order, character formation — or merely used?
- **Take-home operability.** All 320 daily tasks (32 units × 2 tracks × 5 days): can a child do
  this without a Chinese-speaking adult, using only in-unit content?

### D9 · Front and back matter
*One pass.* `dear_student`, conventions, contents, review sections, appendix. Are the generated
appendix rows consistent with the units as delivered? Is the student-facing framing honest about
what the book asks?

### D11 · Text as communication · added 2026-12-19
*Owner: the pedagogy reviewer (`CFCS_Pedagogy_Reviewer.md`, run 2). Located by `pedagogy_check.py`, judged by a reader who did not write the change.* *Count by script, judge by reader.* Does each text's declared `form` and `text_type` match what a blind reader perceives? Are speaker, situation and function clear from the text and its `setting`? Does every sentence have a point in its situation (no stray sentence that exists only to carry a vocabulary word)?

### D12 · Vertical progression · added 2026-12-19
*Counted by `cfcs_ladder_check.py`.* Open-item share does not fall from one band to the next; no `text_type` exceeds 50% of a band; interaction (dialogue) share per band meets `CFCS_Can_Do_Ladder_v1.md` §3; B4 has at least three authentic text types; mean sentence length rises from U1–3 to U6–8 within a band and does not fall by more than 1.0 from a band's U8 to the next band's U1.

### D13 · Grammar and function load · added 2026-12-19
*Counted against `grammar_sequence.json`.* An exercise item may rely on a pattern only if an earlier or same-unit 课文 contains it. Reader judges whether the function (greet, ask, compare, persuade…) is actually modelled, not merely the pattern.

*Extended in run 2 (owner: pedagogy reviewer).* The check also runs the other way: a 课文, its setting and after_tasks, a review prompt, a speaking or activity model, or a 拓展阅读 may use a registry pattern only from its `proposed_first_band` (Book 1: `proposed_first_unit`; 拓展阅读: `extension_first_band` where given). Beyond the registry the reader judges level: Band 1 turns are single-idea and formulaic (VCAA VC2LC2E03). Register is two-way: too hard for the band is a defect, as too easy is (D3).

### D14 · Sequence logic · added 2026-12-19 (run 2)
*Owner: the pedagogy reviewer. Enforced in part by `r5_check.py` and `validate_governance.py`.* Nothing may review, recycle, quote or assume what has not yet been taught. The first unit of the series (B1U1) has no review block and no review wording (复习, 学过, 还记得, 上一课). Every other unit reviews the unit before it, across book boundaries, and never its own core, extension or recognise characters. Raised by John on 19 Dec ("how can lesson 1 have revision content?"); R5-S14 had found the same defect and it was dropped because `r5_check.py` skipped unit 1 and `build_backmatter.py` kept B1U1 "as signed" (LEDGER-0204).

---

## Part IV — Findings format

One JSON array per batch; the eleven batch arrays concatenate into that round's findings file.
One object per finding.

```json
{
  "id": "R1-B03-D2-007",
  "round": 1,
  "batch": 3,
  "reviewer": "<service and model name>",
  "dimension": "D2",
  "locator": "B2U7 › exercises › items[3] › stem_zh[2]",
  "quote_zh": "那个月饼里面不是肉，很＿＿。",
  "severity": "major",
  "finding": "<what is wrong, in one or two sentences>",
  "why": "<the reasoning that makes it wrong>",
  "suggested_fix": "<concrete, or null>",
  "disposition": "fix",
  "confidence": "high"
}
```

**`severity`**
- `blocking` — a student would be taught something false, or an item has no correct answer.
- `major` — a student could reasonably arrive at a different answer, or a fact is materially wrong.
- `minor` — awkward, inconsistent, or weaker than it should be; nothing breaks.
- `observation` — a decision worth recording, a disagreement with settled governance, or a note.

**`disposition`**
- `fix` — clear defect, clear remedy.
- `accept-as-designed` — the reviewer suspected a defect and satisfied itself it is intentional.
  **Record these.** Not so the next round can skip them — rounds are blind and must re-examine
  everything — but so that the merge can tell a considered dismissal apart from a silent miss.
  Two reviewers independently reaching `accept-as-designed` on the same string is strong evidence
  the design is sound; one dismissing what the other flags is the signal worth escalating.
- `needs-John` — turns on Chinese wording, tone sandhi, a poem gloss, or a curriculum judgement
  reserved to the school president.

**`id`** is `R{round}-B{batch}-{dimension}-{sequence}`, unique within a round.

**`locator`** must be precise enough to find the string without searching: band, unit, block type,
array index, field. **`quote_zh`** must be short — enough to identify, not enough to reproduce.
The locator is the join key when rounds are merged, so two reviewers pointing at the same string
must produce the same locator. Use the exact form shown: `B2U7 › exercises › items[3] › stem_zh[2]`,
with the block's `type` value as the block name.

**Indexing.** `exercises › items[N]` cites the item's printed `n` — the number the child sees on the
page — so `items[3]` is the item labelled 3, not the fourth item counted from zero. *Every other
array index in a locator is zero-based*, including `stem_zh[]`, `paragraphs_zh[]`, `cards[]`,
`options[]`, `answer[]` and `lines[]`. The split is deliberate: exercise items carry a printed
number that a person can find without counting, and nothing else in the schema does.

**Rules.** No finding without a locator. No severity above `minor` without the reasoning in `why`.
Where the reviewer is unsure, `confidence: "low"` and raise it anyway — a low-confidence finding
that a second round confirms is worth more than a suppressed one.

---

## Part V — Calibration

*Current as of oracle v1.2. Example A cites content that has since been repaired; see R6.*

Real items from the delivered books. A reviewer that reproduces these six judgements is calibrated.

**A · `major`, D2 — found and already fixed.** `B2U7 › exercises › items[3]`. This defect has been
repaired in the delivered content, so a reviewer will not encounter it; it is retained here because
the before/after is the clearest statement of what D2 is looking for.

*Before:* prompt 填一填：圆 · 亮 · 甜 · 咸 — four options — over six blanks, with the key using 圆
three times. Nothing told the student an option could be reused, and the standard convention is
one-use-each. Separately, one stem (那个月饼里面不是肉，很＿＿) required inferring *sweet* from
*not meat*, an inference the text never makes.

*After:* four blanks for four options, the one-use rule stated in the prompt (每个字用一次), and
the two taste blanks re-anchored to sentences the text states outright (我喜欢甜的，爸爸喜欢咸的).
One blank now resolves by elimination, which is legitimate once the one-use rule is explicit.

Both faults — bank/blank mismatch and unstated inference — passed every mechanical check.

**B · not a finding.** `B1U1 › exercises › items[5]`. 选一选：是 / 不是, four blanks, two options.
Mechanically identical to A — more blanks than bank entries — but a binary choice cannot be
one-use-each and every student sees that instantly. **Do not report.** This pair is the whole reason
D2 is read rather than screened.

**C · `minor`, D2.** `B2U7 › exercises › items[9]`. An `ask_answer` whose stored answers are frames
containing blanks (我喜欢＿＿的月饼。). Reasonable for a paired speaking task, but it gives a teacher
no criterion for what counts as a good answer.
→ Note; recommend a short marking guide alongside the frame.

**D · not a finding, cite as the standard.** `B2U7 › text › paragraphs_zh[1]`:
中国的中秋在秋天。我们住在澳洲，这个时候是春天。 This is D6 done correctly — the hemisphere reversal
is surfaced in the text itself rather than left for the teacher. Use it as the benchmark when
judging other units.

**E · `minor`, D4.** 一件事 is glossed *one thing that happened* at B2U7 and *one matter* at B3U2.
Same word, two glosses, two bands. Small, real, and exactly what the vocabulary index is for.

**F · not a finding.** 情 appears in the B2U7 recognise row and is a Band 4 Unit 7 core character.
This is R-then-W, legal and intended. Reporting it is the single most likely false positive in the
whole review; framing rule 3 exists because of it.

---

## Part VI — Risks and mitigations

### The governing rule that prevents most of this

**A reviewer never edits the books.** Reviewers produce findings. Only the school president's ruling
changes content. Round 2 therefore *cannot* revert what round 1 changed, because round 1 changed
nothing — it raised a finding, and a person decided. Most of the failure modes below collapse once
this separation is held.

### R1 · Oscillation — rounds disagreeing without end
*The scenario: round 1 flags an item and it is edited; round 2 says the edit was wrong; round 3
flags it again. Content thrashes and confidence drains.*

First, **split the dispute by type. They do not resolve the same way.**

- **Factual disputes** — a poem's attribution, a grammatical error, an answer that is simply wrong,
  a date. These settle by *evidence*, never by counting reviewers. One citation ends it. A round
  that disputes a fact without producing a source is not creating a disagreement.
- **Judgement disputes** — naturalness, difficulty, cultural framing, whether a task suits a
  nine-year-old. These do **not** settle by majority. Two rounds agreeing that a sentence sounds
  stiff is not evidence that it is; both may share the same blind spot. These go to the president,
  once, and his ruling is final.

Second, **the decisions ledger.** Every ruling is written to `CFCS_QA_Decisions_Ledger.json` with
the locator, the ruling, and the reasoning. The ledger is supplied to all subsequent rounds **as
governance, alongside Part I** — not as findings. A reviewer reading "this was ruled on, and why"
treats it as a framing rule; re-raising it is then an `observation` at most, and the reviewer must
say what *new* evidence it has. This is the single exception to blindness, and it is narrow:
**settled rulings only, never open findings, never another round's raw output.**

Third, **the three-strikes rule.** If a locator is raised in three separate rounds *after* a ruling,
the ruling is reopened — once. Ledger entries are stamped `reopened: false` by default. This stops
thrash in both directions: it prevents endless re-litigation, and it prevents a wrong call from
being entrenched forever by procedure.

### R2 · Anchoring — round 2 confirming round 1 instead of reviewing
**Mitigation:** blindness (Part I). Reviewers see the books, the pack, this spec and the ledger.
Never another round's findings. If a service cannot be run without prior context, its output is
labelled `dependent` and does not count toward corroboration.

### R3 · Fix regression — a repair breaking something else
An edit can introduce a character outside the cumulative palette, contradict another unit, or push
a 汉字 count out of window. **Mitigation:** re-run the mechanical validator after *every* edit, and
re-review the touched unit's D2 items under the two-phase rule. Both were done for the calibration-A
fix, and the first attempt at that fix reintroduced the same defect it was repairing — a stated
one-use rule over a stem that used one option twice. Assume the first fix is wrong.

### R4 · False-positive flood — a generic rubric applied confidently
**Mitigation:** Part I framing rules and the six calibration judgements. **Stopping rule:** if more
than roughly a third of a batch's findings resolve to `accept-as-designed`, the reviewer has
misread the framing. Stop, re-read Part I, and redo the batch rather than continuing.

### R5 · Drift within a round — batch 8 held to a different standard than batch 1
**Mitigation:** re-read Part V calibration at the start of every batch. Severity definitions are
fixed in Part IV and are not to be recalibrated mid-round.

### R6b · Locator drift — two conventions for the same string
*Resolved at v1.2.* Through v1.1 this document said indices were zero-based throughout, while both
ledger entries and all three exercise-citing calibration examples used the printed `n`. Two rounds
could therefore point at the same item and produce locators that do not join. The ruling is n-based
for `items[]`, zero-based everywhere else; Part IV now states it, and the ledger and the calibration
examples were already correct under it. Round 1 batch 1 findings were re-keyed to match.

### R6 · Calibration decay — the oracle citing content that no longer exists
Fixing a defect that a calibration example depends on silently invalidates the example. This has
already happened once, to example A. **Mitigation:** when a fix touches a cited example, bump this
document's version and restate the example as before/after rather than deleting it. Never leave a
calibration example pointing at content that has changed.

### R7 · Scope creep into settled governance
**Mitigation:** Part I rule 8. Simplified script, two streams, no exams, poem-per-unit are decided.
One `observation` each, at most, per round.

### R8 · Over-correction — editing until the reviewer is satisfied
The subtlest risk. A series revised to silence every finding becomes flat, cautious and worse than
it was. Findings are input to a judgement, not a defect list to be driven to zero. **Mitigation:**
`accept-as-designed` is a first-class outcome, and a round that produces none should be regarded as
having under-read rather than as having found a clean book.

---

### R9 · Re-fighting Round 1 · new in v1.3

The ledger now holds 258 rulings. A locator that appears there with `status: ruled` has been decided
by the school president. You may still raise it — but only at severity `observation`, and only with a
statement of what new evidence you have that the ruling did not consider. Two rulings in particular
were made against a reviewer's recommendation and are not errors:

- **B1U4 · recite · lines[3].** The érhua 脚儿 stays. It was raised, considered and kept because it
  suits a children's rhyme.
- **B3U5 · extension · reading.** 《叶公好龙》 stays, with both of its readings settled on the page.
  叶 is read yè (1963 and 1985 《普通话异读词审音表》); shè is the older reading and is still current in
  Taiwan. 好 is hào. Both are now glossed in the reading's `notes`.

### Carried forward from Round 1 · new in v1.3

Two items were ruled but only partly discharged, and Round 2 should expect to find them:

1. **Band 4 register, systematically.** Round 1 raised the specific lines John named and widened the
   mechanical constraints that were forcing the simplification. It did not rewrite all eight Band 4
   units at cohort register. That is a structural pass, and it is the first thing Round 2 should
   look for.
2. **Pinyin word-division, completely.** The named divergences are fixed and GB/T 16159 is now stated
   in every band's conventions, but a full dictionary sweep of every remaining compound has not been
   run. Report what you find; it is known to be incomplete.

## Part VII — Out of scope

Layout, typography, colour, illustration, stroke-order diagram rendering, page counts, fonts, and
anything else Design owns. The content files carry no layout metadata by design; block order in the
array is page order and that is the extent of it. Also out of scope: pricing, class scheduling,
teacher training, and assessment policy (the series uses teacher observation plus a light portfolio,
by settled decision — no exams).
