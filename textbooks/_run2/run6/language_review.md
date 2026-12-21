# Run 6 — language review of all four books, 21 Dec 2026

John's instruction (21 Dec 2026): all exercises in all four books were rebuilt against VCAA with new
progression and no shared templates, and some 课文 lines changed — treat every unit as new text; the
language agent owns idiom and naturalness and outranks the other lanes on wording; make the decisions
and fix the problems, then push.

Method: the run lead read every printed prose string (front matter, 诵读, 课文, 文化, speaking models)
in all four books, and four exercise reviewers (one per book, subagents) read every exercise item
against its unit. Every proposed change was verified against `content_bN.json` and applied as a field
patch with a quoted locator; nothing was changed by global replace. The pinyin checker's new
treatment of 一 in 描一描 / 算一算 as a light tone was kept, and no standing ruling was touched
(华侨/华裔 OCAO definitions, City of Melbourne acknowledgement, 有 横 first, 小红 15, 凯西中文学校
covers only, 一边看视频，一边学写字, ⺮ beside zhúzìtóu, 对……来说 on the Band 4 list).

## Fixes applied per book (field patches; 109 in all)

| Book | Prose (课文/文化/诵读/front matter) | Exercises | Pinyin normalisation | Total |
|---|---|---|---|---|
| Book 1 | 5 | 16 | — | **21** |
| Book 2 | 7 | 21 | quote style, 28 fields | **28** |
| Book 3 | 8 | 25 | quote style, 3 fields | **33** |
| Book 4 | 10 | 17 | — | **27** |

Counts are by finding; one finding may patch a Chinese string plus its pinyin and English.

## The important ones

Book 1
- 文化 pinyin: `Lǎoshī xìng wáng` → `Lǎoshī xìng Wáng` (surname capital, as everywhere else); the
  letter-spaced `b r o t h e r` → `brother`; `Xué xiě hànzì` → `Hànzì`.
