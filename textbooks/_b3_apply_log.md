# B3 (content_b3.json) — R3 questionnaire application log

Workflow: per unit, python3 patch script with exact-string asserts (helper: _b3lib.py:
load/save(validate)/blk/item/rep/setv), save with indent=1 ensure_ascii=False.
Backup of pristine file: /tmp/content_b3.orig.json
Baseline validator: 1684 errors total, 431 B3 palette errors, B3 warnings U7/U8 text hanzi 365/368 (budget 280-350).

## Decisions / conventions
- items[11] (write_sentence) already carry answer_note in ALL units -> R3-B05-D2-005 items[11] note SKIPPED
  (premise false); only items[12] translate gets the prescribed note.
- answer_note objects always have zh+en in this file -> en added as faithful translation of reviewer zh.
- D2-007 bank (左 · 北 · 离 twice) reconciled with D2-006 added 右 stem -> bank printed as
  左 · 右 · 北 · 离（“离”用两次）.
- D7-002/D7-004 "or retag mnemonic" chosen (minimal) over inventing earlier-form text.
- D3-007/D3-008/D2-005/D2-006/D1-003/D2-012/B09-D4-002/B09-D4-004/B09-D4-006/B09-D4-007 are cross-unit items:
  only the B3 slices are applied here.

## U1 (applied 14 items)
D6-002 applied (turns[20] 路口的警察 -> 附近警察局的警察 + pinyin)
D7-001 applied (turns[13] 我爷爷在中国…, turns[14] 那他来澳洲的时候… + pinyin)
D2-001 applied (items[7] answer_note accepting both orders for sent 2/3)
D2-002 applied (items[7] stem_zh[0] 旁边->左边, answer 邮局就在图书馆的左边, prompt 按课文排一排)
D2-005 partial applied (items[12] answer_note only)
D2-006 partial applied (items[4] +stem 超市在图书馆的＿＿边。 answer 右)
D2-007 applied (items[4] prompt bank)
D2-008 applied (items[4] stem_zh[0] -> 邮局在图书馆的＿＿边。)
D2-009 applied (items[8] answer_note -> 学生说出自己的真实情况)
D3-007 partial applied (U1 旁 card example pinyin -> dàshù)
D3-008 partial applied (review say_prompts[2].en 'to play'; 远 card compound 远门 -> 出远门)
D7-002 partial applied (区 core card + 邮 ext card etymology kind documented->mnemonic)
D7-003 applied (旁 card etymology rewritten to 上面的部分最早表示“四面”…)
B09-D4-002 partial applied (items[12] stem_en[2] football->soccer)
D2-013 / D7-007 skipped (observation, FIX and ANS empty)
U1 text hanzi 335 -> 346 (within 280-350).

## U2 (applied 9 entries)
D3-001 applied (turns[10] 多运动, turns[11] 不常 + pinyin)
D1-001 applied (turns[4] +盐也不少 + pinyin)
D3-002 applied (items[4]=n4 choose stem[4] 常常喝甜的，很少喝水)
D2-006 partial applied (items[4] +晚饭 stem, answer 不健康)
D2-005 partial (items[12] note; items[11] skip)
D2-012 applied (say_prompts[3] all recycle_words; 上面的词→下面“复习的词”)
D3-007 partial (turns[14] hǎo qǐlai→hǎoqǐlai; later retoned to hǎoqǐlai per neutral-来 policy)
D1-003 partial (ext ¶1 锻炼身体 + 走完了…一大口水)
D7-004 applied (康 etymology kind→mnemonic)
D3-007/D4-006 policy: 来 neutral (chūlai, guòlai, qǐlai), verb+complement joined.

## U3 (applied 14 entries)
D3-006 applied (i_can[0] → 我会说出八种出行方式：坐车、骑车、开车。)
D3-010 applied (culture 有一张交通卡就能坐 + en travel card)
D6-001 applied (¶0/¶1 去年十二月 + 澳洲是夏天，中国是冬天; 旅 card; speaking model)
D2-004 applied (items[9] 她→我 ×2, answer[2] 妈妈开车去)
D1-003 partial (ext ¶2 旅途很短 inserted; kept 三四个小时 needed by after_tasks[0])
D2-005 partial (items[12] note + 第一句“汽车”“公交车”都可以)
D2-006 applied (items[6] +去中国旅行, new stem 飞机到达的时候是早上。✓; items[4] stem[4] 我们＿＿飞机去北京)
D2-011 applied (items[5] stem[0] 从北京到上海：高铁/汽车)
D2-012 applied (say_prompts[3]; say_prompts[1] 你家旁边有什么车？)
D3-007 partial (站 card dàlù; 机/到 cards chūmén)
D3-008 partial (recite follow_along[2] 哪几个字让你觉得船走得很快？)
D7-002 partial (机 card → mnemonic)
D7-005 applied (车 card etymology axle/wheels/草书; en rewritten)
D2-015 applied (items[7] answer_note 按课文语序排)

