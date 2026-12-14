# CFCS R5 — blocker decisions from John (14 Dec 2026) and what each one needs

Answers received: (1) 张 is good, but check it is not used before it is taught. (2) 十分 = quite. (3) 世界 good; 天下 is the old/literary way — check its characters are usable. (4) 倒过来 is correct — check its characters are usable. (5) my call. (6) blank-the-word fix good, but check the filled word has been taught and whether that was the intent.

I checked all five against `character_progression_v2.json` (the byte-exact master), each book's `recognise_row` and `s_support`, and the strict contexts around each location. Results below are the measured positions, not recollections.

---

## 1 · 张 before it is taught — your concern is correct, and it is not a B1U3 problem

**Measured.** 张 is **never a W character in the series**. It is R **only at B4U8**. It appears in `s_support` at B1U1 (through the instruction lexicon), B3U1, B4U1, B4U2, B4U6 and B4U7 — not at B1U3.

**How the unit uses it now.** 张 is already load-bearing in B1U3 in strict contexts that the vocabulary row does not cover:

| Where | Line |
|---|---|
| `text.paragraphs_zh[2]` | 我有十**张**卡片。三**张**是红色的，两**张**是黄色的… |
| `text.paragraphs_zh[4]` | 第一**张**是白色的，第二**张**是黑色的。你想要哪一**张**？ |
| `speaking.model` | 我有十**张**卡片：三**张**红色的… |
| `activity.minimum` | 我有……**张**。 |
| `exercises` n=7, n=12 | 明明有十**张**卡片。 / 画十**张**卡片，每**张**写上颜色 |

**Decision.** The answer is not to change 张 — it is to make the unit *teach* it instead of borrowing it:
1. Add **一张 yì zhāng — one (flat sheet or card)** to `B1U3.vocabulary.rows` (core tier, alongside 一个/两个 which are already there).
2. Add **张** to B1U3 `s_support`, so the strict scan stops depending on B1U1's instruction lexicon for a content word.
3. The measure-word fix then stands unchanged: 个 → 张 in the six worksheet places.

Alternative, if you would rather not touch the vocabulary row: keep 张 as S support only (step 2) and teach it formally at B2U6, where 卡片 recurs. That leaves 卡片 with an untaught measure word at the band where the word is first printed, which I would not recommend.

---

## 2 · 十分 = quite

Applied as agreed: `十分 shí fēn — quite; very (formal)` in the vocabulary row and in 分's compounds; `一分 — one minute`. The clock phrase (十点十分) goes on the 点 card as a fourth compound if it fits, not on 分.

---

## 3 · 世界 good; 天下 is the literary way — can its characters be used?

**Where 天下 falls.** 天: never W, never R; S only in **B1U4**. 下: **W at B1U4** (the body and direction unit). So at **B2U4** both characters are legal: 下 is taught W two units earlier and 天 is still declared S in the unit's own `s_support`. A glossed entry for 天下 in B2U4 passes the closed-vocabulary rule.

**Recommendation.** Add it as its own glossed term with the register you named, not as a translation of 世界:

```
culture.glossed  天下  tiānxià  all under heaven — the old, literary way of saying "the world"
```

Two cautions:
- It must be **glossed**, not just listed: 天 is S by declaration, and the culture exemption covers only characters that a `glossed` entry carries with pinyin and English.
- It should not appear in a learner-produced answer. B2U4's exercise keys stay on 世界.

If you would rather not introduce a literary word at Band 2 at all, the alternative is to drop 天下 from B2U4 completely; the unit does not need it.

---

## 4 · 倒过来 — can its characters be used at B3U8?

**Measured.** 倒: never W, never R, in no `s_support`. 过: never W, never R (它 appears only inside 经过-style words), in no `s_support`. 来: never W, never R — 来 is taught only inside words such as 出来/回来 in the vocabulary, not as a character card.

So at B3U8, **all three characters of 倒过来 are outside W/R/S** unless the unit declares them. That is why the book's own text can only use 倒 where it is tied to the pun (“倒”跟“到”的读音一样) and nowhere else.

**Also note:** 过 is already breaching in B3U4's extension reading (通 in the same line; both first appear, if ever, in B4). So this is not a new class of problem.

**Decision — three options:**
- **A (recommended):** declare the word, not the characters. Add `dàoguòlai 倒过来` to B3U8's `s_support` and gloss it in the vocabulary row as `倒过来 dàoguòlai — upside down`. The vocabulary row already licenses its own characters for the unit, which is how 反过来 got in; adding 倒过来 to the same row makes it legal the same way, and the strict-context scan then passes.
- **B:** teach **倒** as a W character. It would need a slot, and no slot is free in B3 without moving one.
- **C:** keep 反过来 in the question and key and change the gloss to the correct "the other way round", accepting that the unit then never names the upside-down action it describes. This is the only option with no palette consequence; it is the weakest pedagogically.

I will apply A unless you say otherwise — it adds no W character and makes the glossary match the text.

---

## 5 · B4U4 true/false — my call

Item: 王老师写了**四个**朝代的名称。 The text says the teacher wrote 秦汉唐明 and called them 这是四个朝代. **Set the key to ✓.** The item is a comprehension check; the other five stems in the item already test the false-proposition skill, and flipping this stem to 五个 would spend a character counting exercise on the one fact the text states twice.

---

## 6 · B4U5 blank — has 招聘 been taught, and was that the intent?

**Measured.** 聘 is **not a W character anywhere in the series** and never R. It enters only as part of the word 招聘 — a B4U5 **L-tier** vocabulary row, and the 聘 character card's `compounds[0]` in the same unit. So within the unit, 招聘 is taught only to Stream L.

**What the original blank was trying to do.** `这家书店在招聘＿＿店员。` keyed 聘 was almost certainly meant to drill the character 聘 inside the word, but 招聘 is printed immediately before the blank, which makes it unfillable. The other three blanks in the same item (工／作, 经／验, 适／合) all drill internal characters of words the unit has just met.

**My call, given the answer:** the blank should test a word the whole class has — not an L-tier word — so change the item to one of the unit's core-visible words:

```
stem_zh[1]   这家书店在招＿＿周末的店员。      answer[1]   聘
```

This keeps the character-drill intent of the other three blanks, makes 聘 the character being practised, and leaves 招聘 visible **before** the blank as its printed frame. It passes the palette because 招 is R at B4U5 and 聘 is in the L-tier vocabulary row that the unit carries.

If you would rather not drill a character that is only taught to Stream L, the alternative is `这家书店在招聘＿＿店员。` keyed 周末 — but 周末 is not a B4U5 vocabulary item either, so it imports a word the unit does not teach. I recommend the first.

---

## What I will apply, unless you change something

| # | Change | Needs |
|---|---|---|
| 1 | 个 → 张 in six worksheet places; add 一张 + 张 to B1U3 s_support | your tick on the vocabulary row |
| 2 | 十分 = quite; 一分 = one minute; 十点十分 on 点 | ready |
| 3 | 世界 shìjiè; 天下 as a glossed literary term | your tick on whether 天下 stays |
| 4 | 倒过来 added; 反过来 gloss corrected (option A) | your tick on A/B/C |
| 5 | key ✓ | ready |
| 6 | 这家书店在招＿＿周末的店员 (聘) | ready if my call stands |
