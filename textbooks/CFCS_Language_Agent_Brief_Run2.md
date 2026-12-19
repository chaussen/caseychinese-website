# Brief for the language agent: run 2 (pedagogy reviewer), 2026-12-19

You were not part of this run. `CFCS_R6_Language_Agent_Contract.md` still holds. Your naturalness verdict outranks the pedagogy reviewer on wording (John, 19 Dec).

## What happened

John asked for a third reviewer that owns text form, level and sequence (`CFCS_Pedagogy_Reviewer.md`). It removed the Lesson 1 review block, rewrote the B1U1 课文 as one short meeting, took lines that spoke to the reader out of texts that are not talks, letters, speeches or articles, merged same-speaker turns, kept Book 1 grammar in order (了, 会, 想 from U3; 能 from U4; 最 from U6; 把 from B3), and turned the B1 写一写 items into whole-sentence questions. Every change is in `_run2/changed_strings.jsonl`.

## What is yours

51 entries carry new or reworded Chinese (`language: language-unreviewed`). Review them in this order: B1U1 课文 (13 turns), the other B1 and B2 texts, the eight B1 写一写 items, then settings. Entries marked `no new Chinese` only delete text, merge turns or relabel `text_type`; for those, a delta confirmation (Joint Gate §8.2) is enough. Please check the hand-written pinyin too (`pinyin_sync.py` reads 0 drift).

Keep the form rules when you reword: one form per text; in a dialogue every turn is said to someone in the scene and no speaker takes two turns in a row; no line to the reader except in `presentation`, `letter`, `speech`, `article`; in Book 1, single-idea turns. If idiom needs a structure the pedagogy reviewer has placed later, say so in the patch and John decides.

## Strings