## U4 (applied 13 entries)
D1-002 applied (turns[13] +两个国家的文化不一样，可是)
D3-003 applied (较 card / turns[7] / speaking model 南方的冬天不太冷)
D3-004 applied (activity steps[0]/[1] 两边)
D3-005 applied (ext ¶1 天常常是蓝的)
D1-003 partial (ext ¶0 +有十四亿人; ¶1 +人口有两千多万)
D2-003 applied (items[7] note 第二、三句两种顺序都对)
D2-010 applied (items[8] stem[0] 你家里的人都住在哪儿？ + answer frame)
D2-005 partial (items[12] note)
D2-006 partial (items[5] +汉语 stem)
D2-012 applied (say_prompts[3])
D3-007 partial (turns[9] + speaking model fǎnguòlai; 东 card 出来 already chūlai)
D3-008 partial (万 card en twenty-odd million; rows[15] pinyin + hé…yíyàng; take_home day5 zh)
D7-002 partial (国 card + radical_corner 玉 as memory aid; 样 + 亿 → mnemonic)
D6-001 U4 slice: exercises items[9] (每年冬天 passage) — FIX prescribes no change → skipped, noted.

## U5 (applied 12 entries)
D3-007 partial (传下来 chuánxiàlai, 织出来 zhīchūlai, 添上去 tiānshàngqu, 飞过来 fēiguòlai — ANS notes FIX missed 添上去/飞过去)
D3-001 applied (turns[3] 织女 weaving folded into turns[6]; turn deleted)
D3-002 partial (同一条星路; 一颗星星 in items[11] answer[2] + activity say_model yì kē xīngxing)
D6-001 applied (农历七月七日 first mention in turns + culture; 农历 added to culture.glossed; items[10] 画一画七夕的晚上)
D2-001 partial (items[7] note: 第三句两种顺序都对)
D2-007 applied (items[11] 说法 note + items[12] note)
D2-009 applied (say_prompts[3])
D3-004 partial (take_home 次→遍: ls1 两遍/一遍, ls4 录下来，再听一遍, ls5 听一遍, rw2 读一遍)
D3-008 partial (culture body_en: ancient tale, some two thousand years old)
D7-007 partial (传/变/话 → mnemonic)
D3-010 applied (ext notes[0] zh/en rewritten per ANS)
D4-006 partial (rows[15] 记住 already jìzhu — no change)
SKIPPED U5: D7-008 (observation; FIX offers "keep"), D2-004 (ANS rejects the FIX as self-leaking; no alternative → unchanged),
D1-001 U5 slice (reading lacks 神话仙完 but FIX gives no U5 text), D2-011/D7-009 observations.

## U6 (applied 15 entries)
D3-005 partial (¶3 不能多动→动得太少)
D3-006 applied (recite gloss stand up; follow_along[2] 来 rhyme; lines[1] pǎojìnlái)
D3-009 applied (技/聊 card examples: 奶奶 sees the family in China)
D7-001 partial (电脑的键盘上没有几万个键; glossing 键盘/键 impossible — U6 culture has no glossed[] key)
D7-002 applied (legible characters, not stroke order, for the phone; 笔顺对了，字就好看，也写得快; 我们打字的时候，打的是拼音)
D2-001 partial (items[7] note: 第一句两种顺序都对)
D2-003 applied (items[5] stem[3] → 玩了半个小时游戏，就去外面跑一跑)
D1-001 partial (ext ¶5 朋友在网上天天聊天)
D2-005 partial (items[4] prompt 读课文，填一填…（每个词用一次）)
D2-006 applied (items[9] answer[1] 因为我花了四个小时…其实是在玩游戏)
D2-007 applied (items 11/12 notes)
D2-009 applied (say_prompts[3])
D3-004 partial (take_home 次→遍 ls1/3/4, rw2; 你用了几次手机 kept)
D7-007 partial (戏 → mnemonic; 软 rewritten per ANS 坐着不颠…所以叫“软座”)
D4-006 partial (culture terms[2] 汉字 → Hànzì)

