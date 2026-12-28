# Book 1, run 4: author report

## Summary

All eight units of Book 1 were rewritten from their Unit of Work records (`/home/user/run4/spine/units/b1u01.json` … `b1u08.json`): exercises, activity, speaking model, I-can statements and both take-home tracks. The records' steps, order and reasons are kept. Where a step held two separate tasks it became two items, and one item was added (B1U6 order slip). Each unit now has 11 or 12 items, where it had 18. No two units share a kind sequence, and every unit opens with a listening action and ends with its spoken culminating task. Writing climbs as spine §5.11 lays out: trace and copy (U1), then label and copy-and-change (U2–U4), then three or four modelled sentences (U5 riddle card, U7 plan sentences, U8 New Year card).

The student book carries no codes or curriculum wording (`vcaa_check` V1 is clean). The records in `work_b1/textbooks/vcaa/units/` are the spine records plus `exercise_map` (one entry per item: step, content-description codes, the elaborations used, builds_on) and `author_changes_run4`, which lists what changed from the record and why.

Text changes (as the records list them):
- B1U2: 小红的家 is now the second passage of item 7 (two texts in one table). The extension reading it vacated holds a new text, 《外公和外婆》 (83 characters).
- B1U3: ruling E59 applied. Mingming's ten cards are 3 red, 2 yellow, 2 green, 1 blue, 1 white and 1 black (课文 paragraph 3 and its pinyin). No other block counts his cards.
- B1U6: a menu (菜单) is item 7's passage.
- B1U8: Xiaohong's New Year card is item 7's passage.

## Check results (`/home/user/run4/work_b1/textbooks`)

| Check | Book 1 result |
|---|---|
| `exercise_check.py --book 1` | 0 fail, 0 advisory. Books 2–4 fail ED13 as expected |
| `vcaa_check.py 1` | 0 fail, 0 advisory |
| `validate_governance.py content_b1.json` | 6 errors, all of one kind: `exercises 11 < 12` (U2, U3, U4, U6, U7, U8). Density is within cap (U1 57.7%, cap 60%) |
| `r5_check.py` | 0 failures |
| `cfcs_ladder_check.py` | 1 FAIL: `B1 items per unit = 18`. Open share 33% passes; grammar first-use passes |
| `pedagogy_check.py` | 0 locations |
| `r6_structure_check.py` | 0 failures |
| `pinyin_sync.py content_b1.json` | 2114 pairs, 0 sandhi changes, 0 drift |
| `build_backmatter.py` ×2 | second run changes nothing |

`pinyin_gen.py --support` was run, so `support_pinyin.json` in the workspace gains 调 (diào, in 声调).

## Rules I think are wrong for this design (not gamed)

1. **validate_governance `ACTUAL[1]['ex'] = 12`.** This floor was set from the template-era delivery (the comment reads "B1U1–U6 delivered … 12 items"). The documented floor (`DOC[1]['ex'] = 10`) is met by every unit. The records design 9–11 steps a unit. I split steps only where a step held two tasks, and I added no filler items, so six units stay at 11. I suggest the floor return to DOC 10.
2. **cfcs_ladder_check `items per unit = 18`.** This is the old template count. The upgrade plan retires it, and the brief asks for fewer, larger Book 1 items.
3. **pinyin_align `REDUP_VERBS`** does not list 拍, 描, 做 or 放, so `pinyin_sync` "corrects" 拍一拍 to pāi yì pāi. I reworded instead of touching the tool: 拍拍手, 先描红, 跟着做, 请同学放好.

## Open points for the reviewers and John

