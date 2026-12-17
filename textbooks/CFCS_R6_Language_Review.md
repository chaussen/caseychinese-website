# CFCS Round 6 — 语言审查（只管一句话：中文地不地道）

审查人：语言岗（lead）。审查日期：2026-12-16。
范围：`content_b1.json` … `content_b4.json` 四本书里**所有学生看得见的中文**——课文、拓展阅读、文化块、词汇表、练习题干/选项/答案、听力稿、口语示范、i_can、字卡例句。
不在本岗范围：架构、进阶、字符覆盖、平衡表、生成块——由结构岗负责（本文最后一节只做交接，不改）。

## 状态（2026-12-16）

- **LEDGER-0320：已核，不需要写条目，也不要再问。** `status: ruled`、`disposition: fixed`、`decided_by: John, R5 D3 (14 December 2026)`；ruling 原文：series is **THREE** textbooks — Foundation, Elementary, Intermediate；**Book 4 (Senior) is a retained draft**，validated and rendered but not shipped；**no shipped book may promise a fourth**。落地 commit `b79e733`，同批写入 `Content_Schema_v2_1.md` 顶层「Series length」。`CFCS_R5_DECISIONS_OPEN.md` Round 6 第 1 条已在原处标为 **CLOSED** 并附证据。结论：四本书都可审可渲染，**已发行的系列是三本**；B1–B3 不得出现第四本的承诺。
- **本轮不改任何 content_b*.json**：语言岗只出 field patch，落地在签名之后，按 `Rebuild_Workflow_v4.md` 顺序（`pinyin_sync.py --fix` → `build_backmatter.py` → 两个 gate → `render_r5.py`）。
- **交付内容**：A 级 21 条、B 级 24 条、C 级 13 条，每条带「位置 / 现文 / 问题 / 建议」；另 R1–R5 同段重复。全部可直接当 patch 打。
- **不在本岗（结构岗接）**：平衡表（每单元新增词汇行、文化术语、i_can 数量）、`core_in_reading` 缺口（B2U2、B4U1/U2/U5/U6/U7/U8）、架构与进阶、生成块。语言岗只给语言侧证据：B2 文化术语偏高与 B3 文化块「两遍式」冗余同源。
- **当前 gate**：`validate_governance.py` B1–B4 各 `0 error(s), 0 warning(s)`；`r5_check.py` `0 failure(s)`。`r6_structure_check.py` 0 failure、8 note。拼音已在临时 venv 用 `pypinyin 0.55.0` 做**只读**核对：`pinyin_sync.py` 四本书共 7377 对，0 sandhi、0 drift、exit 0（未改任何 content_b*.json）。
- **PDF 共同门禁（提案，待 John 签）**：`CFCS_R6_Joint_Gate_Proposal.md` —— 一本书只有在语言岗和结构岗对**同一内容哈希**都签 PASS / PASS_WITH_WAIVERS 才能出 PDF；语言侧 A 零容忍，B 是容忍区（1–3 条带 waiver 可放行，≥4 或任一 A 即 BLOCK），C 永不阻塞。**按此现行标准，A 级 patch 未落地，语言侧当前是 BLOCK，不是可出版状态。**

## 判据

一条中文算「不地道」，指下面任一条成立，不指「难」或「简单」：

1. **搭配错**：两个词各自都对，合起来中文不这么说（如 `看信息`、`一条一条地查`）。
2. **量词/结构错**：`一个老话`、`两个人一人在一头`。
3. **英语底子**：句子是英文句法逐词搬过来的（`用“头”想的`、`还在你的将来里`、`最想做的是画家`）。
4. **词义用错**：`反问`、`最有用`（该说「最珍贵」）、`才会不见`。
5. **句子没说完/自相矛盾**：`会唱歌，也是会。`、`王老师…他会的，你帮他`（此条经核对**不存在**，见「已核对无误」）。
6. **同段重复**：同一句或同一意思在同一块里说了两遍。

级别：**A** = 必须改（病句/错义/重复）；**B** = 该改（中文不这么说，但读者猜得到）；**C** = 可改（更自然，非错）。

## 结论

