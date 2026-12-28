# Book 1 · run 4 · confirm round 1

Independent reader. I wrote none of Book 1. Read: `REVIEW_COMMON.md`, `CONFIRM_BRIEF.md`, `out_b1/fix1_report.md`, every row of `out_b1/changed_fix1.jsonl` (931), the three run-4 reviews (`review1/lang_b1.*`, `design_b1.*`, `curriculum_b1.jsonl`), John's wording rulings, the current `work_b1/textbooks/content_b1.json` (exercises, activity, speaking, I-can, take-home, reviews, culture, texts and extensions of all eight units) and `vcaa/units/b1u01–08.json` (`exercise_map` against `vc2_elaborations.json`). I also rendered the current book with `design/render_design.py --book 1 --html-only` **in a scratch copy** (`/tmp/c1/tbcopy`), to see what each item prints. Nothing in the work tree was edited. Findings with exact wanted text: `confirm_b1.jsonl`.

**Counts: A 1 · B 10 · C 11.**

## 1. The fix report's A and B dispositions (83)

I checked each disposition against the book as it stands now.

| Reviewer | Findings | Fixed, confirmed | Answered, reason sound | Not fixed / reason not sound |
|---|---|---|---|---|
| Language | 5 A, 39 B | 5 A, 38 B | B49 (⺮ in the Pinyin line): sound. The Pinyin line now names the part (zhúzìtóu) and the glyph is a symbol, the way 艹 is shown. Tool limit noted for John. | none |
| Design | 7 A, 24 B | 7 A, 21 B | B8 (culminating add-ons), "fixed in part": sound for U3 (the sound-alike colour is pointed to on the class graph) and for U7 (the label explained belongs to the plan) | **U1 item 2** (tone rows): fixed in the data but **not on the page**. The rows do not print, so this is now my A1. **B8 for U5**: the zodiac line went, but the 马/妈 step that replaced it repeats item 5 word for word (my B3). |
| Curriculum | 8 B | 8 B | none | none (but see B1 below on U6 item 9's kind label) |

Spot checks behind the "confirmed" column:
- Language: 喜欢红色的有 in U3 (items 10–12, model, I-can, take-home); 比 for hand signs; yī dào shí; 从前的样子; 十二只动物 (script, activity title, take-home); 虫子 gone from U5 item 6; 您好 and 四个菜包子 in U6; 答应, 跟着, 分角色, 给……上课, 长辈, Shèngdàn Jié.
- Design: the record codes in b1u01 n4, b1u02 n4, b1u03 n2 and b1u08 n3/n4/n9 now match what the items do. Each elaboration I read against its wording. U4 item 6 prints its own passage, and 《我的弟弟》 asks new questions. The U2 review searches 亻. The U6 menu is laid out one dish to a line. U7 item 4 no longer copies the 课文. U8 item 2 is now heard. The U8 extension and take-home were replaced. No two units have the same kind sequence, and none share their last four kinds.
- Curriculum: builds_on rewritten (b1u05 n9/n10, b1u06 n1/n9, b1u08 n2/n9). The checklists in U6 item 13 and U7 item 12 name the loan word and the label explanation. AS1 is in b1u05 evidence. First Nations content is real in U2 item 4 and U3 item 9. U3 item 4 has the sticks.

## 2. Language: the strings changed in fix 1

The new Chinese is mostly natural and right for the level. This includes the menu, the café order, the heard riddle, the monster and desk descriptions, 《我的弟弟》, the U8 photo lines and the U1 card game. I found no sandhi problems. Two-option keys no longer alternate. Findings:

- **B** U2 item 2 question: 第几个词 asks for one word, but six are the answer → 哪几个词的第二个字读得很轻？
- **B** U3 item 3: 哪两个颜色 asks for one pair, but the key gives two. The note's 绿色、蓝色也一样 reads as "green and blue are the same".
- **B** U8 take-home read-write day 5: 写两句你家的春节 has the shape the language reviewer called ungrammatical in U4 → 写两句话，说一说你家的春节.
- **B** U2 item 5 note: "有先写横，再写撇". As far as I know, the mainland standard writes 有 like 右, with the left-falling stroke first. The book's stroke data (Make Me a Hanzi) puts the horizontal first for both, so the arrows and the note agree with each other but not with the standard. John to rule. Until then the note should not state an order.
- C: 两个哥哥、弟弟 (U4 item 7 note); 说对、做对 → 比对 (U3 item 12); 在画的下面 (U7 item 10); 卡片上是谁 when one card is the sun (U1 activity); 给王老师写一句话 (U1 take-home); a direct question in U8 take-home day 4; one lowercase quoted sentence (U1 I-can).

Answer keys checked against texts and pictures: all correct. This covers U1 items 2 and 8, U2 items 2, 6 and 8, U3 items 5–7, U4 items 4, 6 and 9, U5 items 6–8, 10 and 12, U6 items 7, 8 and 11, U7 items 4, 5 and 7, and U8 items 4–7.

## 3. Design and curriculum on the new and changed items

- **A1 · U1 item 2 cannot be done as printed.** The renderer's listen_point branch prints option tiles only and ignores stem_zh. The rendered page shows the prompt and nothing under it. The fix needs a renderer change, or a kind that prints rows.
- **B1 · U6 item 9 is mislabelled.** It is a role-play (演一演; a partner plays Grandma), and its record calls it a role-play. The fix report says it is filed as listen_answer only to keep the ladder's open share at exactly 33 of 99. Relabel it as ask_answer, as U8 item 10 is, and change the ladder row rather than the label.
- **B2 · U7 items 11–12: the information gap has no gap.** Partners study each other's drawing in item 11. In item 12 the same partner places stickers from that drawing. Item 12 needs a new partner.
- **B3 · U5 item 14: a repeat in the unit.** "Say 马 or 妈; the group holds up the card" is item 5. AS1 can be shown inside the riddle instead: the reader hears whether a guess has the right tone.
- **B4 · U5 item 7: the key shows on the page.** A fill_blank prints a box for 会 and a line for 不会.
- **B5 · U6 item 8: the menu prints the placeholder text "kělè（图）".**
- **B6 · Picture manifest not updated.** The new picture items have no manifest entries, so the page shows no placeholders either. U4 item 9 and U7 item 5 print a bare "A B C"; U8 item 2 has no photos or map. b1_u01_activity and b1_u04_ext_reading still describe the replaced activity and text.
- Curriculum wording on student pages: none (vcaa_check, plus a grep for codes, "elaboration" and "Victorian Curriculum").
- Kinds: apart from U6 item 9, each kind label is true to the task. Other heard items are real listening: U4 item 9, U5 item 12, U6 item 11, U7 item 5, U8 item 2, and U4 item 7, where children hear, act and point.
- Records for the new items: the claims hold. These are U2 item 5, U5 item 4, U6 item 5 and U8 item 5 (U04/e2); U3 item 6 (U04, with an honest elaboration_note); U4 item 9, U6 item 11 and U7 item 5 (C03/e3; C04/e2 for the café); U5 item 12 (E01/e5, the onomatopoeia clue); and U7 item 11 (C03/e2).
- Progression: the writing climbs from U2 (one blank) to U4 (two blanks after a heard model) to U7 (open frames, read by a peer). Heard messages climb from words (U1–U3), to three sentences (U4), to an order and a riddle (U5–U6), to place words and four places (U7–U8).
- C: duplicate titles in one unit (U7 在哪里 ×2; U8 新年卡 ×2, 拜年 ×2); Box Hill cannot be found on a world map (inset, or 博士山); the U8 extension scaffold 十个同学一起; after the content changes the renderer's word-space check fails (3 spaces over 1.5 mm), so layout needs a re-run.

## 4. Checks (run in `/home/user/run4/work_b1/textbooks`)

| Check | Result |
|---|---|
| `python3 exercise_check.py --book 1` | 0 fail, 0 advisory |
| `python3 vcaa_check.py 1` | 0 fail, 0 advisory |
| `python3 validate_governance.py content_b1.json` | 0 errors, 0 warnings |
| `python3 cfcs_ladder_check.py` | FAIL count 0 (B1 12,12,12,12,14,13,12,12; open share 33%, pinned there by U6 item 9's label) |
| `python3 pedagogy_check.py` | 0 locations (12 waived) |
| `r6_structure_check.py` | 0 failures, 0 notes |
| `pinyin_sync.py content_b1.json` | 2121 pairs, 0 sandhi, 0 drift |

The checks are clean, but none of them sees A1 (it shows only in the render), B4 (a renderer rule) or B1 (a label chosen to pass a check).

**Verdict: NOT YET: 1 A and 10 B open.**