- **New Chinese for the language reviewer:** every exercise, activity, speaking model, I-can and take-home string in the book; the new extension reading 《外公和外婆》 (B1U2); the B1U6 menu; the B1U8 card. Each change is listed in `changed.jsonl` (3,412 lines, pinyin and English included).
- **The B1U8 card is printed as one paragraph.** A `read_answer` passage with pinyin is a single `stem_zh` string, and `passages` prints without pinyin, so I marked the card's line breaks with ideographic spaces. Layout may want to set it as a card. A `passages` entry with pinyin would solve this for Book 1.
- **Pictures:** the design manifests tie pictures to the old exercise item numbers, so the picture list must be regenerated (plan step 6). New picture needs:
  - U1: five hello scripts, greeting scenes
  - U2: a second family picture, a picture of 小红's family
  - U3: a bar-chart outline, number dots
  - U4: old drawings of 目 耳 手 足 人 口, body-size pictures
  - U5: old drawings of 马 鸟 鱼 虫, zodiac cards
  - U6: a dinner scene, loan-word pictures, menu pictures, polite-phrase situations
  - U7: a classroom plan with stickers, a schoolbag outline
  - U8: a New Year scene, four festival photos and a world map, an upside-down 福
- **ED5 forced a writing item in U1, U4, U6 and U7**, which the records did not have as a separate WS/WT step. U1, U4 and U7 got one by splitting a step; U6 by adding the order slip. These are design choices; reviewers may judge them.
- **Several prompts use characters outside the Band 1 instruction lexicon** (拍, 描, 猜, 涂, 演), as the old book did. Prompts are outside the strict palette by policy (S_Tier_Policy).
- **Things I could not verify:**
  - The Box Hill and Singapore photos in B1U8 item 2 are picture-list items and must be sourced as real places.
  - The B1U1 speaking model uses Italian "Ciao" as the example of hello in another language. The teacher may swap in a language spoken in the class.

# Book 1 run 4: unit author report

Author: Book 1 (Opus subagent), 20 December 2026. Workspace `/home/user/run4/work_b1/textbooks/`. Changed: `content_b1.json` (exercises, activity, speaking, i_can and take-home in all eight units; three text changes; one replaced extension reading; back matter regenerated) and `vcaa/units/b1u01.json` … `b1u08.json` (spine record + `exercise_map` + `author_changes_run4`). Build scripts (not in the workspace): `/home/user/run4/b1_build/`.