- **B1、B2 总体地道**：句子短是分级所致，不是病句。真正的问题集中在文化块的解释句（`有一个老话`、`看太阳走出来的`）和少数几个词（`收钱的纸`、`中文字`）。
- **B4 密度最高**：拓展阅读是四本书里翻译腔最重的地方——`一大本纸`、`两条路都走得到`、`还在你的将来里`、`最想做的是画家`、`这句话，现在她对我们说了很多次`。
- 硬伤集中在两处：**B4U7 的 `他很晚了还没有睡`**（两处，病句）和 **B2U4 的 `会唱歌，也是会。`**（句子不成立）。
- 另有 5 处**同段重复**（B3U4 拓展、B3U7 拓展、B3U4/B3U8/B3U1 文化块），已单列，其中文化块的两遍式重复请结构岗定夺（是他们清单里的 H/M 项）。

统计：A 级 21 条，B 级 24 条，C 级 13 条，重复 5 条。

## 修改清单（按书）

### B1

| ID | 位置 | 现文 | 问题 | 建议 |
|---|---|---|---|---|
| L01 | B1U4 culture `body_zh` | 中国人认为，人是用“心”想的，不是用“头”想的。 | **A** 英语 think with your head；中文说「用脑子想」，不说「用头想」 | …不是用“脑”想的。（`脑` 若不在本级字表，按规则 9 加词条，不要保留病句） |
| L02 | B1U5 text `paragraphs_zh[3]` | 鸟儿会叫，也会飞，它们的毛是黑白的。 | **B** 鸟的 cover 叫「羽毛」，`毛` 用于兽类 | 它们的羽毛是黑白的。 |
| L03 | B1U8 text `paragraphs_zh[4]` | 外面有烟花，火红火红的，很好看。 | **B** 烟花是五色的；`火红火红` 只能形容红的东西，读起来像病句 | 外面有烟花，红的、黄的、蓝的，很好看。 |
| L04 | B1U6 culture `body_zh` | 中国人吃饭用筷子，一只手就可以吃。 | **C** 后半句缺主谓，「一只手就可以吃」不像中文 | 中国人吃饭用筷子，一只手就能吃。 |
| L05 | B1U7 culture `body_zh` | 学写中文字，很多学校用田字格 | **A** `中文字` 不是中文词；本书系 B3U6、B4U4 已用「汉字」 | 学写汉字，很多学校用田字格 |
| L06 | B1U3 culture `body_zh` | 所以办喜事的时候不用白花，也不用白色的信封。 | **C** `白花` 是丧事专用物，喜事本就不用，逻辑绕 | 所以办喜事的时候不用白色的花，也不用白色的信封。 |
| L07 | B1U7 text `paragraphs_zh[0]` | 前面是门，后面是黑板。 | **C** 中文教室的默认图式是「前面是黑板」；若此处确指澳洲教室布局，请结构岗确认是否有意 | 前面是黑板，后面是门。（**待结构岗确认**，勿擅改） |

### B2

| ID | 位置 | 现文 | 问题 | 建议 |
|---|---|---|---|---|
| L08 | B2U2 culture `body_zh` | 有一个老话：“一日为师，终身为父。” | **A** 量词错，谚语用「句」 | 有一句老话： |
| L09 | B2U3 culture `body_zh` | 二十四节气是看太阳走出来的 | **A** 「看太阳走出来」不成话 | 二十四节气是根据太阳的位置定出来的 |
| L10 | B2U4 culture `body_zh` | 两个人一人在一头，你打一下，我打一下。 | **B** 语序叠架 | 两个人一人站一头（或：一人一头） |
| L11 | B2U7 culture `body_zh` | 这两个日子用的是农历，不是我们上学用的那一个。 | **B** 「上学用的那一个」指代不清 | 不是我们平时用的那一种日历。 |
| L12 | B2U8 culture `body_zh` | 一起做工作的，叫同事 | **B** 「做工作」不成词 | 一起工作的，叫同事 |
| L13 | B2U6 text `paragraphs_zh[10]` | 收钱的纸上写着六十元五角。 | **A** 「收钱的纸」是绕圈子的说法 | 小票上写着六十元五角。（`小票` 按规则 9 加词条） |
| L14 | B2U4 extension `reading` | 王老师说：“会唱歌，也是会。” | **A** 句子不成立（`是…` 后面必须有宾语） | 王老师说：“会唱歌，也是一种本事。” |
| L15 | B2U4 extension `reading` | 我跑了一次，跑得不快，可是我没有走。 | **B** 「没有走」歧义（走了＝离开／走路） | 可是我没有停下来走。（或：可是我跑完了） |
| L16 | B2U3 text `paragraphs_zh[7]` | 天气怎么样，谁也不知道。 | **B** 缺情态，中文说「说不准」 | 天气会怎么样，谁也说不准。 |
| L17 | B2U2 extension `reading` | 门口有一张纸，上面写着我们二十个人的名字。 | **B** 名单是贴着的，不是立在地上的 | 门上贴着一张纸，上面写着我们二十个人的名字。 |
| L18 | B2U1 text `paragraphs_zh[7]` | 我先写老师给的中文字 | **A** `中文字` + `老师给的` 双重不自然 | 我先写老师留的汉字（或：老师布置的作业） |
| L19 | B2U7 text `paragraphs_zh[2]` | 我们一家人坐在门外，一起吃月饼 | **C** 中秋赏月在院子/阳台，`门外` 偏「屋外站着」 | 坐在院子里（或：在外面） |
| L20 | B2U6 extension `reading` | 要的东西多，钱少，就要想一想 | **C** 两个短句并列缺连接 | 想要的东西多，钱又少，就要想一想 |
| L21 | B2U7 extension `reading` | 就是记住这一个人。 | **C** 缺「为了」 | 就是为了记住这个人。 |
| L22 | B2U8 extension `reading` | 他从中国来，来了两个星期。 | **C** 缺「才」，时间短的意思出不来 | 他从中国来，来了才两个星期。 |
| L23 | B2U3 extension `reading` | 下了雪，我们就在外面堆雪人：两只手，一个大头。 | **C** 冒号后是碎片，不像叙述 | 先堆一个大雪球当身子，再堆一个小雪球当头，还要两只手。 |

