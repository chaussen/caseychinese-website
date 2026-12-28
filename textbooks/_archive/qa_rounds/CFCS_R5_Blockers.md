# CFCS R5 — the six blockers

Date: 14 December 2026. Six defects where a learner following the book is marked wrong or taught a wrong form. Each entry gives: the locator, what the file says now (verbatim), why it is wrong, the exact replacement, and what else in the book moves with it.

All six are verified against `content_b1..b4.json` as committed at `b79e733`. None of them has been applied yet.

---

## B1 — Blocker 1 · 卡片 takes 张, and six places give it 个

**Locators (B1U3).** Everything below is in `content_b1.json › bands[0].units[2]`.

| # | Field | Now |
|---|---|---|
| 1 | `exercises.items[5]` (n=6, reorder) `options` and `answer` | `["十","个","有","我","卡片"]` → `["我","有","十","个","卡片"]` |
| 2 | `exercises.items[7]` (n=8, read_answer) `questions_zh[0]` | 明明有几个卡片？ |
| 3 | `exercises.items[9]` (n=10, write_sentence) `stem_zh[1]` / `answer[1]` | 写：我有＿＿个卡片。 / 我有十个卡片。 |
| 4 | `extension.writing_task.zh` and `scaffold_zh[0]` | 写一写：你有几个卡片？… / 我有＿＿个卡片。 |
| 5 | `take_home.tracks[read_write].days[4].task_zh` | 写一写：我有＿＿个卡片，＿＿个是红色的。 |
| 6 | `activity.minimum.en` | `"Everyone must say both: 我有…个 and 我喜欢…色."` |

One more, same measure word, wrong for a different reason: `exercises.items[11]` (n=12, draw_label) `answer` reads 画十个，一个一个写上颜色。 — 个 is right for cards in general, but the unit just established 张, and the stem beside it says 画十张卡片.

**Why it is wrong.** The unit's own text prints **十张卡片** three times (我有十张卡片。／三张是红色的…), exercise 7 and exercise 8 already use 张, and the activity's Chinese says 我有……张. Six of the remaining places still say 个. A child copies the worksheet and learns 十个卡片, which is ungrammatical.

**Replace with.**

```
6  reorder  options ["十","张","有","我","卡片"]  answer ["我","有","十","张","卡片"]
8  questions_zh[0]  明明有几张卡片？
10 stem_zh[1]  写：我有＿＿张卡片。   answer[1]  我有十张卡片。
12 (draw_label) answer  画十张，一张一张写上颜色。
   writing_task.zh  写一写：你有几张卡片？是什么颜色的？你最喜欢哪一个？
   scaffold_zh[0]   我有＿＿张卡片。
   take_home rw day5  写一写：我有＿＿张卡片，＿＿张是红色的。
   activity.minimum.en  "Everyone must say both: 我有…张 and 我喜欢…色."
```

**Follow-on.** B1U3 zombie check: after the edit, 个 still appears with 口人 (我家有＿＿口人) and in B1U2's counting — correct, leave them.

---

## B2 — Blocker 2 · 十分 is glossed as a clock reading

**Locator.** `content_b2.json › bands[0].units[0]` (B2U1):
- `vocabulary.rows` — `{"word":"十分","pinyin":"shí fēn","meaning_en":"ten past (the hour)","tier":"core"}`
- `characters_core.cards` for 分 — `compounds[0] = {"word":"十分","pinyin":"shí fēn","meaning_en":"ten past (the hour)"}` and `compounds[2] = {"word":"一分","pinyin":"yì fēn","meaning_en":"one minute past (the hour)"}`

**Why it is wrong.** 十分 on its own is the adverb *very / thoroughly* (十分好, 十分谢谢). "Ten past" exists only inside a clock phrase: 十点十分. As glossed, the book invites 现在十分, which no speaker says. 一分 is a *minute*, not "one minute past" — 一点一分 would be that.

**Replace with.**

```
vocabulary row   十分  shí fēn  very, quite (formal) — as in 十分好
card 分 compounds[0]  十分  shí fēn  very, quite (formal)
card 分 compounds[2]  一分  yì fēn  one minute — as in 现在是一点一分
```

Keep the clock idiom visible once, in the 点 card, which already carries 几点 and 点半: propose adding `{"word":"十点十分","pinyin":"shí diǎn shí fēn","meaning_en":"ten past ten"}` there if there is room for a fourth compound. If you would rather not teach 十分 at all at this band, delete the row and the compound and keep 分 = minute; that also clears LEDGER-0069 as *not-changed*.

**Ledger.** LEDGER-0069 is ruled *fixed* but the applied text is the wrong gloss. Reopen it and record whichever option you choose.

---

## B2 — Blocker 3 · 世界 is given the reading of 天下

**Locator.** `content_b2.json › bands[0].units[3]` (B2U4), `culture.terms` last entry:
`{"zh":"世界","pinyin":"tiānxià","en":"the world"}`.
The same unit's `culture.glossed` entry for 世界 says `"shìjiè"` — the two lines of the same block disagree.

**Why it is wrong.** 天下 is tiānxià ("all under heaven"). 世界 is shìjiè, and it is one of the most frequent words in the unit's own text.

**Replace with.**

```
culture.terms   世界  shìjiè  the world
```

If 天下 is wanted as a term in its own right, add it as a separate entry `天下 tiānxià — all under heaven; the world`, and then it needs a glossed entry too, because 天 is only W at B2U4's own unit and 下 is W from B1U4.

**Check after.** Search the whole book for `tiānxià`: one instance, this one. No other 世界 reading is affected (shìjiè appears 1× in B2, 5× in B3, 1× in B4 — all correct).