Codes in the tables are content descriptions (the record's `exercise_map` also lists the elaborations each item uses). Purpose codes as in the exercise reviewer §4.

## B1U1 你好 (12 items)

Culminating task: Role-play: greeting circle with name cards (item 12).

- 1 · listen_point · RL · 听说 · clap syllables of greetings, point to the matching picture · step 1 · E02, U01, E03
- 2 · listen_point · RL · 听说 · hear the four tones with tone arms, then find the syllable · step 2 · U01, E02
- 3 · match · RM · 读写 · see that Hanzi and Pinyin write the same word (incl. 谢谢, 请) · step 3 · E01, U03
- 4 · choose · RM · 读写 · sort cards into Hanzi, Pinyin, English and say what tells them apart · step 3 · E01, U03, U06
- 5 · choose · FW · 读写 · 你好 or 您好 for the person; nod and wave · step 4 · U05
- 6 · write_sentence · WC · 读写 · trace 你 好 我 in stroke order · step 5 · U04, C05
- 7 · write_sentence · WS · 读写 · copy 我叫明明 and change the name · step 5 · C05, U04
- 8 · true_false · UT · 读写 · true/false on the 课文 (key information in a text) · step 6 · C03
- 9 · translate · MZ · 读写 · 王老师 vs Ms Wang: family name first; answer 你姓什么 · step 7 · U05, U04
- 10 · ask_answer · SI · 听说 · name hunt: ask and answer names with four classmates · step 8 · C01, C02, E03
- 11 · draw_label · DL · 读写 · name card from item 7 · step 9 · C05, U05
- 12 · speak · SP · 听说 · culminating greeting circle (+ hello in another language) · step 10 · C05, E03, U05, E01, C01

Changes from the record and text changes:
- Step 3 split: item 3 matches Hanzi to Pinyin (with 谢谢 and 请, must-know words that no other item practised) and item 4 sorts six cards into Hanzi, Pinyin and English.
- Step 5 split: item 6 traces 你 好 我 (WC); item 7 copies 我叫明明 and changes the name (WS). The unit needs a writing item of the learner's own (ED5), and the sentence goes on the name card.
- Step 6 uses 对/不对 (Books 1-2 convention in r6_structure_check; elaboration C03 e2 lists both pairs).
- Item 5 says 下课的时候 rather than 下课了 (了 belongs to B1U3 in the grammar registry). Item 12's script leaves the name question out of the printed lines (it repeats item 10); the child still asks it.

Take-home (HR HS HD HD HP HC HF HM HW HT): Listen-speak: chant; tones with arms on 你好/再见/老师好; greet at home (早上好, 再见); get someone to copy 你好 while you show tones; record the greeting-circle lines. Read-write: write 你好我; circle 好 in the text; second name card; a line to Ms Wang; a greeting card for someone at home.

Activity: 走一走，问个好 / Walk and Greet. Speaking model: the culminating task's model. I can: 5 statements.

## B1U2 我的家 (11 items)

Culminating task: Show and tell with a labelled family drawing (item 11).

- 1 · listen_point · RL · 听说 · point to family members heard, in two family pictures · step 1 · E03, C03
- 2 · listen_answer · UL · 听说 · hear the light second syllable in 爸爸, 妈妈 … · step 2 · U02, U01
- 3 · find_radical · RC · 读写 · find 女 and say what it marks · step 3 · U03
- 4 · match · RM · 读写 · Chinese family words against English (Dad's/Mum's side, older/younger) · step 4 · U04, U05, C05
- 5 · choose · FG · 读写 · choose 有 / 没有 from a picture · step 5 · U04
- 6 · write_sentence · WS · 读写 · write two 有/没有 sentences true for yourself · step 5 · U04
- 7 · read_answer · UT · 读写 · key facts from two family texts (课文 + 小红的家) · step 6 · C03
- 8 · ask_answer · SI · 听说 · family interview; draw the partner's family · step 7 · C02, C01
- 9 · draw_label · DL · 读写 · draw and label own family · step 8 · C05, C03
- 10 · write_sentence · WS · 读写 · copy and change 这是我＿＿ / 我家有＿口人 under the drawing · step 9 · U04, C05
- 11 · speak · SP · 听说 · culminating show and tell · step 10 · C05, C02, U02

Changes from the record and text changes:
- Step 5 split: item 5 chooses 有/没有 for Xiaohong; item 6 writes two sentences true for the learner (WS), the step's second task made explicit.
- Text change made as listed: 小红的家 is item 7's second passage. Its old place, the extension reading, now holds a new text, 《外公和外婆》 (83 characters: Mum's Australian parents, what they call Mingming and what he calls them), with new questions and writing task. For the language reviewer.

Take-home (HR HS HD HQ HP HC HF HM HW HT): Listen-speak: 静夜思; one sentence per person in a family photo; call family by Chinese terms; ask someone (item 8 question) about their childhood family, say the number in Chinese; show-and-tell from item 11. Read-write: unit characters; circle family words; two-sided family chart (Dad's side / Mum's side); a sentence about a grandparent; three sentences under the chart.

Activity: 你有没有？ / Happy Families. Speaking model: the culminating task's model. I can: 5 statements.

## B1U3 数字与颜色 (11 items)

Culminating task: Class colour graph: survey and report (item 11).

- 1 · listen_point · RL · 听说 · sign numbers 1-10 with one hand; make groups · step 1 · E04, C01, E03
- 2 · match · RM · 读写 · match number characters to dots · step 2 · C01
- 3 · listen_answer · UL · 听说 · tell sound-alike colours apart by ear · step 3 · U01, E02
- 4 · write_sentence · WC · 读写 · trace numbers, count strokes · step 4 · U04, U03
- 5 · choose · FG · 读写 · choose 两/二 and the measure word 张/个/口 · step 5 · U04
- 6 · read_answer · UT · 读写 · chart Mingming's ten cards from the 课文 · step 6 · C03
- 7 · translate · MZ · 读写 · lucky and unlucky numbers and colours in English · step 7 · E04, U05
- 8 · speak · SP · 听说 · say own school/team colours and whether lucky in China · step 7 · E04, U05
- 9 · ask_answer · SI · 听说 · colour survey of four classmates, tally · step 8 · C02, C01
- 10 · write_sentence · WS · 读写 · copy and change survey sentences · step 9 · U04
- 11 · speak · SP · 听说 · culminating class colour graph report · step 10 · C02, C05