| Locator | After | Reason |
|---|---|---|
| B1U1 text.turns | 王老师：你们好！我是中文老师。 / 明明：老师好！我叫明明。我是学生。 / 王老师：明明，你好！你是不是中国人？ / 明明：我不是中国人，我是澳大利亚人。我学中文。 / 王老师：这是谁？ / 明明：这是小红。她也是学生，她是我同学。 / 小红：老师好！我叫小红。我是中国人，我也学中文。 / 明明：老师，您叫什么名字？ / 王老师：我姓王，你们叫我王老师。 / 小红：王老师好！ / 王老师：明明、小红，我们下次再见！ / 明明：王老师再见！小红，再见！ / 小红：明明，再见！ | D11 + D13 (John, 18 and 19 Dec): the old turns were monologue sentences with speaker labels (明明 twice in a row, 王老师 described in front of he |
| B1U1 text.setting.zh | 在学校里，明明和小红见到王老师。 | setting matches the rewritten scene |
| B1U1 exercises.items[7].questions_zh | ["王老师姓什么？", "小红是谁？", "王老师是不是中文老师？"] | the first speaker is now 王老师; ask what the dialogue states |
| B1U1 exercises.items[7].answer | ["她姓王。", "她是明明的同学，她也是学生。", "是，她是中文老师。"] | key follows the question |
| B1U1 exercises.items[12].stem_zh | ["老师好！我叫明明。我是学生。", "这是小红。她也是学生，她是我同学。"] | copy task quotes a line that is in the new text |
| B1U1 exercises.items[12].answer | ["老师好！我叫明明。我是学生。", "这是小红。她也是学生，她是我同学。"] | key follows the stem |
| B1U1 extension.reading.paragraphs_zh | ["这是我们班。这是王老师，她是中文老师。", "这是小红，她是中国人。这是明明，他是澳大利亚人。我们都学中文。", "王老师说：“同学们好！”我们说：“老师好！”", "我们也说：“老师再见！同学再见！”"] | D11-B/D13: last paragraph spoke to the reader; 上课了/下课了 before B1U3 |
| B1U2 text.setting.zh | 明明指着家人的照片，给同学们介绍自己的家。 | the setting names the audience the talk addresses |
| B1U2 text.paragraphs_zh | ["你好！我叫明明。这是我的家。", "我家有几口人？我家有五口人：爸爸、妈妈、哥哥、弟弟，还有我。", "我爸爸是中国人，我妈妈是澳大利亚人。他们都说中文。", "我没有姐姐，也没有妹妹。我的弟弟叫小明，他还小。", "这是我爷爷，这是我奶奶。他们都是中国人，也住在澳大利亚。爷爷叫我“明明”。", "这是谁？她是我妈妈的同学，我叫她“阿姨”。", "你家有几口人？你有没有哥哥、姐姐？请你也说一说。"] | D11: a scene (leaving the grandparents) inside a photo talk; D13: 要…了 before B2 |
| B1U3 text.paragraphs_zh | ["我叫明明。我会说一、二、三、四、五、六、七、八、九、十。", "这是小红，她是我同学。小红说：“我家有七口人。”我家有五口人：爸爸、妈妈、哥哥、弟弟，还有我。", "我有十张卡片。三张是红色的，两张是黄色的，还有五张是绿色的。", "小红问我：“那个是什么颜色？”我说：“那个是蓝色的。”", "第一张是白色的，第二张是黑色的。你想要哪一张？", "老师说：“数一数，你们有多少张？”我们数：一、二、三……十。我们都说对了！"] | D11-B: a narrative that greeted and questioned the reader |
| B1U3 text.paragraphs_zh | ["我叫明明。我会说一、二、三、四、五、六、七、八、九、十。", "小红是我同学。小红说：“我家有七口人。”我家有五口人：爸爸、妈妈、哥哥、弟弟，还有我。", "我有十张卡片。三张是红色的，两张是黄色的，还有五张是绿色的。", "小红问我：“那个是什么颜色？”我说：“那个是蓝色的。”", "第一张是白色的，第二张是黑色的。你想要哪一张？", "老师说：“数一数，你们有多少张？”我们数：一、二、三……十。我们都说对了！"] | D11: 这是… pointed at nothing in a narrative |
| B1U3 text.paragraphs_zh | ["我叫明明。我会说一、二、三、四、五、六、七、八、九、十。", "小红是我同学。小红说：“我家有七口人。”我家有五口人：爸爸、妈妈、哥哥、弟弟，还有我。", "我有十张卡片。三张是红色的，两张是黄色的，还有五张是绿色的。", "小红问我：“那个是什么颜色？”我说：“那个是蓝色的。”", "第一张是白色的，第二张是黑色的。小红问我：“你想要哪一张？”我说：“我要白色的。”", "老师说：“数一数，你们有多少张？”我们数：一、二、三……十。我们都说对了！"] | D11-B: the question to the reader becomes 小红's question inside the story |
| B1U3 speaking.model.zh | 你好！我叫明明。我会数一到十：一、二、三、四、五、六、七、八、九、十。我家有五口人：爸爸、妈妈、哥哥、弟弟，还有我。我有十张卡片：三张红色的，两张黄色的，还有五张绿色的。我很喜欢红色，我同学小红也喜欢红色。你喜欢什么颜色？ | D13: 最 before B1U6 |
| B1U4 text.setting.zh | 明明指着自己的身体，给同学们说身体的名字。 | the setting names the audience |
| B1U4 text.paragraphs_zh | ["你好！我叫明明。这是我的头，这是我的手。", "我有两只手：左手和右手。我也有两只耳朵、两只眼睛，还有一个鼻子。", "“目”就是眼睛，“足”就是脚。我的脚不大也不小。", "我的头发不长。小红的头发又长又黑。她说：“你的手真大！我的手小，我们不一样。”", "我的牙很好，我天天刷牙，也天天洗手。我能用右手刷牙，也能用左手画画。", "你有几只手？你的头发长不长？请你也说一说。"] | D13/D3: 你天天刷牙不刷牙 is not a question a speaker asks; dropped |
| B1U4 extension.reading.paragraphs_zh | ["我叫小红。我的头发很长，明明的头发不长。", "我的手小，明明的手大。他的脚不大也不小。", "我们不一样。我们都有两只手、两只脚，都有一颗心。", "我天天刷牙，明明也天天刷牙。爸爸说：“你们都会长大。”"] | D13: 可是 before B2 |
| B1U5 text.setting.zh | 明明给同学们介绍他家和朋友家的动物。 | the setting names the audience |
| B1U7 text.paragraphs_zh | ["这是我们的教室。教室不大，也不小，前面是黑板，后面是门。", "老师在前面，我们坐在后面。我坐在小红的前面，小红坐在我的后面。", "我的书包里有三本中文书，一个笔记本，还有笔和纸。", "上课了，老师说：“同学们好，请坐好，打开书。”", "我们看书，也写字。老师问，我们回答。我回答对了，老师笑了，说：“很好！”", "下课了，我们到外面去。小红说：“下个星期见！”我说：“好，下个星期见！”", "你的教室里有什么？说一说，也画一画。"] | D13: 把 before B3 (ladder §4); 请坐好，打开书 is the classroom phrase without it |
| B1U7 text.paragraphs_zh | ["这是我们的教室。教室不大，也不小，前面是黑板，后面是门。", "老师在前面，我们坐在后面。我坐在小红的前面，小红坐在我的后面。", "我的书包里有三本中文书，一个笔记本，还有笔和纸。", "上课了，老师说：“同学们好，请坐好，打开书。”", "我们看书，也写字。老师问，我们回答。我回答对了，老师笑了，说：“很好！”", "下课了，我们到外面去。小红说：“下个星期见！”我说：“好，下个星期见！”"] | D11-B: last paragraph spoke to the reader; the prompt is in after_tasks |
| B1U7 speaking.model.zh | 你好！我叫明明。这是我们的教室。教室不大，黑板在前面。老师在前面，我们坐在后面。我的书包里有三本中文书、一本笔记本，还有笔和纸。上课了，老师说：“请坐好，打开书。”我们看书，也写字。老师问，我们回答。下课了，我们去外面。你的教室里有什么？ | D13: 把 before B3 |
| B1U7 exercises.items[10].stem_zh | ["请坐好，打开书。", "我坐在小红的前面。", "老师问，我们回答。", "下课了，我们去外面。"] | quotes the text as it now reads (D13) |
| B1U8 text.paragraphs_zh | ["今天是除夕。明天就是春节。我们一家人都到爷爷奶奶家过年。", "门上有红春联，门口有两个大红灯笼，家里很热闹。", "奶奶和妈妈在做年夜饭。我们一起包饺子，我包了九个，小红包了十个。", "吃了年夜饭，爷爷给我一个红包。我说：“爷爷，新年好！”爷爷也很高兴。", "外面有烟花，火红的、黄的，很好看。哥哥说：“你看，那个最大！”妈妈说：“明天学校有舞龙。”", "我今年九岁了。新的一年，我要多写中文字。", "你家过不过春节？你家过年做什么？说一说，也画一画。"] | D11-C: a diary does not greet a reader |
| B1U8 text.paragraphs_zh | ["今天是除夕。明天就是春节。我们一家人都到爷爷奶奶家过年。", "门上有红春联，门口有两个大红灯笼，家里很热闹。", "奶奶和妈妈在做年夜饭。我们一起包饺子，我包了九个，小红包了十个。", "吃了年夜饭，爷爷给我一个红包。我说：“爷爷，新年好！”爷爷也很高兴。", "外面有烟花，火红的、黄的，很好看。哥哥说：“你看，那个最大！”妈妈说：“明天学校有舞龙。”", "我今年九岁了。新的一年，我要多写中文字。"] | D11-B: a diary does not question a reader; the prompt is in after_tasks |
| B1U2 text.paragraphs_zh | ["你好！我叫明明。这是我的家。", "我家有几口人？我家有五口人：爸爸、妈妈、哥哥、弟弟，还有我。", "我爸爸是中国人，我妈妈是澳大利亚人。他们都说中文。", "我没有姐姐，也没有妹妹。我的弟弟叫小明，他还小。", "这是我爷爷，这是我奶奶。他们都是中国人，也住在澳大利亚。爷爷叫我“明明”。", "这是谁？她是我妈妈的同学，我叫她“阿姨”。阿姨来我家，我说“阿姨好”；阿姨回家，我说“阿姨再见”。", "你家有几口人？你有没有哥哥、姐姐？请你也说一说。"] | validator: prior W recycling (再见 left with the removed scene) restored inside the photo talk |
| B1U6 text.turns[10] | 明明：好！谢谢阿姨，菜很好吃！ | validator: 课文 fell to 114 汉字 after the reader turn was removed; a closing turn inside the scene |
| B2U1 text.setting.zh | 明明给同学们说一说他的一天。 | the setting names the audience |
| B2U3 text.setting.zh | 明明给同学们说一说这里的天气和四季。 | the setting names the audience |
| B2U2 text.paragraphs_zh | ["我叫明明。星期六早上，我去中文学校上课。我的学校不大，也不小，学校里有八个班。", "我在三班。我们班有二十个同学，一个老师。", "我们的老师是王老师。王老师教我们中文。", "我们的教室在大门的左边。教室里有书，有纸，也有笔。", "上课的时候，王老师说，我们就听；王老师问，我们就答。", "王老师说：“读一遍。”我们就一起读一遍。", "我不会写的字，就请老师教我。老师写一遍，我跟着写一遍。老师说：“这个字，你写对了！”", "下课了，我和同学在门外说话，也走一走。", "放学以前，我们在教室里吃午饭。吃了饭，老师带我们出去走走。", "学校的大门，早上八点半开，中午十二点半关。", | D11-B: a description that ended by addressing the reader; the same questions are exercise 9 and 14 |
| B2U4 text.paragraphs_zh | ["我叫明明。我很喜欢运动。", "在学校，下课的时候我们都出去玩。有人打球，有人跑步，有人跳高。", "我最爱打球。我跟同学一起打篮球，也踢足球。", "我跑得不快，可是我跳得很高。我们班有一个同学跑得最快，一次也没有输。", "小红不喜欢打球。她喜欢唱歌，也喜欢画画。她画得很好，画完了给我们看。", "她说：“唱歌也是运动，因为唱歌要用气，也要用力。”", "星期六早上，爸爸带我去跑步。我们跑了很远，跑完了都很累。", "星期天，我去游泳。水有一点冷，可是很好玩。", "下雨的时候，我们不出去，就在教室里画画、唱歌，也很好玩。", "王老师说：“天天动一动，比什么都好。”"] | D11-B: a recount that ended by addressing the reader; the same questions are exercise 9 and 14 |
| B2U4 text.setting.zh | 明明写一写他喜欢的运动。 | D11: written recount, not a talk |
| B2U5 text.paragraphs_zh | ["我叫明明，我住在澳大利亚。", "澳大利亚很大：东边是海，西边也是海，北边热，南边冷。", "我家在墨尔本。墨尔本是一个大城市，在澳洲的东南边。", "我家在一条不长的街上。街的两边有房子，也有大楼。", "出门走五分钟，就到了公园。公园里有草，有花，也有树。", "公园里还有一条小河，河里有鱼，也有水鸟。", "从我家到学校，走路要十分钟。爸爸开车上班，二十分钟才到。", "学校在我家的北边，公园在南边。大海离我家不远，开车半个小时就到。", "星期六，我们去海边。我在海边跑，弟弟在水里玩。", "澳大利亚也有山。山不高，山上有树，也有袋鼠。", "王老师说，中国也有大城市，也有大山大河 | D11-B: a description that ended by addressing the reader; the questions are exercise 9 and 13 |
| B2U6 text.turns | 妈妈：我们先到大街上的市场去。市场不大，可是东西很多，卖菜的、卖肉的、卖衣服的都有。我买了米、菜和肉，一共三十五块五。 / 明明：妈妈，你看，那一件红色的衣服很好看。这一件多少钱？ / 卖东西的人：三十块。 / 妈妈：太贵了，便宜一点好不好？ / 卖东西的人：好，二十五块，不能再少了。 / 妈妈：好，我买了。给你五十块。 / 卖东西的人：找你们二十五块。 / 小红：这双鞋四十块，我只有三十块。如果我有四十块，就可以买了。 / 明明：我有十块，给你。 / 小红：谢谢你！以后我还你。 / 妈妈：我们一共买了四样东西，用了六十块五，小票上写着六十元五角。买东西要看两样：一样是钱，一样是东西好不好。便 | D11-A: 妈妈 had two turns in a row (merged). D11/D13: 明明's last line was narration with 把; now said to 妈妈, and keeps 记住 (vocabulary row) |
| B2U8 text.setting.zh | 下课以后，王老师和明明、小红说话。 | D11-D: the setting asked the question the first turn asks |
| B2U8 text.turns[12] | 小红：对！有朋友，什么事都好办。 | D11-A: 明明 had two turns in a row and the last was a thought (我想：…), not speech; 小红 now answers him and keeps 好办 (vocabulary row) |
| B2U8 text.turns[12] | 对，有朋友，什么事都好办！ | punctuation only: one sentence, keeps the B2 sentence ramp at its 1.0 floor |
| B1U1 exercises.items[9].stem_zh | ["你叫什么名字？", "你是不是中国人？", "你同学叫什么名字？"] | M6: questions answered in a whole sentence, not a frame with one blank |
| B1U1 exercises.items[9].answer | ["我叫明明。", "我不是中国人，我是澳大利亚人。", "我同学叫小红。"] | sample whole-sentence answers |
| B1U2 exercises.items[9].stem_zh | ["你家有谁？", "你有没有哥哥？有没有弟弟？", "这是谁？（指着家人的照片）"] | M6: questions answered in a whole sentence, not a frame with one blank |
| B1U2 exercises.items[9].answer | ["我家有爸爸、妈妈、哥哥，还有我。", "我有哥哥，没有弟弟。", "这是我的妈妈。"] | sample whole-sentence answers |
| B1U3 exercises.items[9].stem_zh | ["你有几张卡片？", "你喜欢什么颜色？", "小红家有几口人？"] | M6: questions answered in a whole sentence, not a frame with one blank |
| B1U3 exercises.items[9].answer | ["我有十张卡片。", "我喜欢红色。", "小红家有七口人。"] | sample whole-sentence answers |
| B1U4 exercises.items[9].stem_zh | ["你有几只手？", "你的头发长不长？", "你的手大不大？"] | M6: questions answered in a whole sentence, not a frame with one blank |
| B1U4 exercises.items[9].answer | ["我有两只手。", "我的头发很长。", "我的手不大。"] | sample whole-sentence answers |
| B1U5 exercises.items[9].stem_zh | ["你家有什么动物？", "你爱什么动物？", "鸟会做什么？", "你的动物朋友可爱不可爱？"] | M6: questions answered in a whole sentence, not a frame with one blank |
| B1U5 exercises.items[9].answer | ["我家有一只猫。", "我爱马。", "鸟会飞。", "我的猫很可爱。"] | sample whole-sentence answers |
| B1U6 exercises.items[9].stem_zh | ["你最爱吃什么？", "你喝什么？", "小红的妈妈做了什么菜？", "你爱吃米饭还是面？"] | M6: questions answered in a whole sentence, not a frame with one blank |
| B1U6 exercises.items[9].answer | ["我最爱吃肉。", "我喝水。", "她做了鱼、牛肉和青菜。", "我爱吃米饭。"] | sample whole-sentence answers |
| B1U7 exercises.items[9].stem_zh | ["你的书包里有什么？", "你坐在谁的前面？", "上课了，你们做什么？"] | M6: questions answered in a whole sentence, not a frame with one blank |
| B1U7 exercises.items[9].answer | ["我的书包里有书和笔。", "我坐在明明的前面。", "上课了，我们看书，也写字。"] | sample whole-sentence answers |
| B1U8 exercises.items[9].stem_zh | ["过年，你说什么？", "今年是什么年？", "过年，爷爷奶奶给你什么？"] | M6: questions answered in a whole sentence, not a frame with one blank |
| B1U8 exercises.items[9].answer | ["我说：“新年快乐！”", "今年是＿＿年。（写今年的生肖。）", "爷爷奶奶给我红包。"] | sample whole-sentence answers |

## How to report

Field patches as before (unit, block, current, wanted, one-line reason), then your gate verdict on the new hashes in `CFCS_R6_Gate_Status.json`. B3 and B4 changed only by deletion and turn merges: a delta confirmation is enough there.
