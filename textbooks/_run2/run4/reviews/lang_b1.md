# Book 1 run 4: language review

Reviewer: independent language reviewer (idiom, naturalness, correctness). Read every new or changed Chinese string in `out_b1/changed.jsonl` (3,412 rows) and each unit's exercises, activity, speaking, I-can, take-home, texts, answer keys, answer notes and teacher listening scripts in `work_b1/textbooks/content_b1.json`, against John's wording rulings. Nothing in the books was edited.

**Counts:** A 5 · B 39 · C 31 (75 findings). Machine-readable list: `lang_b1.jsonl`.

## Overall

The new Book 1 Chinese is mostly sound: short, classroom-real instructions in the 一 X 一 X pattern, correct measure words in the main lines, John's rulings 把……画出来 and 起立 applied, 一/不 sandhi correct throughout (an automated check found no sandhi errors; V不V is written "bu" everywhere). Answer keys match the texts, with the exceptions below. Most findings are in teacher notes and take-home lines, where English-shaped Chinese crept in (跟你说 for "say after you", 在对的时候, 说三句你自己, 你自己的话 for "true for you").

**Must fix before publication (A):**
1. **B1U5 item 5**: the key gives 一条虫子, but the 课文 and item 7's key say 一只小虫子. A child who copies the text is marked wrong.
2. **B1U5 item 9 script, activity title, take-home day 3**: 十二个动物 / 一个动物 breaks John's ruling LEDGER-0050 (动物 takes 只).
3. **B1U3 item 3 answer[1]**: "huáng 多了一个 u 的音" is false phonetics; hóng and huáng differ in the whole final (ong/uang).

**Most important B findings:** the colour-survey sentence 红色的有四个 (U3 items 9–11, speaking model, I-can) means "there are four red ones", not "four people like red" (needs 喜欢红色的); 一 before a blank leaks the measure-word answer in U4 item 4 (yí → 个, yì → 张); yí dào shí should be yī dào shí; 老图画 (U4, U5) is not textbook Chinese; the U6 speaking model greets an adult with 你好 after Unit 1 taught 您好; the pinyin line prints ⺮ in U6 item 3 and U7 item 2.

## B1U1 你好

- **B** · `B1U1 take_home tracks[0] days[3] task_zh`: 跟你说 means 'say to you', not 'repeat after you' as the English says.
  - current: 请家里的一个人跟你说“你好”，你用手画出声调。
  - wanted: 请家里的一个人跟着你说“你好”，你用手画出声调。
- **B** · `B1U1 take_home tracks[0] days[0] task_zh`: A chant is read or recited, not 说; the recite block itself says 跟着老师读.
  - current: 大声说《问好歌》两遍。
  - wanted: 大声读《问好歌》两遍。