Changes from the record and text changes:
- Ruling E59 applied: Mingming's ten cards are 3 red, 2 yellow, 2 green, 1 blue, 1 white, 1 black (课文 paragraph 3 and its pinyin).
- Step 7 split: item 7 says three culture lines in English (MZ); item 8 has the learner say their school or team colours in Chinese and whether they would be lucky in China (SP).
- Item 6 questions avoid 呢 (Book 2 in the grammar registry) and the 课文's own question 红色的有几张？. Item 7's lines are 中国人很喜欢八／红色 and 不太喜欢四 (最 is B1U6 in the registry).

Take-home (HR HS HD HQ HP HC HF HE HW HT): Listen-speak: 山村咏怀 and count its numbers; sign 1-10; count red things and sign the number; ask family the item 9 question (English answers allowed), say colours in Chinese; family colour report. Read-write: number characters; circle numbers in the text; extension reading; 爸爸喜欢＿色 for each person; family colour chart with two sentences.

Activity: 数字排队 / Number Line-up. Speaking model: the culminating task's model. I can: 5 statements.

## B1U4 我的身体 (11 items)

Culminating task: Information gap: describe and draw (item 11).

- 1 · listen_point · RL · 听说 · 老师说 game (respond to instructions) · step 1 · C01, E03
- 2 · match · RC · 读写 · pictograph characters 目 耳 手 足 人 口; 大/小 with the body · step 2 · U03, C04
- 3 · choose · RM · 读写 · single character vs everyday word (目/眼睛) · step 3 · U02
- 4 · fill_blank · FG · 读写 · measure words 只/个/张 for body parts · step 4 · U04
- 5 · choose · FW · 读写 · 大/小/长 with no 是 · step 5 · U04
- 6 · read_answer · UT · 读写 · same and different from two texts (课文 + 我们不一样) · step 6 · C03
- 7 · translate · MZ · 读写 · heart words: 手足, 心里想, 小心, compared with English · step 7 · U05, U03
- 8 · ask_answer · SI · 听说 · compare hair, hands, feet with a partner · step 8 · U04, C02
- 9 · draw_label · DL · 读写 · draw and label a secret creature · step 9 · C05
- 10 · write_sentence · WS · 读写 · copy and change sentences about the creature · step 9 · C05
- 11 · speak · SP · 听说 · culminating describe-and-draw information gap · step 10 · C03, C05

Changes from the record and text changes:
- Step 9 split: item 9 draws and labels the creature (DL); item 10 copies and changes two or three sentences about it (WS), which the spoken description in item 11 uses.
- 小心 (must-know, practised nowhere else) added to item 7 as a third heart word.

Take-home (HR HS HD HD HP HC HF HE HW HT): Listen-speak: 身体歌 with pointing; three sentences about yourself; lead 老师说 at home; compare hands, feet, hair with a family member; describe a family member in four sentences and record. Read-write: unit characters; circle 手 and 头; find 目/耳/手/口 inside characters on packets; one 不大也不小 sentence; drawing of a family member with three sentences.

Activity: 大家画一个怪物 / The Class Monster. Speaking model: the culminating task's model. I can: 4 statements.

## B1U5 动物朋友 (12 items)

Culminating task: Animal riddle card, written and read aloud (item 12).

- 1 · listen_point · RL · 听说 · animal sounds in Chinese and English · step 1 · E01, E02
- 2 · find_radical · RC · 读写 · find 犭 · step 2 · U03
- 3 · match · RC · 读写 · match 马 鸟 鱼 虫 to old drawings · step 2 · U03
- 4 · listen_answer · UL · 听说 · mā / mǎ: same sound, different tone · step 3 · U01
- 5 · choose · FG · 读写 · 只 or 条, with a reason · step 4 · U04
- 6 · fill_blank · FW · 读写 · 会 / 不会 from pictures · step 5 · U04
- 7 · read_answer · UT · 读写 · who has which animal in the 课文 · step 6 · C03
- 8 · translate · MZ · 读写 · who loves whom: word order · step 7 · U04
- 9 · reorder · UL · 听说 · zodiac race heard, cards put in order · step 8 · E04, C03
- 10 · ask_answer · SI · 听说 · ask zodiac, pets and what they can do · step 9 · C01, C02
- 11 · write_paragraph · WT · 读写 · write a three- or four-line riddle card · step 10 · C05
- 12 · speak · SP · 听说 · culminating riddle read aloud and guessed; zodiac · step 11 · C05, E04

