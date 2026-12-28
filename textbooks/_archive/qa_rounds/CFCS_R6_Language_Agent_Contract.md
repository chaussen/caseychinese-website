# Language agent contract (Round 6)

**Who this is for.** The agent whose priority is idiomatic, useful Chinese. You may change
wording, sentences, dialogues and readings. You may *not* decide the structure of the four
books. This page lists what must still be true after you edit, and what the structure needs
from your language that only you can supply.

The structure owner repairs mechanical drift afterwards with the commands at the bottom, so
you do not have to hand-maintain pinyin, back matter or counts. Everything you change is
provisional until John signs it (AGENTS.md, rule 3).

## 1. Invariants - do not break these

1. **Characters taught.** Each unit's `characters_core` cards (W) and `recognise_row` (R) come
   from `character_progression_v2.json`. Do not add, remove or move a W/R character. If a
   sentence needs a character that is not yet taught, either keep it and add an `L`-tier
   vocabulary row or a glossed culture entry (AGENTS.md rule 9), or tell the structure owner.
2. **Every core character is met in its own unit's reading.** Each unit's 13/11/9/7 core
   characters must appear in that unit's 课文 or 拓展阅读 (not only in vocabulary rows or
   exercises). Books 1-3 meet this today; Book 4 does not (section 2).
3. **Keep the shape of exercises.** `reorder`: `stem_zh` is a list of word lists, `answer` is
   a list of whole sentences with their own punctuation, and the words must rebuild the answer
   exactly (`r6_structure_check.py` tests this). `true_false`: options 对/不对 in Books 1-2;
   ✓/✗ keys in Books 3-4. `choose` with two blanks per stem keeps answers as pairs.
4. **Do not edit generated blocks** (`front_matter.contents`, `back_matter.*`,
   `unit.s_support`, `review.recycle_words`, `review.recycle_pinyin`, `read_chars`,
   `assumed_prior_recognise`). Change the content; the generator follows.
5. **Do not re-introduce book-order claims** such as "if this is your first book, everything
   this book needs, this book teaches". Books 2-4 reuse earlier characters by design.
6. **Pinyin follows the Chinese.** If you change a Chinese string, change its `pinyin` field
   or leave it and let `pinyin_sync.py --fix` rebuild it. Sandhi (一 and 不) is applied by
   the tool: 一 -> yí before 4th tone, yì before 1st-3rd, neutral `yi` in V一V (说一说),
   `yī` for ordinals and numbers; 不 -> bú before 4th tone, bù elsewhere, neutral `bu` in V不V.
7. **Unit titles** keep `&` (not "and") in English, and 和/与 as in `character_progression_v2.json`.
8. **Series size.** Per-unit budgets (rows, culture terms, `i_can` count, text length) sit in
   a band; see the balance table printed by `r6_structure_check.py --table`. Large swings
   (a 课文 twice as long, a unit with half the vocabulary rows) are structure changes - ask first.

## 2. What the structure needs from your language (exact requirements)

**Book 4 core characters that never appear in the unit's own reading.** Please write them
into the 课文 or 拓展阅读 of that unit, naturally, without turning the text into a word list:

| Unit | Missing core characters |
|---|---|
| B4U1 | 希 望 未 功 |
| B4U2 | 流 音 影 响 迷 众 |
| B4U5 | 习 职 司 |
| B4U6 | 跨 认 识 属 移 民 |
| B4U7 | 表 达 艺 术 情 景 意 段 |
| B4U8 | 顺 其 终 如 |

(Also B2U2: 生 is missing from the reading.) Re-run `python3 r6_structure_check.py --table`
for the live list - it prints a NOTE for every unit that is short.

**Text forms.** The 课文 is prose in all of Books 1, 2 and 4 and dialogue in four units of
Book 3. If you can write the dialogue form idiomatically for some units of Books 1, 2 and 4
(a conversation between 明明 and 小红 is what Book 1-2 students will actually say), the
structure has room for it; it is a language choice, not a structure demand.

**Radical corner.** B2U6 repeats the 亻 radical already taught in B1U1; choose a different
radical or a different family.

**Cast continuity (observation, not a defect).** Book 3's narrators change from unit to unit
(grandparents live in China in U3, U4 and U8's listening passage; a grandmother lives with the
family in U5 and U6). If you want one stable family across the book, say so and the structure
owner will list the touch points.

## 3. After you edit - repair commands (all idempotent)

    cd textbooks
    python3 pinyin_sync.py content_bN.json --fix      # sandhi + rebuild drifted pinyin (needs pypinyin)
    python3 pinyin_gen.py --support content_b1.json content_b2.json content_b3.json content_b4.json
                                                     # readings for newly supported characters
    python3 build_backmatter.py content_bN.json       # run twice; second run changes nothing
    python3 validate_governance.py content_bN.json
    python3 r5_check.py
    python3 r6_structure_check.py --table
    python3 render_r5.py

`pinyin_sync.py` rebuilds a drifted string in the same style as the surrounding book (word
groupings, capitals, quote marks learned from the strings that still align). Read the diff:
it is a repair, not an authority; the reading of a rare word or a new heteronym should be
checked by a person.