### B3

| ID | 位置 | 现文 | 问题 | 建议 |
|---|---|---|---|---|
| L24 | B3U7 text `paragraphs_zh[1]` | 一个塑料袋要很久很久才会不见 | **A** 「不见」不能做结果补语说降解 | 要很久很久才会烂掉（或：才会消失） |
| L25 | B3U2 text `turns` | 吃得太多，身体不会好。 | **B** 「身体不会好」不像中文的因果 | 吃得太多，对身体不好。 |
| L26 | B3U6 text `paragraphs_zh[1]` | 他一天要用八九个小时，晚上还要看信息。 | **B** 「看信息」是英文 check messages；中文看邮件/看资料 | 晚上还要看邮件。 |
| L27 | B3U6 extension `reading` | 想跟远的地方的人说话，要写信。 | **B** 「远的地方的人」三层定语 | 想跟远方的人说话，要写信。 |
| L28 | B3U6 extension `reading` | 写信的人天天看门口，等一个月才等得到回信。 | **B** 等信看的是信箱 | 写信的人天天看信箱，等一个月才等得到回信。 |
| L29 | B3U7 text `paragraphs_zh[2]` | 再扔进对应的垃圾桶。 | **B** 「对应」是公文词 | 再扔进相应的桶里。 |
| L30 | B3U8 culture `body_zh` | 答对了有小东西送你。 | **B** 无主句 + `小东西` 像贬义 | 答对了有小奖品。 |
| L31 | B3U1 extension `reading` | 它是一座小楼，有一楼和二楼 | **A** 「有一楼和二楼」不是中文的说法 | 它是一座小楼，只有两层 |
| L32 | B3U5 text `turns` | 因为大家心里想的，都放到故事里去了。 | **B** 「想的」后缺中心语 | 因为大家心里想的东西，都放到故事里去了。 |
| L33 | B3U5 extension `reading` | 门口一下子就不亮了。 | **B** 龙挡住光，说「黑了/暗了」 | 门口一下子就黑了。 |
| L34 | B3U2 extension `reading` | 我想学爷爷，做一个健康的人。 | **C** 「学爷爷」+「做一个健康的人」搭配松 | 我想像爷爷那样，做一个健康的人。 |

### B4