Changes from the record and text changes:
- Step 2 split: item 2 finds 犭 (RC); item 3 matches 马 鸟 鱼 虫 to their old drawings (RC).
- Item 5 leaves 马 and 狗 out of the 只/条 sort (一匹马; both 一只狗 and 一条狗 occur).

Take-home (HR HS HD HQ HP HC HF HE HW HT): Listen-speak: 咏鹅 with long 鹅; animal sounds the Chinese way; name animals seen outside; ask family their zodiac (English answers allowed); read the item 11 riddle for family to guess. Read-write: unit characters; circle animals; extension reading; family zodiac chart; card to a pet ending 我爱你！

Activity: 十二个动物来比一比 / Act the Zodiac Race. Speaking model: the culminating task's model. I can: 4 statements.

## B1U6 好吃的 (11 items)

Culminating task: Role-play: ordering at a Chinese café in Melbourne (item 11).

- 1 · listen_point · RL · 听说 · point to foods heard in the dinner picture · step 1 · C04, E03
- 2 · listen_answer · UL · 听说 · loan words heard in Pinyin, linked to English · step 2 · C04
- 3 · find_radical · RC · 读写 · 艹 and ⺮ (chopsticks) · step 3 · U03
- 4 · choose · FW · 读写 · 吃 or 喝; the parts of 牛肉, 水果 · step 4 · U04, U02
- 5 · fill_blank · FG · 读写 · polite phrases for four situations · step 5 · C02, U05
- 6 · read_answer · UT · 读写 · questions on the dialogue read in three voices · step 6 · C03
- 7 · read_answer · UR · 读写 · scan a menu (new text type) for information · step 7 · C03, U06
- 8 · translate · MZ · 读写 · 你吃了没有 as a greeting, compared with How are you · step 8 · U05
- 9 · ask_answer · SI · 听说 · favourite food and drink with a partner · step 9 · C02, C01
- 10 · write_sentence · WS · 读写 · write an order from the menu · step 10 · C05, C02
- 11 · speak · SP · 听说 · culminating café role-play · step 10 · C02, C04, C03

Changes from the record and text changes:
- Text change made as listed: a menu (菜单) is item 7's passage, eight items, no prices: 米饭、牛肉面、菜包子（一份四个）、饺子（一份六个）、青菜；水、牛奶、茶. 菜包子 keeps 'which dish has meat' to one answer.
- Item 10 added between steps 9 and 10: the learner writes an order from the menu (我要＿＿。我要喝＿＿。我不要＿＿，谢谢。). The record had no writing step; ED5 needs one, and the role-play reads from it.
- Item 8's second line is 我吃了，谢谢！ (呢 is Book 2).

Take-home (HR HS HD HD HP HC HF HE HW HT): Listen-speak: 悯农; say favourite food and drink; 这是＿＿，很好吃 and 谢谢 at meals; teach three food words; play café at home (family may answer in English). Read-write: unit characters; circle food words; find a known character on a Chinese menu or packet; two sentences on breakfast and dinner; thank-you card to Xiaohong's mum.

Activity: 用筷子 / Chopstick Relay. Speaking model: the culminating task's model. I can: 4 statements.

## B1U7 我的教室 (11 items)

Culminating task: Labelled classroom plan and information gap (item 11).

