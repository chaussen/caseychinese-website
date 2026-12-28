# Run 5 · exercise-design review of the items added to Books 1 and 4, and the Book 4 rulings

Reviewer: independent exercise-design reviewer (read-only). Scope: the 45 items added to Book 1 (18 per unit) and the 29 items added to Book 4 (16–17 per unit), the Acknowledgement of Country in B4U4 and B4U8, and the 华侨 changes in B4U6 (课文 paragraph 3, 侨 card, 外籍华人 row, item 1 key, new item 6, i_can). Files read: repo `content_b1.json`, `content_b4.json`, `vcaa/units/b1u01–08.json`, `b4u01–08.json`, `vcaa/vc2_elaborations.json`, `vcaa/vce_chinese_sl.json`, the illustration manifest, and both raise reports. Findings, with exact wanted text: `added_b1_b4.jsonl`.

**Totals: A 1 · B 10 · C 15.**

## Checks (run in the repo, `textbooks/`)

| Check | Result |
|---|---|
| `python3 exercise_check.py --book 1` | Book 1: 0 fail, 0 advisory |
| `python3 exercise_check.py --book 4` | Book 4: 0 fail, 0 advisory |
| `python3 vcaa_check.py 1 4` | 0 fail, 0 advisory |

The repo `content_b1.json` is the same as the author's work copy. `content_b4.json` differs from the work copy only in one pinyin field (`wa` in the repo, `wā` in the work copy). One slip on my side: a `git status` ran inside a pipe to `head -0` early in the session. It changed nothing and its output was thrown away.

## What I checked for each added item

For each item I checked:

- it gives real practice with one purpose
- it is not a near-duplicate of another item in its unit, or of the take-home, activity or extension
- it can be done and marked as printed
- it sits in the right place in the unit's climb
- its key is not shown on the page
- its kind label is true
- its exercise_map codes and elaborations match the item (read against the VCAA text)
- its renumbering and every 第N题 / item N reference resolve to the right item

For Book 1 I also checked:

- the pinyin fields: every new item carries the same pinyin fields as the older items of its kind
- the pictures: B1U6 item 5 and B1U8 item 3 reuse the unit's own cards through `reused_at`

All cross-references in both books (86 in Book 1, all in Book 4) point to the intended items, including the take-home references.

## Book 1: 45 added items

The additions are mostly good. Highlights:

- The connected listenings (U1 3, U2 3, U3 5, U4 9, U6 5, U8 3) give each unit its first multi-sentence listening. The distractors are well chosen.
- The new model texts lead straight into the culminating tasks: U2 16 and U3 16 model the final talk and report, and U4 14 rehearses describe-and-draw from reading.
- The U7 note and the U8 invitation bring in a new text type each.
- The interaction games (U5 15, U7 13) are real V不V and 是不是 practice.
- U4 gets its first in-class writing (item 3).

All keys checked are correct. Where the 课文 is the source (U1 3, U2 12, U8 10), I checked each answer against it.

Pass, no finding: U1 3, 7, 10, 16 · U2 3, 6, 9, 12 · U3 2, 5, 10, 14, 16 · U4 3, 4, 6, 9, 14 · U5 7, 15 · U6 5, 7, 9, 11 · U7 2, 5, 9, 11, 13, 15 · U8 3, 8, 10, 13, 16.

Findings:

- **B · U1 item 9** is a near-duplicate of item 8, placed right after it. Both are tracing items with the same instruction; only the characters change. Fix: after tracing, children write each character into a 课文 sentence.
- **B · U1 item 13**: 文文's self-introduction repeats the unit's own extension reading 《我们班》 almost line for line, and asks nearly the same questions. Fix: use 喜欢 and a 是不是 question instead.
- **B · U4 item 13** uses the same copy-and-change frame as item 17. Its own answer note says "item 17 uses the same two patterns". Fix: make it the written form of the item 12 comparison (我的……，你的……；我们的……一样……).
- **B · U8 item 9**: the line 阿姨回家了 cannot take 再见, because she has already left. Fix: 阿姨要回家了.
- **C**:
  - U5 9: a sample answer leaves the printed frame.
  - U3 7: the read-aloud model in the prompt is the answer to the first sum.
  - U2 7: the prompt asks for cards that do not exist, and says "friend" where the Chinese says 同学.
  - U2 16: the prompt says "how she ends" but no question asks it.
  - U5 11: kangaroo 会跑.
  - 文文 and 小文 (小红's sister) appear in the same unit.
  - U6 16: a weak C04 code.

## Book 4: 29 added items

The additions fill real gaps. Highlights:

- New listenings before the speaking tasks they model: U1 5, U3 9, U5 12, U8 7.
- Delivery work: U1 7 (intonation), U8 3 (stress), U4 6 (retelling).
- Writing skills placed just before the task that uses them: U3 16 (punctuation), U4 14 (leaflet devices), U4 15 (dictionary choice), U7 13 (balanced judgement), U7 15 (headlines), U8 12 (slide).
- Relevance and selection: U6 14, U8 8.

The VCE registers and text types are right. Fact checks that hold:

- the 茉莉花 lyric
- 福 has 13 strokes
- the punctuation key (10 marks)
- the U2 summary facts against the item 6 report
- the rhetorical-question key

Pass, no finding: U1 5, 11 · U2 5, 8 · U3 3, 8, 9 · U4 14 · U5 6, 10, 12 · U6 3, 10 · U7 13, 15 · U8 12. (U1 7 and 10, U4 6 and 15, U6 6 and 14, U7 8, U8 3, 7 and 8 have findings below or in the jsonl.)

Findings:

- **A · U2 item 15** (spoken role-play with a grandparent) is mapped to VCE U1 AOS2 KS5, which is about written Chinese. Fix: VCE U1 AOS1 KS7 (forms of address), and C02/e2 in place of C01/e4.
- **B · records claiming skills the printed item does not practise**:
  - U2 10 claims KS3 "link two texts", but the link is only suggested in the answer note. Fix: print it as Q5 (text given).
  - U3 16 claims KS5 "self-correct". Punctuating someone else's email is not self-correction.
  - U8 7 claims KS1 "cultural meaning", but the item teaches the talk's opening and structure. Fix: KK5.
- **B · U6 item 14** gives students, already paraphrased, the two pieces of evidence that item 15 then asks them to write "in your own words". Fix: two other relevant details (given).
- **C**:
  - U4 6: the sample retelling omits 1855 and £10, which the note says to mark.
  - U4 15: the note does not explain 尝, 试 and 努力.
  - U7 8: elaboration e9 is a weak fit.
  - U1 10: Q3 repeats item 5's questions.
  - Two frames each appear in two units: U1 7 / U8 3 (pair reads, partner names the meaning) and U6 14 / U8 8 (relevance sort). Both are fair spirals; note them in the records' `builds_on`.

## Book 4 rulings

**Acknowledgement of Country: correct.**

- B4U4 item 16 (Chinatown leaflet) and B4U8 item 9 (talk at the school in Casey) carry the wanted sentences word for word.
- The answer notes name the right Country for each place. Central Melbourne is Wurundjeri Woi-wurrung and Bunurong Country of the Kulin Nation. Casey is Bunurong Country.
- The stem 一句向这片土地的传统主人致敬的话 matches.
- A search of the whole book (Kulin, Wurundjeri, Bunurong, Boon Wurrung, 传统主人, 长老, 长者, Traditional Owners) finds no other place and no stale wording.

**华侨: official sense taught, everyday 老华侨 named. Two inconsistencies remain.**

What is correct:

- The 课文 sentence matches the brief.
- The definitions match the official ones (国侨办):
  - 华侨 = 定居在国外的中国公民
  - 外籍华人 = 加入外国国籍的原中国公民 (and their foreign-national descendants)
  - 留学生 and people posted abroad are not 华侨
- The vocabulary row 外籍华人, the item 1 key and note, and the i_can are consistent with them.
- New item 6 applies the terms correctly to one life: student in 1988 (not 华侨), settled with Chinese nationality (华侨), Australian citizen from 1998 (外籍华人), daughter 华裔. It separates the standard and everyday senses without contradiction.

What remains:

- **B: 华裔 has two definitions in the unit.** The 课文 keeps the birthplace definition (在外国出生、父母或者祖父母从中国来的人). The item 6 key uses the official one (有中国血统、国籍不是中国的人). Wanted: “华裔”是有中国血统、国籍不是中国的人。 This is shorter, so the 课文 stays within its length limit. John should rule on it together with 华侨.
- **B: the 侨 card.** It gives the strict definitions, then the example 我爷爷是老华侨，五十年前就来了 without naming the everyday sense. Read alone, the card contradicts itself. Wanted: one added sentence naming 老华侨 (text in the jsonl).
- **C: four terms, but the questions still say three.** Paragraph 3 now teaches four terms, but item 1 Q2 and the 课文 after_task still say 三个词 and leave out 外籍华人.
- **C: item 6 script.** It never states the daughter's nationality, but the key relies on it. Add 是澳大利亚国籍.

One small observation: the 侨 card's older etymology (住在高处的房子里) was not part of this run and is not reviewed here.

## For the lead

- The one A finding is a record-only fix (codes in `vcaa/units/b4u02.json`). Nothing in the student book changes.
- The three B record claims (B4U2 10, B4U3 16, B4U8 7) are also record-only, unless the B4U2 Q5 option is taken.
- The book-facing B fixes total six strings or short item rewrites:
  - B1U1 items 9 and 13
  - B1U4 item 13
  - B1U8 item 9
  - B4U6 课文 sentence and 侨 card
  - B4U6 item 14

  After them, rerun `exercise_check.py`, `vcaa_check.py`, `pinyin_sync.py` (Book 1) and `validate_governance.py` (the B4U6 课文 length).
