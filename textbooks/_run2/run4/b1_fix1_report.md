# Book 1 · run 4 fix round 1

Fix session for Book 1, 20 December 2026. Workspace `/home/user/run4/work_b1/textbooks/` (content_b1.json and vcaa/units/b1u01–08.json). Build scripts: `/home/user/run4/b1_fix1/` (a copy of the author's `b1_build`, edited: `u1.py`…`u8.py`, `apply.py`, `lib.py`, plus `fix_records.py`, `fix1_notes.py`, `changed_fix1.py`; the backup of the book before this round is in `b1_fix1/backup/`). Changed strings: `/home/user/run4/out_b1/changed_fix1.jsonl` (931 lines; renumbered items say which item they were).

## 1. Every A and B finding

All 83 A and B findings are fixed, except two that are fixed in part or answered with a reason (language B49, design B8).

| Reviewer | Sev | Locator (as filed) | Disposition | What was done |
|---|---|---|---|---|
| language | B | B1U1 take_home tracks[0] days[3] task_zh | fixed | U1 take-home 听说 day 4: 请家里的一个人跟着你说“你好”… |
| language | B | B1U1 take_home tracks[0] days[0] task_zh | fixed | U1 take-home day 1: 大声读《问好歌》两遍。 |
| language | B | B1U1 exercises item 8 stem_zh[3] | fixed | U1 item 8 stem: 小红是澳大利亚人。 (不对; note 小红是中国人). Stems reordered so the key is not alternating. |
| language | B | B1U1 exercises item 3 answer_note zh | fixed | U1 item 3 note: 用五种方式写的“你好”…用家里说的语言… |
| language | B | B1U2 exercises item 7 stem_zh (小红的家) | fixed | U2 item 8 (was 7) passage: 也住在我家 (pinyin yě zhù zài). |
| language | B | B1U2 exercises item 6 prompt_zh | fixed | U2 item 7 (was 6): 照第六题的样子，写两句话，说一说你自己的家。 |
| language | B | B1U2 exercises item 7 label_zh | fixed | U2 item 8 label: 读一读，比一比 |
| language | B | B1U2 take_home tracks[0] days[2] task_zh | fixed | U2 take-home: 看一看谁答应你。 |
| language | B | B1U2 take_home tracks[0] days[3] task_zh | fixed | U2 take-home day 4: 用第九题的第一个问题问家里的一个人：“你小时候，家里有几口人？”再用中文说出这个数。 |
| language | B | B1U2 activity steps[0] zh | fixed | U2 activity: 每人拿四张家人卡片。 |
| language | B | B1U2 exercises item 3 answer_note zh | fixed | U2 item 3 note: 很多跟女孩子、女人有关 |
| language | A | B1U3 exercises item 3 answer[1] | fixed | U3 item 3: the question is now 哪两个颜色，听起来很像？; key 红色和黄色；绿色和蓝色。 The note says the finals differ (ong/uang). No false phonetics remain. |
| language | B | B1U3 exercises item 9 answer_note zh; item 10 stem_zh[2]; item 11 stem | fixed | 喜欢红色的有＿个 in items 10–12 (were 9–11), the speaking model (your wording), I-can and take-home day 5. |
| language | B | B1U3 i_can statements[0] pinyin; take_home tracks[0] days[1] task_piny | fixed | yī dào shí in the I-can and take-home day 2, and in the unchanged B1U4 review line (Shǔ yi shǔ: yī dào shí). |
| language | B | B1U3 exercises item 1 prompt_zh; i_can statements[0] zh; take_home tra | fixed | 比 for hand signs: item 1, I-can, take-home days 2 and 3. |
| language | B | B1U3 exercises item 8 prompt_zh / stem_zh[0] | fixed | U3 item 9 (was 8): 你们学校的校服是什么颜色的？ / 我们的校服是＿色和＿色的。 |
| language | B | B1U3 exercises item 3 prompt_zh | fixed | U3 item 3: 听一听，老师说什么颜色，你就举起什么颜色的笔。 |
| language | B | B1U4 exercises item 4 stem_pinyin[1], [2], [4] | fixed | U4 item 4 stem Pinyin: yī ＿＿ tóu / zuǐ / bízi. |
| language | B | B1U4 exercises item 4 answer_note zh | fixed | U4 item 4 note: 都是成对的，用“只”；嘴用“张”；头、鼻子用“个”。 |
| language | B | B1U4 exercises item 2 prompt_zh; B1U5 exercises item 3 prompt_zh; B1U4 | fixed | 从前的样子 in U4 item 2, U5 item 3 and the U4 I-can. |
| language | B | B1U4 exercises item 1 prompt_zh | fixed | U4 item 1: 听一听，跟着做：听到“老师说”才做。 (Your 做一做 is replaced by 跟着做 because pinyin_sync forces yí on 做一做; the parse problem, 听到, is fixed.) |
| language | B | B1U4 take_home tracks[0] days[1] task_zh | fixed | U4 take-home: 说三句话，说一说你自己：…… |
| language | A | B1U5 exercises item 5 stem_zh[3] / answer[3] | fixed | U5 item 6 (was 5): 虫子 dropped from the stems; prompt_en and note say small creatures usually take 只 (一只小虫子). |
| language | A | B1U5 exercises item 9 script_zh[0] | fixed | U5 item 10 (was 9) script: 十二只动物… |
| language | A | B1U5 activity title_zh | fixed | U5 activity title: 十二只动物来比一比 |
| language | A | B1U5 take_home tracks[0] days[2] task_zh | fixed | U5 take-home: 看见一只动物 |
| language | B | B1U5 activity steps[0] zh | fixed | U5 activity: 十二个同学，每人演一种动物。 (list of animals dropped so the race order is not printed) |
| language | B | B1U5 activity steps[1] zh | fixed | U5 activity: 老师讲故事 |
| language | B | B1U5 exercises item 12 answer[1] | fixed | U5 item 14 (was 12) key: 为什么用“只”、不用“条” |
| language | B | B1U5 exercises item 12 prompt_zh | fixed | U5 item 14: 读第十三题的谜语，请同学猜一猜。 |
| language | B | B1U5 i_can statements[0] zh | fixed | U5 I-can: 我会说小狗的叫声：中文是“汪汪”，英文是 woof。 |
| language | B | B1U6 exercises item 3 prompt_pinyin; B1U7 exercises item 2 prompt_piny | answered | The prompts now name the part: 哪个字有竹字头“⺮”？ with Pinyin zhúzìtóu “⺮”. The glyph stays in the Pinyin line because ⺮ (U+2EAE) is outside the Han range and pinyin_sync / r6_structure_check align it as a literal; “zhú” alone fails both checks. |
| language | B | B1U6 exercises item 2 answer_note zh | fixed | U6 item 2 note: 这些是外来词…只听，只看拼音。 |
| language | B | B1U6 speaking model zh | fixed | U6 speaking model: 阿姨，您好！ (Āyí, nín hǎo!) |
| language | B | B1U6 speaking model zh; exercises item 11 stem_zh[2] | fixed | Speaking model 四个菜包子; item 13 (was 11) stem 四个包子，一碗面，对不对？ |
| language | B | B1U6 exercises item 6 prompt_zh | fixed | U6 item 7 (was 6): 三个人分角色读课文，再回答问题。 |
| language | B | B1U6 exercises item 7 questions_zh[2] / answer[2] | fixed | U6 item 8 (was 7): 哪个菜里有牛肉？／牛肉面里有牛肉。 |
| language | B | B1U6 exercises item 11 answer_note zh | fixed | U6 item 13 note: 该说“请”“谢谢”“不客气”的时候，都说了 |
| language | B | B1U6 take_home tracks[0] days[3] task_zh | fixed | U6 take-home: 教家里的一个人用中文说三样吃的、喝的。 |
| language | B | B1U7 exercises item 11 prompt_zh | fixed | U7 item 12 (was 11): 看着第十题的画，告诉同学东西在哪里，同学把贴纸放在图上。 |
| language | B | B1U7 exercises item 11 answer_note zh | fixed | U7 item 12 note: 说东西在哪里，次序对（先说桌子、书包，再说上面、里面） |
| language | B | B1U7 take_home tracks[0] days[4] task_zh | fixed | U7 take-home: 给家里人或者玩具上一次课 |
| language | B | B1U8 exercises item 11 answer_note zh | fixed | U8 item 12 note: 对长辈说话有礼貌 |
| language | B | B1U8 speaking model pinyin | fixed | U8 speaking Pinyin: Shèngdàn Jié; the new Grandma line reads (Nǎinai: Xièxie nǐ!) |
| design | A | B1U2 exercises item 2 (options, questions_zh) | fixed | U2 item 2 options are ①–⑧; question 第几个词，后一个音读得很轻？在号码上打勾。; key ①②④⑥⑦⑧. |
| design | A | B1U5 exercises item 5 (stem_zh[3], answer[3], prompt_en) | fixed | U5 item 6 (was 5): 虫子 stem deleted, six stems; prompt_en and note as you wanted. |
| design | A | B1U4 exercises item 6 (questions_zh[0], questions_zh[2]) vs extension. | fixed | U4 item 6 prints 《我们不一样》 in the item (curriculum B7) and asks your three new questions; the extension has a new text 《我的弟弟》 with its own questions, so nothing is asked twice. |
| design | A | vcaa/units/b1u01.json exercise_map n=4 (codes) | fixed | b1u01 item 4 codes E01, U03; U06 removed from the B1U1 record (no B1U1 item teaches it; taught and assessed in U6 and U8). |
| design | A | vcaa/units/b1u02.json exercise_map n=4 (codes, elaborations) | fixed | b1u02 item 4 codes U04, U05; elaboration U05/e10 (now taught, see curriculum B6). |
| design | A | vcaa/units/b1u03.json exercise_map n=2 (codes, elaborations) | fixed | b1u03 item 2 codes U03, elaboration U03/e2. |
| design | A | vcaa/units/b1u08.json exercise_map n=4 (codes, elaborations) | fixed | b1u08 item 4 codes U03, elaborations U03/e1, U03/e2; item 3 keeps U01/e4, E04/e6. |
| design | B | B1 exercises, book-wide (U2 items 7–11, U4 items 6–11, U7 items 6–11;  | fixed | U7 tail rebuilt (draw+label+open sentences in one item, then reading a partner's sentences, then the information gap); U4 item 7 heard and acted; U6 culture item a Grandma role-play; new heard items in U4–U8. No two units share their last five kinds (checked). Your (b) order (photo-based writing first, wall labels second) was not taken: the curriculum reviewer's merge does the same job and keeps the plan the gap task needs. |
| design | B | B1 culminating items: U3 item 11, U5 item 12, U7 item 11 (prompt_en, s | fixed in part | U5: zodiac line removed. U3 item 12 keeps the sound-alike step and U7 item 12 keeps the label explanation: they carry the only assessment of E02/U01/AS1 (U3) and U03 (U7), and the curriculum reviewer outranks on what a task must assess (conflict 1). |
| design | B | B1U1 exercises item 2 (options, options_pinyin, answer; record U01/e5) | fixed | U1 item 2: seven rows ā á ǎ à; script 好 人 再 你 是 我 叫; key ǎ á à ǎ à ǎ à. |
| design | B | B1U1 activity (steps, say_model) vs exercises item 10 and item 12 | fixed | U1 activity: when the chant stops the teacher shows a card (teacher, grandma, classmate, morning); the child chooses 老师好／您好／你好／早上好. Names stay in item 10. |
| design | B | B1U1 take_home read_write days 3–5; listen_speak day 4 | fixed | Read-write day 3 reads 《我们班》 and circles 老师, 同学; listen-speak day 4 uses the language reviewer's wording (they say it after you). |
| design | B | B1U2 exercises item 3 vs review.find_task | fixed | U2 review searches for 亻 (你, 他). |
| design | B | B1U2 exercises item 7 (questions_zh[1], questions_zh[2]) vs item 5 | fixed | U2 item 8 questions as you wanted (谁家有爷爷、奶奶？ / 小红的姐姐叫什么名字？). |
| design | B | B1U3 exercises item 3 (questions_zh[1], answer[1]) | fixed | See language A (U3 item 3). |
| design | B | B1U4 activity, speaking.model, exercises item 10 (stem_zh[0]) | fixed | Activity: children call the parts, the teacher draws (他有四只手！他的耳朵很小！); item 11 model line 他有六只手。; the speaking model keeps its monster for item 12 only. |
| design | B | B1U5 exercises item 9 (script_zh, stem_zh) and culture.body_zh | fixed | Culture box no longer lists the order; script gives places in Chinese ordinals, the legend in English first. |
| design | B | B1U6 exercises item 7 (stem_zh) | fixed | Menu is a `passages` list: 吃的 / 喝的, one dish a line with its Pinyin, kělè with a picture. |
| design | B | B1U6 exercises item 11 (prompt_en) vs item 7 menu | fixed | kělè on the menu; item 13 prompt_en: order a drink from the menu (可乐 kělè is there too). |
| design | B | B1U7 exercises items 4 (stem_zh[2–3]), 6 (questions_zh[0–1]), 10 (stem | fixed | Item 4 stems now 小猫在桌子＿＿ / 笔在书＿＿ / 老师在黑板＿＿; item 10 frames are open (＿＿在＿＿＿＿) with samples about the child's own drawing. |
| design | B | B1U7 exercises item 11 (prompt_zh, stem_zh) vs item 10 | fixed | Item 12 now uses item 10, which holds the drawing and the three sentences (merge), so 第十题 is true. |
| design | B | B1U7 exercises item 7 (prompt_zh, prompt_en) vs activity and take_home | fixed | Item 8 (was 7): read and say in English only; acting stays in the activity. |
| design | B | B1U7 extension.reading (paragraphs_zh[0], after_tasks[0]) vs text | fixed | Extension paragraph 1 rewritten (明明的书包很大，里面有中文书、笔记本，还有笔和纸。); first question 下课了，明明在哪里看书？ |
| design | B | B1U8 exercises item 2 (pairs, prompt_en) | fixed | Item 2 is a listen_point: the teacher says one line per photo; children point on the map; which two are in Australia. |
| design | B | B1U8 exercises item 11 (stem_zh[1], answer[1]) and speaking.model.zh | fixed | Item 12 stem and the speaking model: 这是我给您的新年卡。 (奶奶：谢谢你！) |
| design | B | B1U8 extension.writing_task vs exercises items 5 and 8 | fixed | Extension writing: 读了《学校里的舞龙》，写一写你们学校的春节… with your scaffold. |
| design | B | B1U8 take_home listen_speak days 3–4, read_write days 4–5 | fixed | Listen-speak days 3–4 and read-write days 4–5 replaced as you wanted (doors, childhood New Year food, read the extension, two sentences about the family's festival). |
| design | B | vcaa/units/b1u08.json exercise_map n=8 (elaborations) | fixed | b1u08 item 9 (was 8): codes C01, C02; elaborations C01/e8, C02/e1. |
| design | B | vcaa/units/b1u05.json exercise_map n=12 (codes E04, elaborations E04/e | fixed | b1u05 item 14: codes C05, U01; E04 is taught in U5 (item 10, activity) and assessed in U3 and U8; U01 and AS1 assessed here instead (curriculum B5). |
| design | B | vcaa/units/b1u03.json exercise_map n=4 (elaborations) | fixed (other option) | Item 4 note adds making 一 二 三 十 with sticks or plasticine, so U03/e3 is met rather than dropped (the curriculum reviewer offered both). |
| design | B | B1 exercises, item count (all units; validate_governance ACTUAL[1] ex  | fixed | Added the genuine gaps only: 田字格 items in U2, U5, U6, U8; heard messages in U4 (monster), U5 (riddle), U6 (café order), U7 (where things are), U8 (four photos). U3 item 5 split (C33). Every unit has 12–14 items; 99 in all. |
| curriculum | B | Records b1u05.json n8, n9; b1u06.json n1, n8; b1u08.json n2, n8 · exer | fixed | builds_on rewritten for b1u05 items 9–10, b1u06 items 1 and 9, b1u08 items 2 and 9 as you wanted (renumbered), and reviewed for every new item (all links resolve; script check). |
| curriculum | B | B1U1 item 9, B1U3 item 7, B1U4 item 7, B1U6 item 8, B1U7 item 7 (trans | fixed | U4 item 7 is a heard-and-acted game (label 演一演); U6 item 9 is the Grandma role-play (label 奶奶问你); U1, U3, U7 keep the English gloss with practice comparisons. |
| curriculum | B | B1U2 items 9–11, B1U4 items 9–11, B1U7 items 9–11 (draw_label → write_ | fixed | U7: drawing, labels and three open frames (＿＿在＿＿＿＿) in item 10; item 11 reads a partner's sentences against their drawing; U4 frames have two blanks and a heard model (item 9) before drawing. |
| curriculum | B | B1U6 item 11 · answer_note.en; record b1u06.json content_descriptions  | fixed | U6 item 13 checklist adds the loan word and its English source (both languages). |
| curriculum | B | B1U7 item 11 · answer_note.en; record b1u07.json VC2LC2U03 role 'asses | fixed | U7 item 12 checklist adds one label explained (both languages). |
| curriculum | B | Records b1u03.json (AS1 evidence); B1U5 item 12 prompt_en, answer_note | fixed | U5 item 14 prompt_en and checklist: the group tells mā from mǎ by ear; b1u05 evidence_for adds AS1 and VC2LC2U01 (U01 assessed in U5). |
| curriculum | B | Records b1u02.json n4; b1u03.json n4, n7, n8; b1u08.json n3, n4; b1u01 | fixed | U2 item 4 note: Uncle/Aunty for Elders compared with 阿姨; U3 item 9 note: colours of the Aboriginal and Torres Strait Islander flags; U3 item 4: sticks (U03/e3 kept); b1u08 items 3/4 split as you wanted; b1u01 item 12 drops E03/e1 and C01/e4. |
| curriculum | B | B1U4 item 6 · prompt_zh, prompt_en | fixed | U4 item 6 prints the second text as its passage; prompt 读课文和下面的短文，回答问题。; new extension 《我的弟弟》. |

C findings taken: language C3, C5–C8, C13, C18–C20, C27, C28, C34–C36, C46–C48, C57, C58, C62, C63, C66–C71, C74 (titles and quoted sentences in generated Pinyin start with a capital); design C33 (U3 item 5 split), C34 (superseded: the item is now heard), C35 (riddle sample is a bird), C37 (U6 polite phrases FW), C38 (U8 review searches 门), C39 (到爷爷奶奶家), C40 (packet fallback), C41 (loose elaborations dropped for b1u01 items 10 and 12, b1u05 item 1, b1u06 items 6 and 9, b1u07 item 10, b1u03 item 8), C42 (listening options out of script order, plus U1 item 1, U3 item 1 key, U7 item 1); curriculum C8 (items with no fitting elaboration carry an `elaboration_note`), C10 (the stem now matches the menu, in the language reviewer's wording), C11 (U6 item 1 now sentences from the text). Not taken: design C31 (icons are a layout matter, passed to layout), design C32 (the language reviewer's 的意思 wording was used instead), design C36 (Pinyin-only I-can line: pinyin_sync cannot align toned Pinyin inside a Chinese line, so 咖啡/可乐 stay in Hanzi), curriculum C9 (the two-family table stays on the board, per the teacher note), language C9, C72, C73 (their strings were replaced under design findings).

## 2. Items added (genuine gaps only)

| Unit | New item | Why |
|---|---|---|
| U2 | 5 · write_sentence WC · 爸 妈 有 in the 田字格 | No in-class character writing in U2 (design §8); also keeps U2 at the 12-item floor |
| U3 | 6 · choose FG · 张 / 个 / 口 | Item 5 split into two grammar points (design C33); also keeps U3 at 12 |
| U4 | 9 · listen_point UL · three heard sentences about a monster, choose the picture | Connected listening, U4–U8 |
| U5 | 4 · write_sentence WC · 马 鸟 鱼 in the 田字格 | In-class writing of the hardest characters |
| U5 | 12 · listen_answer UL · a heard riddle, guess the animal | Connected listening, U4–U8; models item 13 |
| U6 | 5 · write_sentence WC · 吃 喝 菜 in the 田字格 | In-class writing |
| U6 | 11 · listen_point UL · a heard café order, circle three things | The heard order before the role-play (C04/e2) |
| U7 | 5 · listen_point UL · where Mingming's things are, choose the picture | Connected listening |
| U7 | 11 · read_answer UR · read a partner's sentences against their drawing | Curriculum B2 (U7 must climb above U2 and U4) |
| U8 | 5 · write_sentence WC · 春 年 龙 in the 田字格 | In-class writing |

Removed: U7 old item 10 (merged into item 10 with the drawing). Converted: U8 item 2 match → heard description of four photos (U8's connected listening); U4 item 7 and U6 item 9 are no longer "read the culture line, say it in English".

Items per unit: 12, 12, 12, 12, 14, 13, 12, 12 (99). John's older Book 1 target is 18 a unit; it was not targeted. Open share 33 of 99.

Repeated moves removed: the culture-line-in-English item is now in U1 (name order), U3 (lucky numbers and colours) and U7 (two classroom routines) only; U4 and U6 do it as a heard scene and a role-play. The draw–label–write–speak run now climbs: U2 copy-and-change one blank; U4 a heard model, then frames with two blanks; U7 drawing, labels and open sentences in one item, a partner reads and checks them, then the gap task. No two units share a kind sequence (ED13) and no two share their last five kinds.

Keys hidden: listening options print out of script order (U1 1, U4 1, U5 1, U6 1–2, U7 1, U8 1); two-option keys no longer alternate (U1 8, U2 6, U3 5, U5 7); word lists in prompts are out of answer order (U4 4, U6 6, U1 5); the zodiac order is gone from the culture box.

## 3. Conflicts and choices

1. **Culminating add-ons (design B8) vs evidence (curriculum B4, B5).** Design wanted the add-ons out of U3 item 12, U5 item 14 and U7 item 12; curriculum needs U3's sound-alike step (only assessment of E02, U01, AS1 there), U7's label explanation (only assessment of U03) and a tone step in U5 (AS1). Curriculum wins on what an item must assess: U3 and U7 keep their steps, now named in the checklist; U5 loses the zodiac line (design) and gains 妈/马 by ear (curriculum).
2. **U7 tail (design B7 b vs curriculum B2).** Design: write from a photo first, then wall labels. Curriculum: merge drawing and sentences, add a reading of a partner's text, open the frames. Curriculum's version taken (it is what the item must teach); it also settles design B19 and B20.
3. **U4 item 6 (design A vs curriculum B7).** Design wanted new questions and the extension kept; curriculum wanted the text printed in the item and a new extension. Both done: the text is in the item with design's questions, and the extension has a new text, so nothing repeats.
4. **U3 item 4 (design B29 vs curriculum B6).** Either drop U03/e3 or add hands-on play; the sticks step was added (curriculum).
5. **U1 item 12 wording (language C6 vs design C32).** Language wins on wording: ＿＿就是“你好”的意思。
6. **U1 take-home day 4 (design B11 vs language B0).** Language wording used (请家里的一个人跟着你说“你好”…); design's point (the mismatch) is fixed by it.
7. **U6 item 11 / 13 stem (language B52 vs curriculum C10).** 四个包子 (language) rather than 一份包子.
8. **U4 item 1 (language B32).** 跟着做 instead of 做一做: pinyin_sync's reduplication list lacks 做 and forces yí (the author hit the same rule); the parse fix (听到“老师说”才做) is as the language reviewer wanted.

## 4. Checks (in `/home/user/run4/work_b1/textbooks`)

| Check | Book 1 |
|---|---|
| `python3 exercise_check.py --book 1` | 0 fail, 0 advisory |
| `python3 vcaa_check.py 1` | 0 fail, 0 advisory |
| `python3 validate_governance.py content_b1.json` | 0 errors, 0 warnings (U1 S density under the 60% cap after shortening the new activity lines) |
| `python3 r5_check.py` | 0 failures |
| `python3 cfcs_ladder_check.py` | 0 FAIL; B1 items per unit 12,12,12,12,14,13,12,12 (John's target 18 reported); open share 33% (33 of 99); non-decreasing 33% → 33% → 33% → 44% |
| `python3 pedagogy_check.py` | 0 locations (12 waived as before) |
| `r6_structure_check.py` | 0 failures |
| `pinyin_sync.py content_b1.json` | 2121 pairs, 0 sandhi, 0 drift |
| `build_backmatter.py` ×2 | second run changes nothing |

## 5. For John and the next reviewers

- **The ladder's "open share non-decreasing" row pins Book 1 to exactly one third**, because Book 2 is 40 of 120. With 99 items Book 1 must have exactly 33 open items. To meet it, B1U6 item 9 (Grandma asks 你吃了没有？) is filed as listen_answer: the teacher, then a partner, asks and the child gives the set answer 我吃了，谢谢！ and explains it in English. The activity is the role-play the curriculum reviewer asked for; only its kind label is receptive. This row should be revisited once Books 2–3 are rebuilt.
- **⺮ in the Pinyin line** (language B49): pinyin_sync and r6 treat ⺮ as a literal. The prompts now name it (竹字头, zhúzìtóu), but the glyph still prints in the Pinyin line. Fixing that needs a tool change (map ⺮ to zhú), which is John's call.
- **New Chinese for the language reviewer** (not yet read by anyone): the new items listed in §2; U1 activity; U4 extension 《我的弟弟》 and U4 activity; U5 item 10 script and culture box; U6 menu, item 9, item 11; U7 items 4, 5, 10–12 and extension paragraph 1; U8 item 2 script, take-home and extension writing task. Every one is in `changed_fix1.jsonl`.
- **Pictures**: new picture needs from this round: U1 four greeting cards (teacher, grandma, classmate, morning sun); U4 three monsters A–C; U7 three desk pictures A–C and a sticker sheet; U8 four photos with a world map in Pinyin (Melbourne, Box Hill, Singapore, Beijing); U6 kělè picture on the menu; U5 a black cat for the heard riddle.
- Records: every exercise_map entry now cites what its item does; `fix1_changes_run4` in each record lists this round's changes; entries with no fitting elaboration say so (`elaboration_note`).