- 1 · listen_point · RL · 听说 · classroom instructions; charades · step 1 · E03, C01
- 2 · find_radical · RC · 读写 · find ⺮ in 笔 (and 筷) · step 2 · U03
- 3 · match · RM · 读写 · parts of compound words (黑板, 书包, 门口 …) · step 3 · U02
- 4 · choose · FG · 读写 · place words: 书在桌子上面 · step 4 · U04
- 5 · write_sentence · WC · 读写 · write in the 田字格 · step 5 · U04
- 6 · read_answer · UT · 读写 · mark a seating plan from the 课文 · step 6 · C03
- 7 · translate · MZ · 读写 · starting a lesson in China and here; act both · step 7 · U05
- 8 · ask_answer · SI · 听说 · what is in a partner's schoolbag · step 8 · E03, C02
- 9 · draw_label · DL · 读写 · 把你的教室画出来 and label it · step 9 · C05
- 10 · write_sentence · WS · 读写 · three sentences on where things are · step 9 · C05
- 11 · speak · SP · 听说 · culminating information gap with the plan · step 10 · C03, C01

Changes from the record and text changes:
- Step 9 split: item 9 draws and labels the classroom (把你的教室画出来, DL); item 10 writes three sentences (WS).
- Item 1 uses 坐下 (must-know, practised nowhere else) where the record had 请坐; 请坐 stays in item 7 and the activity.

Take-home (HR HS HD HD HP HC HF HE HW HT): Listen-speak: 上课歌; three sentences about a table at home; 开门/关门 for real; say where your book and pen are; be the teacher from 上课 to 下课. Read-write: 书笔门 in a 田字格; circle 前面/后面; extension reading; four sentences about a table at home; draw your bedroom, label it, two sentences.

Activity: 我来做老师 / Be the Teacher. Speaking model: the culminating task's model. I can: 4 statements.

## B1U8 春节 (11 items)

Culminating task: New Year card and 拜年, with a culture share (item 11).

- 1 · listen_point · RL · 听说 · point to New Year things heard in the diary · step 1 · C03
- 2 · match · RM · 读写 · where Lunar New Year is celebrated (Melbourne, Box Hill, Singapore, Beijing) · step 2 · U06
- 3 · listen_answer · UL · 听说 · 福倒了 / 福到了 homophone · step 3 · E04, U01, U03
- 4 · find_radical · RC · 读写 · find 火 in 灯 烟 炮 · step 3 · E04, U01, U03
- 5 · fill_blank · FC · 读写 · age with 了 and no 是; own zodiac · step 4 · U04
- 6 · reorder · UT · 读写 · order the diary's events; day words · step 5 · C03
- 7 · read_answer · UR · 读写 · parts of a New Year card (new text type) · step 6 · C03
- 8 · ask_answer · SI · 听说 · interview: age, New Year food, red packets · step 7 · C01, U05
- 9 · ask_answer · SI · 听说 · 拜年 role-play with 您 · step 7 · C01, U05
- 10 · write_paragraph · WT · 读写 · write a New Year card from the model · step 8 · C05, E04
- 11 · speak · SP · 听说 · culminating card, 拜年 and culture share · step 9 · U05, U06, E04

Changes from the record and text changes:
- Text change made as listed: Xiaohong's card to her grandparents (爷爷、奶奶：新年快乐！我今年八岁了。我很爱你们！小红) is item 7's passage; 你们 for two grandparents, not 您们. A read_answer stem prints one paragraph, so the card's lines are marked with ideographic spaces; layout may set it as a card.
- Step 3 split: item 3 hears 福倒了 / 福到了 (UL); item 4 finds 火 in 灯, 烟, 炮 (RC).
- Step 7 split: item 8 is the interview, item 9 the 拜年 role-play with 您. The interview leaves out 你属什么？ (B1U5 item 10 asks it; here the zodiac is written in item 5).

Take-home (HR HS HD HQ HP HC HF HM HW HT): Listen-speak: 元日; age, zodiac and 新年快乐; count red things; ask family their zodiac (English answers allowed); 拜年 to someone at home with the card. Read-write: unit characters; circle 今天/明天; draw a 福 and hang it upside down; family zodiac list; a second New Year card.

Activity: 舞龙 / Dragon Dance. Speaking model: the culminating task's model. I can: 4 statements.