- **B** · `B1U1 exercises item 8 stem_zh[3]`: The false statement is nonsense (a child cannot be the teacher's classmate), so it tests nothing in the text. Use a plausible false fact.
  - current: 小红是王老师的同学。
  - wanted: 小红是澳大利亚人。 (answer 不对; note: 小红是中国人。)
- **B** · `B1U1 exercises item 3 answer_note zh`: 家里的话 is not idiomatic; 五种文字 is loose (English and Pinyin share a script).
  - current: 先看一张图：五种文字的“你好”。学生找出“你好”和 nǐ hǎo，再说一说家里的话怎么说“你好”。
  - wanted: 先看一张图：用五种方式写的“你好”。学生找出“你好”和 nǐ hǎo，再用家里说的语言说一说“你好”。
- **C** · `B1U1 exercises item 8 label_zh`: Options are 对/不对; label should match.
  - current: 是不是
  - wanted: 对不对
- **C** · `B1U1 exercises item 1 answer_note zh`: 拍出每个问好的字数 / 说一个 slightly loose for a teacher note.
  - current: 大家拍出每个问好的字数……再按任意次序说一个，学生指图。
  - wanted: 大家拍手数一数每句问好有几个字……再按任意次序说一句，学生指图。
- **C** · `B1U1 exercises item 12 stem_zh[3] / answer[3] / speaking model`: X就是“你好” is colloquially fine; adding 的意思 is the textbook form.
  - current: ＿＿就是“你好”。 / Ciao 就是“你好”。
  - wanted: ＿＿就是“你好”的意思。 / Ciao 就是“你好”的意思。
- **C** · `B1U1 i_can statements[3] zh`: 找汉字/找拼音 does not say 'tell apart' as the English does.
  - current: 我会找汉字，也会找拼音。
  - wanted: 我会分清汉字和拼音。
- **C** · `B1U1 take_home tracks[1] days[4] task_zh`: Textbook word order puts the recipient first.
  - current: 写一张问好卡给家里人：……
  - wanted: 给家里人写一张问好卡：……
- **C** · `B1U1 take_home tracks[1] days[2] task_zh`: The card is drawn and written: 做, as in item 11.
  - current: 再写一张名字卡：画你自己，写“我叫……”。
  - wanted: 再做一张名字卡：画你自己，写“我叫……”。

## B1U2 我的家

- **B** · `B1U2 exercises item 7 stem_zh (小红的家)`: 也在我家 is vague; the passage counts grandparents among the 七口人, so it must say they live there (contrast with 明明's grandparents, who are not counted).
  - current: 我爷爷、奶奶也在我家，他们都对我很好。
  - wanted: 我爷爷、奶奶也住在我家，他们都对我很好。 (pinyin: yě zhù zài wǒ jiā)
- **B** · `B1U2 exercises item 6 prompt_zh`: 你自己的话 means 'in your own words', not 'true for you'.
  - current: 照第五题，写两句你自己的话。
  - wanted: 照第五题的样子，写两句话，说一说你自己的家。
- **B** · `B1U2 exercises item 7 label_zh`: 读两个家 is not Chinese.
  - current: 读两个家
  - wanted: 读一读，比一比
- **B** · `B1U2 take_home tracks[0] days[2] task_zh`: When you call someone, they 答应, not 回答.
  - current: 用中文叫家里人：“爸爸！”“妈妈！”看一看谁回答你。
  - wanted: 用中文叫家里人：“爸爸！”“妈妈！”看一看谁答应你。
- **B** · `B1U2 take_home tracks[0] days[3] task_zh`: Mixed direct/indirect question; 他们家 is ambiguous. Give the question the child actually asks.
  - current: 用第八题的第一个问题，问家里的一个人：小时候，他们家有几口人？用中文说出这个数。
  - wanted: 用第八题的第一个问题问家里的一个人：“你小时候，家里有几口人？”再用中文说出这个数。
- **B** · `B1U2 activity steps[0] zh`: No verb.
  - current: 每人四张家人卡片。
  - wanted: 每人拿四张家人卡片。
- **B** · `B1U2 exercises item 3 answer_note zh`: 女的人 is not idiomatic.
  - current: 有“女”的字，很多和女的人有关：妈妈、姐姐、妹妹、奶奶、她。
  - wanted: 有“女”的字，很多跟女孩子、女人有关：妈妈、姐姐、妹妹、奶奶、她。
- **C** · `B1U2 exercises item 7 questions_zh[3]`: 他们的弟弟 is unclear about whose brothers.
  - current: 两家都有弟弟。他们的弟弟大不大？
  - wanted: 两家都有弟弟。明明的弟弟和小红的弟弟大不大？
- **C** · `B1U2 exercises item 2 answer_note zh`: 按自然的说法读 is awkward.
  - current: 老师按自然的说法读两遍。
  - wanted: 老师用平常说话的速度读两遍。 (same fix in B1U3 item 3 answer_note zh: 老师按自然的说法读 → 老师用平常说话的速度读)
- **C** · `B1U2 extension reading paragraphs_pinyin[1]`: Quoted sentence starts lowercase while the second is capitalised.
  - current: Wǒ shuō “wàigōng hǎo! Wàipó hǎo!”
  - wanted: Wǒ shuō “Wàigōng hǎo! Wàipó hǎo!”
- **C** · `B1U2 activity steps[3] zh`: 集齐 is the usual word for Happy Families; 有 is acceptable.
  - current: 谁有一家人的四张卡片，谁就说：“这是我的家！”
  - wanted: 谁集齐了一家人的四张卡片，谁就说：“这是我的家！”

## B1U3 数字与颜色

- **A** · `B1U3 exercises item 3 answer[1]`: Wrong phonetics in the key: hóng and huáng differ in the whole final (ong / uang), not by an added u (huáng minus u is háng).
  - current: hóng 和 huáng：huáng 多了一个 u 的音。
  - wanted: hóng 和 huáng：开头的音一样，后面不一样（ong／uang）。
- **B** · `B1U3 exercises item 9 answer_note zh; item 10 stem_zh[2]; item 11 stem_zh[0..1]; speaking model zh; i_can statements[3] zh`: In a survey of who likes which colour, 红色的有四个 means 'there are four red ones'. The people must be named: 喜欢红色的.
  - current: 红色的有四个，绿色的有三个……／＿色的有＿个。
  - wanted: 喜欢红色的有四个，喜欢绿色的有三个……／喜欢＿色的有＿个。 (speaking model: 我们问了班上十个同学。喜欢红色的有四个，喜欢绿色的有三个，喜欢蓝色的有两个，喜欢黄色的有一个。我喜欢绿色，小红喜欢红色。)
- **B** · `B1U3 i_can statements[0] pinyin; take_home tracks[0] days[1] task_pinyin`: 一 as a counted number keeps tone 1 (yī dào shí); sandhi does not apply. (Same error is in an unchanged line: Shǔ yi shǔ: yí dào shí.)
  - current: Wǒ huì shǔ yí dào shí … / Yòng yì zhī shǒu zuò yí dào shí …
  - wanted: Wǒ huì shǔ yī dào shí … / Yòng yì zhī shǒu bǐ yī dào shí …
- **B** · `B1U3 exercises item 1 prompt_zh; i_can statements[0] zh; take_home tracks[0] days[1], days[2] task_zh`: Hand number signs are 比, not 做.
  - current: 听一听，用一只手做出数字。／……用一只手做出来。／用一只手做一到十，每做一个，说一个。
  - wanted: 听一听，用一只手比出数字。／……用一只手比出来。／用一只手比一到十，每比一个，说一个。
- **B** · `B1U3 exercises item 8 prompt_zh / stem_zh[0]`: 学校是什么颜色的 asks about the building; school colours are the uniform colours.
  - current: 你们学校是什么颜色的？在中国吉利不吉利？／我们学校是＿色和＿色的。
  - wanted: 你们学校的校服是什么颜色的？在中国吉利不吉利？／我们的校服是＿色和＿色的。
- **B** · `B1U3 exercises item 3 prompt_zh`: You hold up a crayon, not a colour.
  - current: 听一听，举起老师说的颜色。
  - wanted: 听一听，老师说什么颜色，你就举起什么颜色的笔。
- **C** · `B1U3 take_home tracks[0] days[3] task_zh (same in B1U5 tracks[0] days[3], B1U8 tracks[0] days[3])`: （说英文也可以） does not say who may use English.
  - current: （说英文也可以），你用中文说出……
  - wanted: （他们可以用英文回答），你再用中文说出……
- **C** · `B1U3 exercises item 1 answer_note zh`: 再几个人站在一起 is incomplete.
  - current: 老师说一个数，学生做手势，再几个人站在一起。
  - wanted: 老师说一个数，学生比手势，再按这个数，几个人站成一组。

## B1U4 我的身体

- **B** · `B1U4 exercises item 4 stem_pinyin[1], [2], [4]`: The tone on 一 before the blank gives the answer away (yí → 个, yì → 张).
  - current: Wǒ yǒu yí ＿＿ tóu. / Wǒ yǒu yì ＿＿ zuǐ. / Wǒ yǒu yí ＿＿ bízi.
  - wanted: Wǒ yǒu yī ＿＿ tóu. / Wǒ yǒu yī ＿＿ zuǐ. / Wǒ yǒu yī ＿＿ bízi. (or put the measure word in a box with no pinyin before it)
- **B** · `B1U4 exercises item 4 answer_note zh`: 两个一样的 is not idiomatic, and 个 (head, nose) is missing from the note.
  - current: 手、脚、眼睛、耳朵是两个一样的，用“只”；嘴用“张”。
  - wanted: 手、脚、眼睛、耳朵都是成对的，用“只”；嘴用“张”；头、鼻子用“个”。
- **B** · `B1U4 exercises item 2 prompt_zh; B1U5 exercises item 3 prompt_zh; B1U4 i_can statements[1] zh`: 老图画 sounds like 'an old painting'. Textbooks say 从前的样子 / 古时候的写法.
  - current: 连一连：字和它的老图画。／……和它们的老图画连起来。
  - wanted: 连一连：字和它从前的样子。／……和它们从前的样子连起来。
- **B** · `B1U4 exercises item 1 prompt_zh`: “老师说”才做 is hard to parse (who says what).
  - current: 听一听，跟着做：“老师说”才做。
  - wanted: 听一听，做一做：听到“老师说”才做。
- **B** · `B1U4 take_home tracks[0] days[1] task_zh`: 说三句你自己 is ungrammatical.
  - current: 说三句你自己：……
  - wanted: 说三句话，说一说你自己：……
- **C** · `B1U4 exercises item 11 prompt_zh`: 说你的小怪物 needs 说一说; the partner's action is unclear.
  - current: 背对背：用第十题的话说你的小怪物，同学画出来。
  - wanted: 背对背：用第十题的话说一说你的小怪物，同学听了，把它画出来。
- **C** · `B1U4 exercises item 3 answer_note zh`: 是一个字 is loose.
  - current: “目、足、耳、口”是一个字；
  - wanted: “目、足、耳、口”都只有一个字；
- **C** · `B1U4 exercises item 6 prompt_pinyin (and all title pinyin)`: Pinyin titles are capitalised inconsistently: 《Xiǎohóng de jiā》 vs 《wǒmen bù yíyàng》, 《wènhǎo gē》, 《jìng yè sī》, 《shān cūn yǒng huái》, 《shēntǐ gē》, 《yǒng é》, 《mǐn nóng (qí èr)》, 《shàngkè gē》, 《yuán rì》, 《wǒ de shūbāo》.
  - current: 《wǒmen bù yíyàng》
  - wanted: 《Wǒmen bù yíyàng》 (capitalise the first letter of every title, book-wide)

## B1U5 动物朋友

- **A** · `B1U5 exercises item 5 stem_zh[3] / answer[3]`: The key says 一条虫子, but the 课文 says 一只小虫子 and item 7's key repeats 一只小虫子. A child who copies the text is marked wrong. Both are used (条 for worm-like, 只 for insects).
  - current: 一＿＿虫子 → 条
  - wanted: Replace the stem with one that has a single answer, e.g. 一＿＿鸡 (只), and keep 鱼 and 蛇 for 条; or accept 只／条 with the note: 课文里说“一只小虫子”，长长的虫子也说“一条”。 Update prompt_en ('a fish, a worm and a snake') to match.
- **A** · `B1U5 exercises item 9 script_zh[0]`: John's ruling LEDGER-0050: animals are counted with 只 (几个动物 → 几只动物).
  - current: 很久以前，十二个动物比一比，看谁先过河。
  - wanted: 很久以前，十二只动物比一比，看谁先过河。
- **A** · `B1U5 activity title_zh`: Same ruling (LEDGER-0050).
  - current: 十二个动物来比一比
  - wanted: 十二只动物来比一比
- **A** · `B1U5 take_home tracks[0] days[2] task_zh`: Same ruling (LEDGER-0050).
  - current: 到外面走一走，看见一个动物，就用中文说出它的名字。
  - wanted: 到外面走一走，看见一只动物，就用中文说出它的名字。
- **B** · `B1U5 activity steps[0] zh`: Role play: say what each child does; avoids 一个动物.
  - current: 十二个同学，每人一个动物：鼠、牛、虎、兔……
  - wanted: 十二个同学，每人演一种动物：鼠、牛、虎、兔……
- **B** · `B1U5 activity steps[1] zh`: Mainland usage is 讲故事 (item 9's note already says 讲故事).
  - current: 老师说故事，动物们走到前面去。
  - wanted: 老师讲故事，动物们走到前面去。
- **B** · `B1U5 exercises item 12 answer[1]`: The model animal is a rabbit (一只), so the reason asked for is why 只, not why 条.
  - current: 一只。（为什么用“条”，可以用英文说。）
  - wanted: 一只。（为什么用“只”、不用“条”，可以用英文说。）
- **B** · `B1U5 exercises item 12 prompt_zh`: Subject switches with no 请.
  - current: 读第十一题的谜语，同学猜一猜。
  - wanted: 读第十一题的谜语，请同学猜一猜。
- **B** · `B1U5 i_can statements[0] zh`: 中文的小狗 / 英文的小狗 is awkward ('a Chinese dog').
  - current: 我会说中文的小狗“汪汪”叫，英文的小狗 woof。
  - wanted: 我会说小狗的叫声：中文是“汪汪”，英文是 woof。
- **C** · `B1U5 exercises item 7 answer[2]`: 明明的狗尾巴 can read as 狗尾巴(草); add the comma as in the question.
  - current: 明明的狗尾巴很长。
  - wanted: 明明的狗，尾巴很长。
- **C** · `B1U5 exercises item 4 answer_note zh`: 问话 → 问句.
  - current: 老师还可以说一个问话里的 ma（像“你好吗？”）
  - wanted: 老师还可以说一个问句里的 ma（像“你好吗？”）
- **C** · `B1U5 exercises item 1 answer_note zh`: 一样的动物 → 同一种动物.
  - current: 一样的动物，叫声不一样。
  - wanted: 同一种动物，中文和英文说的叫声不一样。

## B1U6 好吃的

- **B** · `B1U6 exercises item 3 prompt_pinyin; B1U7 exercises item 2 prompt_pinyin`: The pinyin line prints the component ⺮ instead of its name.
  - current: Nǎge zì yǒu “⺮”? ／ nǎ xiē zì yǒu “⺮”?
  - wanted: Nǎge zì yǒu “zhú”? ／ nǎ xiē zì yǒu “zhú”? (as 艹 is “cǎo” and 犭 is “quǎn”)
- **B** · `B1U6 exercises item 2 answer_note zh`: John's ruling LEDGER-0172 (no 从……来的); 别的话 is also vague.
  - current: 这些词从别的话来，听起来像英文。汉字太难，只听、只看拼音。
  - wanted: 这些是外来词，听起来像英文。汉字太难，只听，只看拼音。
- **B** · `B1U6 speaking model zh`: Unit 1 teaches 您好 for adults; the customer greets an adult server.
  - current: 阿姨，你好！……
  - wanted: 阿姨，您好！…… (pinyin: Āyí, nín hǎo!)
- **B** · `B1U6 speaking model zh; exercises item 11 stem_zh[2]`: The menu sells 菜包子 一份四个, but the model orders 两个菜包子 / 两个包子.
  - current: 我要两个菜包子……／两个包子，一碗面，对不对？
  - wanted: 我要四个菜包子……／四个包子，一碗面，对不对？ (or drop （一份四个） from the menu)
- **B** · `B1U6 exercises item 6 prompt_zh`: 一起读 means reading in unison; the English asks for three parts.
  - current: 三个人一起读课文，回答问题。
  - wanted: 三个人分角色读课文，再回答问题。
- **B** · `B1U6 exercises item 7 questions_zh[2] / answer[2]`: 什么有牛肉 is unnatural.
  - current: 什么有牛肉？／牛肉面有牛肉。
  - wanted: 哪个菜里有牛肉？／牛肉面里有牛肉。
- **B** · `B1U6 exercises item 11 answer_note zh`: 在对的时候 is an anglicism ('at the right time').
  - current: 老师看：在对的时候说“请”“谢谢”“不客气”；
  - wanted: 老师看：该说“请”“谢谢”“不客气”的时候，都说了；
- **B** · `B1U6 take_home tracks[0] days[3] task_zh`: Kinds of food are counted with 样.
  - current: 教家里的一个人说三个吃的、喝的。
  - wanted: 教家里的一个人用中文说三样吃的、喝的。
- **C** · `B1U6 exercises item 11 prompt_zh`: Quote the scene; 用上.
  - current: 三个人演一演：在饭店，用第十题写的话。
  - wanted: 三个人演一演“在饭店”，用上第十题写的话。
- **C** · `B1U6 activity steps[3] zh / say_model zh`: 我们好了 is colloquially fine; 放好了 is clearer.
  - current: 我们好了！
  - wanted: 我们放好了！

## B1U7 我们的教室

- **B** · `B1U7 exercises item 11 prompt_zh`: 请同学放好 reads as 'ask the partner to tidy up'.
  - current: 用第十题的话告诉同学东西在哪里，请同学放好。
  - wanted: 用第十题的话告诉同学东西在哪里，同学把贴纸放在图上。
- **B** · `B1U7 exercises item 11 answer_note zh`: 放东西的词说的次序对 is unclear.
  - current: 放东西的词说的次序对；
  - wanted: 说东西在哪里，次序对（先说桌子、书包，再说上面、里面）；
- **B** · `B1U7 take_home tracks[0] days[4] task_zh`: The teacher 给……上课; 跟……上课 means attending a class with them.
  - current: 做老师：跟家里人或者玩具上一次课，从“上课”到“下课”。
  - wanted: 做老师：给家里人或者玩具上一次课，从“上课”到“下课”。
- **C** · `B1U7 exercises item 6 prompt_zh`: The task marks objects too, not only people.
  - current: 读课文，在教室图上写出谁在哪里。
  - wanted: 读课文，在教室图上标出老师、明明、小红、门和黑板。
- **C** · `B1U7 text paragraphs_zh[2]; extension reading paragraphs_zh[0] (unchanged)`: John's ruling LEDGER-0266 used 一本笔记本; the 课文 and the extension reading still say 一个笔记本.
  - current: 一个笔记本
  - wanted: 一本笔记本

## B1U8 春节

- **B** · `B1U8 exercises item 11 answer_note zh`: The child greets the teacher; 老人 is wrong for a teacher. Use 长辈.
  - current: 对老人说话有礼貌；
  - wanted: 对长辈说话有礼貌；
- **B** · `B1U8 speaking model pinyin`: Proper noun must be capitalised, as Chūnjié is.
  - current: Chūnjié hé shèngdàn jié yíyàng
  - wanted: Chūnjié hé Shèngdàn Jié yíyàng
- **C** · `B1U8 exercises item 7 questions_zh[2]`: The card is written.
  - current: 小红说了什么新年的话？
  - wanted: 小红写了什么新年的话？
- **C** · `B1U8 exercises item 7 stem_zh`: 我爱你们 is the usual card wording.
  - current: 我很爱你们！
  - wanted: 我爱你们！ (item 10 stem: 我爱您！)
- **C** · `B1U8 exercises item 10 answer_note zh`: 您 is for an elder, not for any one person.
  - current: 写给一个人用“您”，写给两个人用“你们”。
  - wanted: 写给一位长辈用“您”，写给两个人用“你们”。
- **C** · `B1U8 exercises item 2 pairs[2].right`: The photo shows lanterns, not street lights.
  - current: street lights in Singapore
  - wanted: lanterns over a street in Chinatown, Singapore
- **C** · `B1U8 exercises item 3 prompt_pinyin`: Second quoted phrase starts lowercase.
  - current: “Fú dào le” hé “fú dào le”
  - wanted: “Fú dào le” hé “Fú dào le”
- **C** · `B1U8 i_can statements[1] zh`: 用两只手 / 双手.
  - current: 我会用“您”给老人拜年，两只手接红包。
  - wanted: 我会用“您”给老人拜年，用两只手接红包。
- **C** · `B1U8 take_home tracks[0] days[3] task_pinyin`: Comma missing after the bracket.
  - current: (shuō Yīngwén yě kěyǐ) nǐ yòng
  - wanted: (shuō Yīngwén yě kěyǐ), nǐ yòng
- **C** · `B1U8 take_home tracks[1] days[4] task_zh`: Recipient first.
  - current: 再做一张新年卡，给家里的一个人。
  - wanted: 再给家里的一个人做一张新年卡。

## Book-wide 

- **C** · `Book 1 pinyin, quoted whole sentences (e.g. B1U1 i_can statements[1], take_home tracks[1] days[4]; B1U5 take_home tracks[1] days[4])`: A quoted full sentence is capitalised in some lines (“Lǎoshī hǎo!”, “Wáng lǎoshī hǎo! Wǒ jiào …”) and lowercase in others (“nǐ jiào shénme míngzi?”, “wǒ ài nǐ!”). Pick one rule.
  - current: “nǐ jiào shénme míngzi?” / “wǒ ài nǐ!”
  - wanted: “Nǐ jiào shénme míngzi?” / “Wǒ ài nǐ!”

## Checked and found correct

- Answer keys checked against the texts: U1 items 5, 8, 9; U2 items 1, 3, 5, 7; U3 items 4 (stroke counts), 5, 6 (cards 3/2/2/1/1/1 match the 课文 after ruling E59); U4 items 3–6; U5 items 2, 6, 7, 9 (zodiac order); U6 items 3–7; U7 items 2, 4, 6; U8 items 4–7.
- New texts: 《外公和外婆》 (B1U2 extension) is natural and consistent with the 课文 (Mum is Australian, her parents do not speak Chinese). The B1U6 menu and the B1U8 card are natural. The card's addressee line with a colon, the wish and the name at the end are the correct Chinese card layout.
- Teacher listening scripts (U1 items 1–2, U2 items 1–2, U3 items 1, 3, U4 item 1, U5 items 1, 4, 9, U6 items 1–2, U7 item 1, U8 items 1, 3) are natural. Animal sounds (汪汪, 喵喵, 咩咩, 哞哞, 叽叽喳喳), loan words (咖啡, 可乐, 汉堡包, 三明治, 巧克力, 披萨) and one-hand number signs are correct.
- Facts checked: 好 = 女 + 子; ⺮ in 笔 and 筷; 火 in 灯, 烟, 炮; 福倒了/福到了; the zodiac race order; 手足 = brothers; 心里想.
