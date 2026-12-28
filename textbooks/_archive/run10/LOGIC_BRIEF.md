# Brief: logic and language read (round 10, Books 2 and 3)
You are the last reader before an outside audit. READ ONLY: change no file in the repository, use no `mcp__` tool, start no agents, install nothing, no git. Your units are the digests `/home/user/work/digest/bNuM.md` (whole unit, pinyin left out; `items[i]` = exercise, its `n` is the number students see).
The books: CFCS Chinese for Melbourne community school. Book 2 is for ages about 9–11, Book 3 for 11–13. `answer_note` is for the teacher and never prints for students; characters not taught print with pinyin, so do not report untaught characters.

Read every line of every unit as a student doing it, then as the teacher marking it. For EVERY exercise work out the answers yourself from the stem, script, passages and 课文 before looking at the key. Report only faults that are real, checked in the text, and worth a change:
1. Key and question do not match: a script, notice or passage lacks a fact the answer needs, or contains another possible answer; numbers, dates, weekdays, times, prices, ages do not add up (work each out); word boxes with more or fewer words than blanks; options that are both right.
2. Things contradicting common sense, the 课文, another unit or real facts (geography, festivals, animals, zodiac years, seasons in both hemispheres, Saturday morning is Chinese school).
3. A pronoun or name pointing at nobody or the wrong person; 他/她 wrong; someone in an answer who is not in the text; items referring to a wrong item number or a deleted detail.
4. Real language faults: wrong word, wrong measure word, broken sentence, a Chinese and an English version that say different things, unnatural translationese in a line children will learn. NOT style preferences.
5. Instructions a child cannot follow; prompt_zh and prompt_en asking for different things; a count (写两句／一句) that does not match the task.
6. Word notes (etymology): a wrong stroke name, a wrong radical, the traditional form printed with a simplified part (讠 for 言, 纟 for 糸, 钅 for 金).

Write your findings to `/home/user/work/read_<first unit>.json`: a JSON list of {"unit":"B2U1","path":"exercises.items[4].answer[1]","severity":"P0|P1|P2","quote":"exact current text (whole string)","fault":"one sentence","new":"the whole replacement string", "also":[{"path":..,"quote":..,"new":..}]} where `also` holds the other strings that must change with it (English, notes, answers, script). `quote` must be copied exactly from the digest. Use characters the unit already uses if you can; book 2 may not use 吗 before it is taught there, and keep the 课文 length. If a pinyin field exists it is regenerated; do not give it.
Final message: the number of findings by severity and one line each for P0 and P1. If a unit is clean, say so. Do not pad.