---

## B3 — Blocker 4 · 反过来 is glossed "upside down", the text says 倒过来

**Locators (B3U8).** `content_b3.json › bands[0].units[7]`.

| Block | Now | Status |
|---|---|---|
| `text.paragraphs_zh` | 爸爸带我贴春联，“福”字**要倒过来贴**。 | **correct** — the text is the model |
| `vocabulary.rows` | `反过来 fǎnguòlai — the other way up; upside down` | **wrong gloss** |
| `extension.reading` `after_tasks` comprehension question | “福”字为什么要**反过来**贴？ | wrong word |
| `exercises.items` n=11 (write_sentence) answer[4] | “福”字要**反过来**贴。 | wrong word |

**Why it is wrong.** 反过来 = *the other way round, conversely*; it describes turning a statement or a comparison around, not turning a sheet of paper over. 倒过来 = *upside down* — which is exactly what the text does with 福, and the text even explains the pun (倒 like 到, "福到了"). A student who learns the glossary's reading says 反过来贴 and is told they are wrong; a student who follows the text is contradicted by the glossary.

**Replace with.**

```
vocabulary row   倒过来  dàoguòlai  upside down; turned over
                 (keep) 反过来  fǎnguòlai  the other way round; conversely — as in 正好跟中国反过来 (U8 text)
after_task[0]    “福”字为什么要倒过来贴？
ex n=11 answer[4] “福”字要倒过来贴。
```

The 反过来 sentence in the exercise prompt list (用下面的说法各写一句话：… · 反过来) stays — that exercise wants the *conversely* sense, and the text already models it: 对，正好跟中国反过来。

**Check after.** 反过来 occurs 3× in B3U8 text/extension and 3× in exercise data. After the edit the gloss matches every occurrence; no "upside down" meaning is left attached to 反过来.

---

## B4 — Blocker 5 · the true/false key marks a true statement false

**Locator.** `content_b4.json › bands[0].units[3]` (B4U4), `exercises.items` n=6 (true_false), `stem_zh[0]` → `answer[0]`:

- Stem: 王老师写了**四个**朝代的名称。
- Key: **✗**
- Text, same unit: 王老师在纸上从左到右写下了几个名字：秦、汉、唐、明。她说：“这是**四个**朝代。”

**Why it is wrong.** The statement is a paraphrase of the sentence that follows it. Four names, called 四个朝代 by the teacher. A student who read the text correctly answers ✓ and is marked wrong; the item rewards misreading.

**Replace with either of these — your call.**

```
Option A (keep it true):   answer[0]  ✗ → ✓
Option B (make it false, one character):  stem_zh[0]  王老师写了五个朝代的名称。   answer[0] stays ✗
```

Option A tests comprehension; Option B tests counting and keeps the key unchanged. The other five stems in the item check out against the text (兵马俑 in 西安 ✓, 兵马俑是唐朝 ✓→✗, 丝绸传出去而事物传进来 ✓, 明明 on why we study history ✓, 丝绸之路始于长安 ✓).

**Ledger.** LEDGER-0316 sits on this exercise item; check its wording before this edit lands so the two do not disagree.

---

## B4 — Blocker 6 · the blank in B4U5 exercise 4 cannot be filled

**Locator.** `content_b4.json › bands[0].units[4]` (B4U5), `exercises.items` n=4 (fill_blank), `stem_zh[1]` → `answer[1]`:

- Stem: 这家书店在**招聘**＿＿店员。
- Key: **聘**

**Why it is wrong.** Supplying the key gives 这家书店在招聘聘店员. The unit is drilling 招聘 as a whole word, and 招聘 is already printed before the blank; there is no arrangement of the four answers that makes this stem correct.

**The other three in the same item are fine:** 我想找一份周末的工＿＿ (作), 做这份工作要有经＿＿吗？(验), 这份工作很适＿＿你。(合).

**Replace with either of these.**

```
Option B (blank the whole word): stem_zh[1]  这家书店在＿＿周末的店员。  answer[1]  招聘
Option C (keep 招聘, blank a taught word): stem_zh[1]  这家书店在招聘＿＿店员。  answer[1]  周末
```

A third option exists but is worse: blank a character of 招聘 itself (在招＿＿店员, key 聘). It works grammatically, but the stem then no longer shows the whole word the card teaches, and 招 is not a separate must-know item in this unit.

**Recommend Option B** — it is the only one that tests 招聘, which is what the unit's card teaches. Option C is grammatical (招聘周末的店员 is exactly the example sentence on the 聘 card) but tests 周末, which is not this unit's target.

**Consistency check.** The 聘 character card example sentence reads 这家书店在招聘周末的店员。 Adding the same 周末 to the exercise makes the item echo the card, which is what the other three items do.

---

## Summary table

| # | Unit | Kind | One-line fix | Needs your choice |
|---|---|---|---|---|
| 1 | B1U3 | exercise/activity/writing/take-home | 个 → 张 in seven places | no |
| 2 | B2U1 | vocabulary + card compounds | 十分 = very, quite; 一分 = one minute | no (optional: drop 十分, or add 十点十分) |
| 3 | B2U4 | culture terms | 世界 shìjiè | no |
| 4 | B3U8 | vocabulary + question + key | 倒过来 for "upside down"; 反过来 keeps *conversely* | no |
| 5 | B4U4 | true/false | key ✓, or stem 五个 | **A or B** |
| 6 | B4U5 | fill_blank | blank the whole word: 在＿＿周末的店员 (招聘) | **B or C** |

Applied honestly: all six are single-locator or few-locator edits except #1, which touches seven strings across four blocks of one unit.