## U7 (applied 13 entries)
D2-009 applied (review say_prompts[3] -> 用下面“复习的词”说话…每个词都要用上, en uses "review words" below)
D2-008 applied (ANS overrides FIX: text ¶2 → 扔垃圾之前，先想一想，再扔进对应的垃圾桶。; i_can[3] 次第→先后)
D7-004 applied (ANS: 厨余放一个桶，可以回收的放一个桶，有害垃圾放一个桶，别的放一个桶。 + glossed 有害垃圾 yǒuhài lājī)
D6-003 applied (澳洲 four bins: 一个装纸和塑料，一个装玻璃，一个装花园里的草、树枝和吃剩的东西，还有一个装别的垃圾 + body_en)
D3-002 applied (ANS: ¶4 一条鱼看见了它，在水里一上一下，以为是吃的东西。; ¶5 那一条鱼)
D1-001 U7 slice (¶1 家里人没有分类…; ¶6 add 这个袋子本来可以回收)
D3-005 U7 slice (污 card 水不走了→水不流了)
D3-007 U7 slice (收起来 shōuqǐlai, 垃 card rēngjìn, 收 card ex rēng jìn→rēngjìn, say_model dàihuílai)
D7-003 applied (speaking model star/car causality fix per FIX)
D2-005 U7 slice (items[4] prompt （每个词用一次） + en clause)
D2-002 applied (items[7] answer_note both 地球只有一个／只有一个地球)
D2-007 applied (items[11] 说法 note + items[12] note)
D3-004 partial (take_home 次→遍: ls1 两遍/一遍, ls4 录下来，再听一遍, rw2 读一遍)
SKIPPED U7: D2-011/D7-009 (observation), D6-001 (recite 春晓 in U7 is the standard recitation; FIX empty).

## U8 (applied 12 entries)
D2-009 applied (say_prompts[3])
D7-005 applied (¶1 “福”字要倒过来贴。“倒”跟“到”的读音一样…; culture.glossed append 倒 dào)
D3-003 applied (ANS: speaking 'we have always celebrated it the same way'; 8 'keep' strings → celebrate/celebrates/celebrating)
D3-008 applied (body_en Lantern/temple-fair/Mid-Autumn sentences; body_zh opening per ANS of D7-006 中国的节日都按农历算…)
D7-006 applied (ANS wording: 日子每年都不一样：春节有时候在一月，有时候在二月 + 原因 按农历算)
D3-005 applied (怪兽; 拜/祝 card examples 长辈, 大年初一)
D1-001 U8 slice (reading ¶7 folded into ¶6, 7 paragraphs remain)
D3-007 U8 slice (反过来 row fǎnguòlai, speaking fǎnguòlai / sǎochūqu, vocabulary_index fǎn guolai→fǎnguòlai)
D2-010 applied (items[2] Spring Festival couplets; New Year money given to children)
D2-006 applied (items[4] bank +团圆饭 and stem 除夕晚上，一家人一起吃的饭叫＿＿。 + one-use en)
D2-001 applied (items[7] answer_note, third sentence both orders)
D2-007 applied (items[11]+items[12] notes)
D3-004 partial (take_home ls1 两遍/一遍, ls4 录下来，再听一遍, rw2 读一遍)
SKIPPED U8: D2-011/D7-009 (observation). D4-004/D4-006/D4-007 B3 slices already satisfied (元宵节 gloss
'the Lantern Festival — 正月十五…' present in rows[24]/terms[0]/ext compound; 团圆饭 “(also called 年夜饭)” in rows[7]).
BUDGET note: U8 text now 376 hanzi (was 368), U7 text 368, U7 reading 271 (was 265) — all pre-existing budget
warnings; rulings added text. No new non-B3 validator changes (B4U4 化 card error is a pre-existing file state).
FINAL: all 8 translate items in content_b3.json carry answer_note; all U2–U8 review say_prompts[3] use the
"复习的词…每个词都要用上" wording. content_b3.json revalidated with json.load after save.