| ID | 位置 | 现文 | 问题 | 建议 |
|---|---|---|---|---|
| L35 | B4U7 text `paragraphs_zh[1]` | 他很晚了还没有睡，看见床前一片白，以为是霜。 | **A** 病句（`很晚了` 不能修饰「没有睡」）；同句在 B4U7 出现两次 | 已经很晚了，他还没有睡，看见床前一片白，以为是霜。（两处同改） |
| L36 | B4U3 extension `reading` | 回家的路上，我反问妈妈：“为什么这里也有贫穷？” | **A** `反问` 指用问句反驳，这里只是提问 | 我问妈妈 |
| L37 | B4U4 extension `reading` | 这是我们家最有用的一件东西。 | **A** 传家绸子说「最有用」是词义错位 | 这是我们家最珍贵的一件东西。 |
| L38 | B4U1 extension `reading` | 她八岁的时候，最想做的是画家。 | **A** 「想做的是画家」主宾不搭 | 最想当的是画家。（或：最想做的是当画家） |
| L39 | B4U1 extension `reading` | 可是妈妈每年都给她买一大本纸。 | **A** 纸论「沓/本画纸」，不说「一大本纸」 | 一大沓画纸 |
| L40 | B4U1 extension `reading` | 画是一条路，教也是一条路，两条路都走得到。 | **A** 路说「走得通」，不说「走得到」 | 两条路都走得通。 |
| L41 | B4U1 extension `reading` | 我最喜欢的不是画，是我愿意把心里的东西给别人看。 | **B** 名词与从句并列 | 我最喜欢的不是画画，而是把心里的东西给别人看。 |
| L42 | B4U1 extension `reading` | 这句话，现在她对我们说了很多次。 | **B** 语序与体标记都不对 | 这句话，她常常对我们说。 |
| L43 | B4U1 extension `reading` | 王老师的房间里还有一大本画。 | **B** 同 L39 | 一大本画册（或：一沓画） |
| L44 | B4U1 extension `reading` | 十年以后会不会还在你的将来里？ | **A** 「在将来里」是英文 in your future | 十年以后会不会还是你将来想做的一件事？ |
| L45 | B4U1 text `paragraphs_zh[1]` | 你们现在要做的，是先看见自己的兴趣。 | **B** 兴趣是「看清/弄明白」，不是「看见」 | 先看清自己的兴趣。 |
| L46 | B4U1 text `paragraphs_zh[1]` | 可是我不知道哪一个是我的将来。 | **C** 缺情态 | 哪一个会是我的将来。 |
| L47 | B4U1 text `paragraphs_zh[5]` | 这对你们是一个挑战。 | **B** 缺「来说」 | 这对你们来说是一个挑战。 |
| L48 | B4U2 text `paragraphs_zh[0]` | 一个学生用电脑画了一个图 | **B** 图论「幅/张」 | 画了一幅图 |
| L49 | B4U2 text `paragraphs_zh[2]` | 发布前有编辑一条一条地查 | **C** 查新闻说「核对」 | 逐条核对 |
| L50 | B4U3 extension `reading` | 把米和饼放到袋子里 | **B** 食物银行发的是米、面、罐头；`饼` 单说（饼＝饼干？）指代不清 | 把米和面放到袋子里 |
| L51 | B4U4 text `paragraphs_zh[2]` | 两千多年以前的人，用手一个一个做出来的。 | **B** 缺判断词，句子悬空 | 是两千多年以前的人用手一个一个做出来的。 |
| L52 | B4U4 extension `reading` | 让它再走一个世纪 | **B** 绸子说「传」，不说「走」 | 让它再传一个世纪 |
| L53 | B4U4 text `paragraphs_zh[5]` | 这就是我们读史书的道理。 | **C** 读史书讲「意义」 | 这就是我们读史书的意义。 |
| L54 | B4U5 culture `body_zh` | 在澳大利亚，我们考的不是高考。 | **A** 「考的不是高考」绕且不像中文 | 在澳大利亚，我们没有高考。 |
| L55 | B4U5 culture `body_zh` | 但是不允许女性应考。一千三百年里，没有出一个女状元。 | **B** 突然插入，缺时间标记；`出一个` 缺「过」 | 但是那个时候，女性不允许应考。一千三百年里，没有出过一个女状元。 |
| L56 | B4U5 culture `body_zh` | 中国人家里的大人，很多还是那句老话 | **C** 主谓不接 | 中国人家里的大人，很多还是那句话 |
| L57 | B4U6 culture `body_zh` | 一八五五年，维多利亚立法向上岸的中国人征收一笔很高的人头税。 | **A** 「立法」不作及物动词 | 维多利亚通过法律，向上岸的中国人征收一笔很高的人头税。 |
| L58 | B4U8 culture `body_zh` | 在台上说话，不是外国来的事。 | **A** 「外国来的事」不成话 | 在台上说话，不是外国才有的事。 |
| L59 | B4U8 extension `reading` | 台下的几十个人都被吸引住了，我先说了一句：“我弟弟四岁……” | **B** 顺序倒置：话还没说，人已被吸引；应先说台词，再写反应 | 我先说了一句：“我弟弟四岁……”台下的几十个人都被吸引住了。 |
| L60 | B4U5 text `paragraphs_zh[5]` | 工作是两个人的事：你适合它，它也要适合你。 | **C** 一份工作涉及的不止两人，比喻偏 | 工作是两方的事（或：你和工作是两方） |

