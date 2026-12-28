# Brief: unit author, round 10

You are rewriting units of a four-book Chinese textbook series (Casey Foundation Chinese School, Melbourne, a Saturday community language school). Book 1 = Prep to Year 2 (启蒙), Book 2 = Years 3–4 (初级), Book 3 = Years 5–6+ (中级), Book 4 = Years 9–10 (高级, towards VCE). The owner, John, is a senior VCE Chinese teacher; he will read this closely.

**The fault you cure.** Characters stayed "supported" (printed with pinyin) for ever and were never taught. A schedule is now frozen: every unit has its recognise characters (read, not write). Your job is to make each of them really taught in your unit: met in natural sentences, given a word, used in exercises.

## Work order for each unit
Read `/home/user/work/digest/bNuM.md` in full (one file a unit; it has everything: the unit's content without most pinyin, the frozen recognise characters with what is missing for each, untaught characters in use, curriculum codes). `/home/user/caseychinese-website/textbooks/` is READ ONLY for you. You write only `/home/user/work/patches/bNuM.json` (and scratch files named after your unit in `/home/user/work/scratch/`). Then run
`/home/user/venv-py/bin/python /home/user/work/patch_tool.py try /home/user/work/patches/bNuM.json`
which applies your patch to a temporary copy, rebuilds pinyin and generated blocks, runs every check for your unit, and leaves the result in `/home/user/work/tried_bNuM.json`. Repeat until your unit has no failure (see Done). Do not call any `mcp__hearthbot__` tool, start no other agents, install nothing, do not touch git.

## What every unit needs
1. **Each recognise character** (all of the row, new, moved and kept):
   - in at least one natural sentence of the unit (课文, 拓展阅读, culture, key sentence, example sentence, speaking model); new ones in the 课文 or 拓展阅读 wherever it reads naturally;
   - a word row in this unit's vocabulary (`P6`). A word may be taught only once in a book, so if the obvious word is in an earlier unit choose another useful word. Rows must be real words a student will use, right for the age. A single character is fine only if it stands alone in speech (两, 都, 呢);
   - used in at least one exercise's content (not only in the instruction), and met at least twice outside the lists. Where the table shows a character only once or twice in passing, give it real work.
2. **New exercise items.** Book 1: 4 more a unit (18 → 22). Book 2: 2 (18 → 20). Book 3: 3 (18 → 21). Book 4: 2 (16 → 18; a unit that has 17 also gets 2). Go higher if a unit needs it, never lower. They practise reading the unit's recognise characters. Rules:
   - Real tasks for this unit's topic, all different from each other and from the unit's other items. **No template**: the four Book 1 items must not be the same four in every unit, and you are told below which kinds to lean to. Never "copy the character five times", never a bare list to read.
   - Good shapes: sort words into groups by meaning; which sentence matches the situation; find the odd one out and say why; read a short sign, menu, label, message, timetable and act on it; choose between look-alike characters in a sentence (太/大, 鸟/马 …); a riddle to read; put a short story's lines in order; swap one word and see what changes; listen and point to the written word; partner reads one of two cards and you do it; read a line and draw; correct the wrong word in a caption.
   - Share of open items (ask_answer, speak, write_sentence, write_paragraph, draw_label): Book 1 two of the four, Books 2, 3 and 4 one. About half of the new items 听说. The rest 读写.
   - Put each item where it helps the climb of the unit (recognition before the free speaking and writing at the end), not all at the end and not all together.
   - **No giveaway:** untaught characters print with their pinyin (Books 1–2 always; Books 3–4 at first use and in answers). So an item that asks for a character's reading, or matches characters to pinyin, may use only taught characters. Fix existing items with that fault too. Likewise an exercise must not require reading an untaught character unaided.
   - Between them the new items must use every new recognise character of the unit.
   - Do not touch what a picture is tied to in Book 1: an item that the digest shows with a picture (`exercises item N` pictures are listed in `/home/user/work/b1_pictures.md`) keeps its options, count and answer. New items must work without a picture (words, tables, student drawing). If a picture is truly unavoidable, say so in `notes`; better, do without.
3. **Texts.** Change the 课文 / 拓展阅读 only where a character needs it, by targeted rewriting that leaves a better text, not by bolting on a sentence. Keep the story, form, speakers, facts, and every question that depends on them; if you change a fact, change its questions, exercises, speaking model and take-home too. Length windows (characters): 课文 B1 120–176, B2 180–264, B3 280–385, B4 400–550; 拓展阅读 B1 60–88, B2 120–176, B3 200–286, B4 300–418. Each unit's write cards already in the reading must stay there.
4. **Vocabulary follows content** (John's rule): never swap a right word for a wrong or thinner one to fit a list. A useful untaught word gets an `L` row with pinyin and English.
5. **Untaught characters**: do not add new ones needlessly. Any character not taught and not yet approved shows as `P4`. If it is really needed, approve it in the patch with a reason; if it is rare, reword. If `P2` appears for a character because of your text, reword.
6. **References.** 第N题 must mean "item N of this unit". Where an answer note or prompt uses 第N题 for a question inside its own item, change it to 第N小题 (list such strings yourself: read all the notes). In English, "item N" is an item, "question N"/"Q N" a sub-question. Always write item numbers in the ORIGINAL numbering; the tool renumbers everything (Chinese, pinyin, English, `follows`, take-home). To refer to one of your new items use its id: 第{a}题, dì-{a} tí, item {a}, and `"follows": "a"`.
7. **i_can**: one statement in the unit must say what the child can now read (concrete, e.g. 我认得教室里的牌子：前门、后门、黑板。). Reword an existing one or add one; no metalanguage such as 象形. **take_home**: one read_write day (not day 5, keep the stage order) should have the child find and read recognise words (code `HF`), if none does.
8. Student pages carry no curriculum wording or codes. Keep the 华侨/华裔 wording and the Acknowledgement names (Wurundjeri Woi-wurrung, Bunurong, Kulin …) exactly. Facts must be right.
9. Radicals: in Chinese text and pinyin name a character part by its name, not by the bare glyph read as a word: 哪些字有“亻”（单人旁）. In pinyin write dānrénpáng, not "rén".

## Chinese quality
Write what a Chinese primary or secondary school teacher would write: short, idiomatic, warm, no translationese, no slogans, no stuffing. A forced sentence is worse than a missing character: if a character will not go in naturally, change the scene a little until it does, or tell the lead in `notes`. Punctuation Chinese. Sentence length grows with the book. Use grammar the book has reached (`textbooks/grammar_sequence.json`): an exercise must not use a pattern before some 课文 has it. 小红 is a girl, 明明 a boy; keep each unit's ages and family facts.
Pinyin: GB/T 16159 word grouping, 一/不 sandhi written (yí gè, yì tiān, bú shì), 谁 shéi, neutral tones as 《现代汉语词典》; capitals for names and 除夕 Chūxī→Chúxī, 春节 Chūnjié. Give pinyin for every Chinese string you write in Books 1–2 in the parallel field (`pinyin`, `line_pinyin`, `paragraphs_pinyin[i]`, `prompt_pinyin`, `stem_pinyin`, `options_pinyin`, `questions_pinyin`), and in Books 3–4 wherever the neighbouring strings have it. The tool repairs strings you did not pair, but check what it wrote (`tried_*.json`).

## Item fields
Copy the shape of neighbouring items (read the digest). `kind` one of listen_point (Book 1–2 only), listen_answer, match, fill_blank, choose, reorder, true_false, read_answer, ask_answer, write_sentence, write_paragraph, translate, draw_label, find_radical (Books 1–3), speak. Every item: kind, label_zh, prompt_zh, prompt_pinyin (Books 1–2; Books 3–4 if neighbours have it), prompt_en, its payload, `answer` (sample answers for open items), `answer_note` {zh,en} for the teacher, `stream` ("core"), `purpose`, `skill`, `response_ui` ("none"|"blank"|"trace"|"grid"). Purposes and skill: RL UL SI SP = 听说; ME = 听说 or 读写; RM RC FC FW FG WC WP UT UR MZ WS WT DL = 读写 (meanings: `textbooks/CFCS_Exercise_Design_Reviewer.md` §4). fill_blank: one ＿＿ per answer. listen_* need `script_zh`. reorder: `stem_zh` a list of word lists, answers whole sentences. true_false in Books 1–2 options ["对","不对"], in Books 3–4 answers ✓/✗. If a stem only needs a blank filled the prompt says 填一填/补完整, never 写一句. `follows` may point at most 2 items back, and the prompt must name 第N题. A listening item says who reads (听老师读).

## Patch file
```json
{"unit":"B1U3",
 "set":[{"path":"text.paragraphs_zh[2]","old":"exact current text","new":"new text"},
        {"path":"vocabulary.rows[12].tier","old":"L","new":"core"},
        {"path":"exercises.items[4].options[1]","old":"…","new":"…"}],
 "add_rows":[{"word":"数字","pinyin":"shùzì","meaning_en":"number","tier":"core"}],
 "must_know":["…full list, only if you change it (keep its length)…"],
 "add_items":[{"after":5,"id":"a","item":{…},"map":{"codes":["VC2LC2C03"],"builds_on":"this unit item 4 (…)"}}],
 "approve_support":[{"character":"碟","reason":"…"}],
 "notes":["decisions the lead and John should know, one line each"]}
```
Paths start with the block type (text, culture, extension, vocabulary, exercises, activity, speaking, i_can, take_home, review, characters_core) or a unit field (core_sentences[1].zh, title_en), with ORIGINAL indices; `items[i]` is the digest's index (item n is items[n-1]). `new` may be any JSON (a whole object or list). To append to a list, `set` the whole list. `after` is an item number n (0 = first). `map.codes` must come from the unit's curriculum codes in the digest. `s_support`, `recognise_row`, `recognise_cards`, `recycle_words`, `read_chars` are generated: never patch them. The `old` text must match exactly; copy it from the content JSON when it contains quotes.

## Done
- `try` shows for your units: 0 promotion_check lines (P2, P3, P4, P5–P12), 0 validate_governance ERROR, 0 exercise_check FAIL and every ADV either removed or answered in `notes` with its key, 0 r5_check, 0 vcaa_check, 0 PATCH ERROR; pinyin drift only where you expected it.
- You then read the whole tried unit once from top to bottom as a teacher and as a child, and fixed what jars: unnatural lines, two items that feel the same, an item that cannot be answered from what is printed, English that does not match.

Your final message to the lead (short): per unit, texts changed, words added, new items in one line each, characters or items that did not work out, decisions, any picture need, faults you saw elsewhere. State nothing you did not check.