- 老师-note Chinese was the weak lane: `先教一只手的做法` → `先教怎么用一只手比`; `把第十二题比的写下来`
  → `把第十二题说的话写下来`; `想一想第十二题` → `想一想第十二题里的话` (pinyin kept in step);
  `请同学吃东西，同学回答` → `一个人请同学吃东西，一个人回答` (the book's own role-play frame); one
  untranslated English sentence removed from a zh note's twin field.
- Register: 问宠物 with `小动物` (the unit's own 小猫/小狗 wording), and `连一连：用什么，做什么？`
  so the body-part match no longer reads as "what is it made of".

Book 2
- `Hànzì` capitalised in the 课文 pinyin; `一天分做十二个时辰` → `分成`; `一个叫一个“节气”` →
  `每一个都叫“节气”` (English aligned).
- Model answers that calque English: `一条不长的街` → `一条小街`; `在学校的大门` → `在学校的大门口`;
  `每张画是几点` → `每张画上是几点`.
- Teacher notes: `“斤”是中国的秤` → `是中国称东西的单位` (unit ≠ instrument); `不是不客气` (double
  negative) → `不说“请”；这样说是客气的`; `有两三个位子上放` → `在两三个位子上放`.
- Garden paths fixed: `同学说你好` → `同学说好话`; `在市场上叫` → `叫卖`; `卖四样什么东西` →
  `卖哪四样东西`; `谁和你一个月生日` → `同一个月过生日`; `给第17题介绍你的同学` → `…那个同学`;
  `一组用纸做的小人` → `一组用纸小人`.
- Pinyin quote marks normalised to the series style “ ” (28 fields were straight ASCII).

Book 3
- Comprehension count fixed: after task asks `哪四件事` — the 课文 names four (walk to school, run
  with Dad, drink water, eat less sugar); English aligned.
- `可是要有时间` → `可是要有规定` in the 手机 passage and its keyed answer, matching the unit's own
  speaking model (`要有什么规定`), and `两个材料，一个问题` → `两个材料，一起看` because the item
  asks four questions (English aligned).
- Clipped prompts/answers completed: `写出去三个地方的路` → `写出怎么去三个地方`; `我们的三天计划是
  杭州和苏州` → `是去杭州和苏州`; `在西湖骑车…看到的也更多`; `跟墨尔本的学生不一样`; `我是一九四九年
  在上海出生的`; `牛郎织女的故事`.
- Natural collocations: signs `上面写着“请安静”` (not 它说); `把水关了` (not 关上); `说明心里很高兴`;
  `没有第二个意思`; `各是哪一个？`; `让观众更爱看`.
- 文化 wording: `很多一家人都去公园玩`; `澳大利亚的社区没有大门` (matching 小区有门); ordinals and
  元宵节 pinyin joined (`Yuánxiāojié`); `再往锅里放油` (not 再在); `用完水就关好`.

Book 4
- Grammar in a model students imitate: `那些朝代、那些皇帝，都是很久以前的人` → `那些朝代已经过去
  很久了，那些皇帝也是很久以前的人` (Chinese, pinyin and English all aligned).
- Pinyin word-grouping: `zuò dònghuà` (was 动画 as two syllables) and ordinals as `dì-yī` / `dì-èr`
  (the series convention; five fields).
- Collocations and register in model text: `特别用心` for caring for animals (用功 is study);
  `走过干净的校门口` (not 走在); `另外两个来源` (not 两个别的); `不分年龄` skipped (see below);
  `先跟妈妈说一声就行`; `话写得客气的提示牌`; `星期一闭馆` (not 周一, matching the same item's own
  question); `水汽`; `要讲哪几点`; `又讲到新的例子了`; the A-not-A answer `还拜` (not `还有。`);
  `评比看三个方面：一是…二是…三是…`; `学校已经有垃圾桶了` (object named); `我听了你的留言`.
- 文化/短文: `没有两个是完全一样的`; `一家报纸说的是另一个原因` (was 别的事情, contradicting the
  next sentence); `都可以应考。在田里…` (double colon split).

## Rejected findings (9), with reasons

1. B2U7 speaking `还给朋友礼物` — proposed `还给朋友送礼物`. `送` is outside the closed vocabulary at
   B2U7, and the original is grammatical as a ditransitive 给 (给 + 人 + 物). Left as printed.
2. B3U5 speaking `弹了一首很好听的歌` — proposed `曲子`. `曲` is outside the closed vocabulary at
   B3U5; the original is acceptable colloquial. Left as printed.
3. B1U4 item 11 answer_note — the reviewer read `想 is shown for recognition only` as sitting in the
   Chinese note; it is in the English note, where an English sentence belongs. No change.
4. B1U6 item 11 `我吃好了` — proposed `我吃饱了`. `饱` is not taught until Book 3; `吃好了` is a
   normal polite finish in the family register the item models. Left as printed.
5. B3U1 item 13 `用绳子拉着狗` — proposed `牵着狗`. `拉` is acceptable here; `牵` is new to the unit.
6. B3U4 item 9 `吃了身上热` — proposed `身上暖和`. Hot dumplings in a Harbin winter: `热` is the
   plainer reading and is the unit's own character set.
7. B3U5 item 4 `Yè Gōng hào lóng` — proposed `Yègōng`. 叶公 is surname + honorific; dictionaries print
   the idiom with the split. 愚公 as one word (`Yúgōng`) is a name-word, so the pair is not a defect.
8. B3U7 item 11 `一袋垃圾图片卡` — proposed `一套`. The cards do travel in a bag; `套` is new to the
   band for no gain.
9. B4U7 item 8 `好歌是不分年纪的` — proposed `不分年龄`. Colloquially fine, and `龄` is new to the
   book; the C-gain did not justify a new character.

## Checks (all four books, after fixes)

- `validate_governance.py content_b1..b4.json`: 0 errors, 0 warnings
- `r5_check.py`: 0 failures; `r6_structure_check.py`: 0 failures, 0 notes
- `pedagogy_check.py`: 0 locations (10 waived by reader verdict)
- `exercise_check.py --book 1..4`: 0 fail, 0 advisory
- `vcaa_check.py 1 2 3 4`: 0 fail, 0 advisory
- `pinyin_sync.py` all four books: 0 sandhi changes, 0 drifted strings
- `build_backmatter.py` re-run on all four books (idempotent: second run changes nothing);
  `unit.s_support` and `back_matter.appendix`/`review` regenerated by the script, not hand-edited
- `render_r5.py --teacher` and `reader_pdf.py` re-run: `_r5_reader/` HTML and PDFs rebuilt

Two proposals were rejected by the validator itself before reverting: they would have added `送`
(B2U7) and `曲` (B3U5) outside the closed vocabulary. They are recorded above under rejected
findings.

No A-severity (hard error) findings were raised by any reviewer; the exercise sets' answer keys,
scripts, reorder items, 把-frames and sandhi were checked and are sound.