## 同段重复（重复 = 中文编辑意义上的错，请结构岗并入其清单）

| ID | 位置 | 重复内容 |
|---|---|---|
| R1 | B3U7 extension `reading` | 「鱼开了口，一下就把它吃了进去。」紧接着重复一次（前句已含此意） |
| R2 | B3U4 extension `reading` | 「北方人说的话跟普通话差不多；南方很多地方说的话跟普通话很不一样。」后文又写「南方人说的也是汉语，可是很多地方说的话跟普通话很不一样。」 |
| R3 | B3U4 culture `body_zh` | 两段都把「北京在北边，南京在南边…首都」讲一遍；「中国的首都是北京」出现两次 |
| R4 | B3U8 culture `body_zh` | 「北方人除夕包饺子，南方人做别的吃的。」出现两次 |
| R5 | B3U1 / B3U2 / B3U3 / B3U7 culture `body_zh` | 每个块都是「先讲一遍、再浅讲一遍」的两遍式结构（同一批事实两组句子）；B3U1 甚至把「图书馆旁边是公园」说了两遍 |

R5 属结构/篇幅问题（文化块 4–10 条术语的差距也出在这里），本岗只提供语言证据：**两遍式段落每一遍单独看都是好中文，合起来是冗余**。

## 已核对无误（不要改）

逐条核过，下面这些看着「可疑」其实是对的，避免后续被误改：

- **B2U8 课文**：`王老师说：“好朋友就是这样：你会的，你帮他；他会的，他帮你。”` ——正确；口语示范里作 `你会的你帮他，他会的他帮你` 也对（去逗号）。此前疑为「他会的，你帮他」，**不成立**。
- **时差**：B2U1「中国比这里晚两三个小时」与 B4U2「我们这里比中国早三个小时」方向一致（墨尔本 +11，北京 +8）。
- **B3U4 / B4U4 数字与史实**：十四亿／两千多万、八千多个兵马俑、一八五〇年代金矿、一八五五年人头税、小柏克街——与常识相符。
- **生肖、农历、二十四节气、七夕、元宵、科举 1300 年**：表述正确。
- **B1U3「那个是什么颜色？」**：口语可接受（指着东西问），不改。
- **`爸爸的同学…叫叔叔`**：中文亲属称谓习惯正确。
- **拼音**：所见各块拼音与汉字一致（沙变调、轻声均正确）；`pinyin_sync.py --fix` 仍应在改文后跑一遍。

## 交接（不属本岗，供结构岗）

1. **LEDGER-0320 不需要写**。`CFCS_QA_Decisions_Ledger.json` 里已有该条：`status: ruled`、`disposition: fixed`、`decided_by: John, R5 D3 (14 December 2026)`，ruling 明写「The series is THREE textbooks… Book 4 (Senior) is a retained draft… no shipped book may promise a fourth」，commit `b79e733`（"Close D3, rule the series at three textbooks, finalize the ledger"）落地，`Content_Schema_v2_1.md` 顶层同一条规则。所以 `CFCS_R5_DECISIONS_OPEN.md` Round 6 里「请 John 确认三本还是四本」那一条是**陈旧的待办**，不是缺条目：按 AGENTS.md 规则 5/7，只有 John 能写 ledger，而他 14 Dec 已经写了。正确动作是把那条待办标为「已由 LEDGER-0320 关闭」，不要再开一条新 ruling。
2. 平衡表（词汇行／文化术语／i_can 数量）与 `core_in_reading` 缺口：结构岗。
3. R1–R5 重复：结构岗（R1、R2 可直接按上表删句子）。

## 复现

```
cd textbooks
python3 - <<'EOF'   # 重复句扫描（本文 R1–R5 来源）
# 见本轮会话：按块切句、同块内句子重复即报
EOF
python3 validate_governance.py content_bN.json
python3 r5_check.py
python3 r6_structure_check.py --table
```

改文后按 `Rebuild_Workflow_v4.md` 的顺序跑：`pinyin_sync.py --fix` → `build_backmatter.py` → 两个 gate → `render_r5.py`。

## Round 6 — re-count and language verdict (language agent, 2026-12-17)

**What changed since the signed pass.** The language agent applied the held wording and the
audit's language observations (provisional until John signs, AGENTS.md rule 3):

- R3, R4, R5: B3U1/U2/U3/U4/U7/U8 culture bodies rewritten single-pass, still >=230 Han
  and with the same terms (R5 was not a patch entry).
