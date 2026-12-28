# Book 1 · run 4 · fix round 2

Source: `confirm1/confirm_b1.md` and `confirm_b1.jsonl` (A 1, B 10, C 11). Work only in `work_b1/textbooks/`. The renderer was not edited. Backups of the round-1 state are in `/home/user/run4/b1_fix2/backup/`. Scripts: `b1_fix2/fix.py` (content), `b1_fix2/manifest_fix.py` (pictures). Changed strings: `out_b1/changed_fix2.jsonl`. It has 111 rows: 39 content rows and 72 manifest rows.

## 1. Every confirm finding

| Sev | Locator | Disposition |
|---|---|---|
| A1 | U1 item 2, tone rows not printed | **Fixed by the run lead's renderer change.** No content edit was needed: the rows start with ①…⑦, so they are not renumbered, and they print as Pinyin. I checked this in a scratch render (`/tmp/r2`, `--html-only`). Under the prompt the page now shows "① ā á ǎ à … ⑦ ā á ǎ à". |
| B1 | U6 item 9 kind | **Fixed.** Kind changed from `listen_answer` / UL to `ask_answer` / SI. It is a role-play, labelled the same way as U8 item 10. I updated b1u06 `exercise_map` builds_on and added a fix2 note. The ladder row now fails (see §3). As the brief says, I left that failure standing and did not relabel or pad to pass it. |
| B2 | U7 item 12, no information gap | **Fixed.** I used the reader's wording: 换一个同学。… and prompt_en "with a new partner who has not seen your drawing". b1u07 builds_on updated. |
| B3 | U5 item 14, 马/妈 step repeats item 5 | **Fixed.** I used the reader's prompt_en and answer_note (zh, en) word for word, so tone is now judged inside the riddle game. The b1u05 culminating_task description and the n14 builds_on match it. |
| B4 | U5 item 7, key showed through blank shape | **Fixed.** The item is now `choose` with options 会 / 不会 (huì / bú huì) and the new prompt 看图，选一选：会 / 不会。 Every row prints the same (　). Codes are unchanged. ED13 is still clean. |
| B5 | U6 item 8, "kělè（图）" | **Fixed.** The menu line is now "kělè". The manifest has a new entry `b1_u06_ex08_kele_cola` for a cola picture placed with the menu, the same art as the item 2 cola card. |
| B6 | Picture manifest | **Fixed.** Details in §2. In the scratch render, 141 of the 145 entries are placed. The 4 that are not are the entries marked dropped_run4. |
| B | U2 item 5, stroke order of 有 | **Kept the note; listed for John.** Following the brief, the note stays consistent with the book's own stroke card: “有”先写横，再写撇. The card's data (`design/strokes/stroke-data.json`) also starts with the horizontal: its first median runs left to right at the same height, and the second runs downward. I did not change the card. **For John to rule:** the confirm reader says the mainland standard (现代汉语通用字笔顺规范) writes 有 like 右, with the left-falling stroke (丿) first. If John confirms 丿 first, then the note (zh “有”先写撇，再写横 / en "starts with the left-falling stroke") and the stroke data for 有 (and 右) both need to change. |
| B | U2 item 2 question | **Fixed.** Now reads 哪几个词的第二个字读得很轻？在号码上打勾。 with the reader's Pinyin. |
| B | U3 item 3 question and note | **Fixed.** The question is now 哪些颜色听起来很像？ (Nǎ xiē yánsè …, spaced the book's way). The note now reads …绿色、蓝色开头的音也一样，后面的音和声调不一样。 prompt_en was changed to "Which colours sound alike?" to match. |
| B | U8 take-home read-write day 5 | **Fixed.** Now reads 照课文，写两句话，说一说你家的春节：… with Pinyin. |
| C | U4 item 7 note | Taken: 哥哥和弟弟手拉手。 |
| C | U3 item 12 note | Taken: 数字说对了，手也比对了。 |
| C | U7 item 10 | Taken: 在画的下面，再写三句话。 (Pinyin updated.) |
| C | U1 activity step 3 | Taken: 看卡片，说：…… |
| C | U1 take-home day 4 | Taken: 给王老师写一句话：…… (Pinyin updated.) |
| C | U8 take-home day 4 | Taken: the child's own question, “你小时候过年吃什么？” |
| C | U1 I-can Pinyin | Taken: “Wǒ jiào ……”. |
| C | U8 item 2 Box Hill | Taken with an inset. prompt_en: "Point to the place name, then to its dot on the map (Box Hill is on the Melbourne inset)". The answer note and map picture `b1_u08_ex02_map` match it. The map carries dots only, because the pictures may not contain text; the place names print as option tiles. |
| C | Duplicate titles | Taken: U7 item 5 is now 听一听，选一选; U8 item 8 is 读新年卡, item 11 is 写新年卡, item 10 is 给奶奶拜年. No unit now has two items with the same title. |
| C | U8 extension scaffold | Taken: 我们一起＿＿。 |
| C | Renderer word-space check | **Not mine to fix; listed for the run lead.** The scratch render still reports "widest word space 2.32 mm, 3 over 1.5 mm (CHECK FAILS)". Book 1 also gains about 20 new exercise pictures (several are full-width 180 × 80 mm strips), so a full layout round, with the PDF and the fill planner, is needed before printing. |

## 2. Picture manifest (`design/book1/illustrations/manifest.json`, and `prompts.csv` rebuilt from it)

The manifest grows from 113 to 145 entries. New fields are `added_run4`, `changed_run4`, `anchor_before_run4`, `dropped_run4` (with `dropped_reason_run4`) and a top-level `changes_run4`. Every prompt uses the manifest's own `global_style` (ink-and-wash), framing and character text, and ends with the no-text clause. Dropped entries are left out of `prompts.csv`.

- **Dropped (marked dropped_run4, not deleted).** These 4 entries are `b1_avatar_wenwen` (文文 is no longer in Book 1) and the three old U5 item 2 icons (一只猫, 一只小狗, 一条鱼). Each anchor is rewritten to "dropped in run 4 (not placed) · was: …", so the renderer no longer places them on the item that now has that number.
- **Stale reuses removed.** The Mingming and Xiaohong avatars lose their reuse "unit 1 exercises item 2 option …". Their speaker chips are unchanged.
- **Card whose option is gone, kept as a vocabulary thumbnail (20 entries).** The anchor becomes "vocabulary row X (…)", the purpose is updated and the art is unchanged. These are U5 马 鱼 虫子 兔子; U6 面 水果 蛋 包子; U7 all nine cards (six of them also go on the item 12 sticker sheet); U8 鞭炮 年夜饭 压岁钱.
- **Re-anchored to the new item.** 菜 → U6 item 1 option 青菜, and 肉 → 牛肉 (beef), both with new prompts. 龙 → U8 item 1 option 舞龙, now a dragon-dance card. With these, the U6 and U8 item 1 options all have cards and print as card strips. The `b1_u02_ex01_family` purpose is rewritten for the new item 1, where it is the second family picture.
- **New exercise pictures (32 entries).**
  - **U1:** item 1, five greeting cards (老师好 你好 早上好 再见 同学们好).
  - **U2:** item 6, Xiaohong's family photo (scene).
  - **U3:** item 7, a blank bar-chart grid (the layout could instead draw it as a vector).
  - **U4:** item 2, a strip of old drawings; item 4, a body to count; item 5, three comparison panels; item 7, three scene cards (小心 手足 心里想); item 9, three monsters, left to right in the order A B C, with letter tiles printed under them.
  - **U5:** item 3, a strip of old drawings; item 7, four animals at rest, so the pictures do not give away 会/不会.
  - **U6:** item 1, a 鱼 dish card and a 水 card; item 2, six loan-word cards (pīsà, kāfēi, qiǎokèlì, kělè, sānmíngzhì, hànbǎobāo); item 8, the cola picture.
  - **U7:** item 4, five "where is it" panels; item 5, three desks A B C; item 7 and item 12, a blank classroom plan (one art, two ids).
  - **U8:** item 2, four photo vignettes and a world map with a Melbourne inset; item 7, five panels in the printed tile order, not the story order.
  - Where a picture is the task's own stimulus (U2 item 6, U4 item 5, U7 item 4), the entry carries `answer_exposure` "by design".
- **Activity and 拓展阅读 pictures describing replaced content (10 rewritten).** The confirm reader named two of these: the U1 activity, now 走一走，问个好, and the U4 reading, now 我的弟弟. The same check found eight more stale entries, so those were rewritten too: the U2–U8 activities (你有没有？, 数字排队, 大家画一个怪物, 十二只动物来比一比, 用筷子, 我来做老师, 舞龙) and the U2 reading (外公和外婆; its old prompt described 小红的家, which now sits in item 8 and as the item 6 photo).
- **Not pictured, on purpose.** U1 item 2 (tone rows); U3 item 2 (the dots are printed in the text); U5 item 12 (a picture of the heard riddle would give the answer); U7 item 1 (TPR actions).
- **Note for the run lead.** The U4 item 2 and U5 item 3 pictograph strips are the ones most likely to come back from Gemini as modern characters. Each entry says to use oracle-bone forms from a licensed reference if that happens. The Gemini sheet scripts (`design/book1/gemini_sheets/`) were not changed; the new ids still need to be put onto sheets.

## 3. Checks (in `work_b1/textbooks`, after all edits)

| Check | Result |
|---|---|
| `exercise_check.py --book 1` | 0 fail, 0 advisory (ED13 clean) |
| `vcaa_check.py 1` | 0 fail, 0 advisory |
| `validate_governance.py content_b1.json` | 0 errors, 0 warnings |
| `r5_check.py` | 0 failures |
| `cfcs_ladder_check.py` | **FAIL count 1** (row below). B1 items per unit: 12, 12, 12, 12, 14, 13, 12, 12. B1 open share ≥ 33%: PASS, at 34%. |
| `pedagogy_check.py` | 0 locations (12 waived) |
| `r6_structure_check.py` | 0 failures, 0 notes |
| `pinyin_sync.py content_b1.json` | 2123 pairs, 0 sandhi, 0 drift |
| `build_backmatter.py` ×2 | second run changes nothing |

**Still failing (counting row, for the run lead):** `open share non-decreasing B1→B4 | FAIL | 34% → 33% → 33% → 44%`.
- Book 1 now has 34 open items out of 99 (34.3%), against 40 out of 120 (33.3%) in both Book 2 and Book 3. Book 4 has 56 out of 128 (43.8%).
- The cause is U6 item 9's true label (ask_answer is an open kind). The item was not padded or relabelled.
- Possible rule changes, as the confirm reader suggests: compare with a one-point tolerance, or exempt Books 2–3 until they are rebuilt.

## 4. Records

- **b1u05:** culminating_task description and n14 builds_on updated; `fix2_changes_run4` added.
- **b1u06:** n9 builds_on updated; `fix2_changes_run4` added.
- **b1u07:** n12 builds_on updated; `fix2_changes_run4` added.
- **Codes:** none changed, because each item still teaches and assesses the same thing.