- L46, L47: applied in B4U1 with an equal cut (王老师看了看，说 -> 王老师说) so the 课文 stays
  at 550 Han.
- Contract section 2: the missing core characters were written into the B4 readings
  (U1/U6 in 拓展阅读, U2/U5/U7/U8 in 课文); `r6_structure_check.py` now reports 0 notes.
- B2U6 radical corner changed from the repeated 亻 to 宀 (家/室/字/宜).
- Audit wording: B2U3#10 秋天风大 -> 秋天风不大; B2U5#10 and B2U7#10 now state that an
  option may be used twice.
- M1 wording: B1/B2 `dear_student` and the 拓展 / 核心与拓展 conventions now say everyone
  reads the 拓展 card and reading; writing the extra characters is optional.
- L07/L07b closed as not adopted (structure decision 2026-12-16): keep 前面是门，后面是黑板.
- L03/L03b superseded by the applied S02/S02d.

**Re-count on the current content.**

| Book | Open A | Open B | Open C | Pinyin report | Coverage | Verdict |
|---|---:|---:|---:|---|---|---|
| B1 | 0 | 0 | 0 | 0 sandhi / 0 drift | all student-visible blocks reviewed | PASS |
| B2 | 0 | 0 | 0 | 0 sandhi / 0 drift | all reviewed | PASS |
| B3 | 0 | 0 | 0 | 0 sandhi / 0 drift | all reviewed | PASS |
| B4 | 0 | 0 | 1 (L07, accepted C) | 0 sandhi / 0 drift | all reviewed | PASS |

All 73 applied patch entries verify present in the content. The only remaining C is L07,
which never blocks. `validate_governance.py` 0 errors/0 warnings, `r5_check.py` 0 failures,
`r6_structure_check.py` 0 failures / 0 notes (pypinyin 0.55.0 in `/home/zni/.venv`).

**Language gate: PASS for B1–B4** on these hashes (B4 is a retained draft, LEDGER-0320):

| Book | content_sha256 | reader_sha256 |
|---|---|---|
| B1 | `40b7e9bb3c5d43eb819e18fb6dd380aaccc482554c011c9166dedb98321668ed` | `158d34c90c504c6d49ffd010c895290b14cc847d2eb860b3b5b89f91544ba005` |
| B2 | `f6f0b8d55ecd23d8cf633dddc2d72d47aff644a12cab278692b2f8bdacc0a433` | `5810388de8bb1155f4cda4c15a2e1a6b3fee7d8e1831179f16fe097dde507f15` |
| B3 | `63e1afc65598569639732bf007ec219a89e1c5687f7d3f636e1ee1ea63d177d9` | `aa2ff35c126dbb99c767ed5db9033119bf16b6bc07b524c9cf0e1d06857a9ff4` |
| B4 | `521fff935bc9d44c0c9d3fd96e456e700d9e245d84c7b7e8e443fc3821724dd2` | `3470c293327fbfcc6879f4cd2eec9fe0e61cd86cfd3b7ed5afd71e704618369b` |

The language-side edits are provisional until John signs them; any further content edit
invalidates this verdict and both hashes.

## B2 delta confirmation (language agent, 2026-12-18)

- B2 language PASS carried forward by delta from `f6f0b8d5…` to `66a8b699…`, string: B2U3#10 stem 3 (`exercises` item 10, `stem_zh[2]`): `秋天风不大，＿＿不太冷。` -> `春天风很大，＿＿不太冷。`. One string, one unit, no new Chinese: `春天风很大` and `春天不冷也不热` are in the printed B2U3 课文; key unchanged `因为 / 所以 / 但是 / 非常`.
- Verdict on the stem: no A-level defect. `春天风很大，但是不太冷。` is grammatical and natural (concessive); `因为` and `非常` do not fit (`因为风大` does not lead to `不太冷`; `不太冷` is not a degree complement of `非常`); `所以` did fit before and no longer does, which answers the ambiguity the earlier 秋天风不大 edit created. Same-block duplication against stem 4 (`冬天的风＿＿冷。`) is not triggered.
- Report-only pinyin: `pinyin_sync.py content_b2.json` -> 2070 pairs, 0 sandhi, 0 drift, exit 0. B1, B3, B4 hashes unchanged; their PASS stands.
- B2 language gate: PASS on `66a8b699b898019d25c55e4930d343a3e33d41f2e006a833bb97d97021d288f2` (joint gate proposal 8.7, round 1).

