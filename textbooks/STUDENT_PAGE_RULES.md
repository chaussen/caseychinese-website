# Student page rules (digest)

One page of John's standing rules for student books. The full wording is in `CFCS_John_Observations.md`; if this digest and that log differ, the log wins. O-numbers are rows there.

## Words on the page
- No instructions on how to use or teach the 课文 and 词汇 parts (O59). Optional solving hints inside exercises are fine (O68).
- No 生词可写拼音 or 喜欢可写拼音 (O70, O76).
- No 听说 / 读写 label on body exercises; each stem starts with a fixed verb (O71). Already clear prompts such as 看拼音，写汉字 need no second verb (O73). 带回家 keeps its two columns.
- Write 会认 or 必认, not 不用写. Required work carries no label (O53).
- No VCAA codes or curriculum explanation (O19). No fixed year level, term or week (O51).

## Layout
- The title band has the lesson badge and the Chinese and English titles only, no character strip (O54, O67).
- Core characters get the room; optional ones are compact (O53). No 拓展 frame around characters everyone must recognise (O62).
- Rainbow strokes stay in the lesson; 会认字 carry no stroke numbers; 必写字 keep the full card (O62).
- Patterns and 词语 come after the text, with a faithful, darker pale-grey English note (O89; mock-up not yet approved).
- Listening scripts live in the JSON and are never printed (O88).
- A heading or sub-heading never ends a page. An activity's check line moves only together with its last step.
- An exercise or box under half a page is never split.
- Cards to be numbered under a picture strip stand one under each panel (manifest `panels`), in the order of the pictures shown.
- The page prints `images_print/`. After changing a picture run `design/soften_images.py --book N`; `design/print_copy_check.py` fails if a copy is old.
- A picture shows who the text says does the action.

## Content
- Don't lower the coverage ceiling; light rolling review every 2 to 3 units (O57).
- A lone teacher must be able to set each task in one sentence, and students don't flip back to do it (O52, O57).
- When unsure whether to add or cut an exercise, add it. This does not apply to labels and headings (O83, O84).

## Exercises, Book 1 (John's sign-off, 1 Jan 2027)
`exercise_page_check.py` and `design/page_turn_check.py` enforce these.
- Plain kit: nothing beyond the book and a pencil. No held-up cards, made name cards, crayons or red paper. The word 卡片 is fine when the card is printed.
- In listening tasks colour words are circled, never written or coloured in.
- An item that needs another item is seen beside it: same page or facing page. The child's own drawing or table is no exception. It names the item (第N题) and carries `follows`.
- Sentence lines with different patterns each have their own model beside them. Lines of one pattern say `one_pattern`.
- Chinese and English name the same objects.
- Numbered steps (`steps_zh`) only for turns or roles, or a short checklist of separate actions (John, 2 Jan 2027). A setup sentence is not a step: write one line above the models, and send no child back to another page. Mark an extra step as optional in its own words (还可以……). Split into two numbers only when one task crosses two skill modes or two classroom formations.
- A sub-item keeps its question with its ticks, options and first row of squares, and no single sub-item is left alone on the next page.
- 看笔顺 always prints the strokes of every character traced (`stroke_ref`); "count its strokes" has a box for the number.
- Options stand in the order the instruction says them (四，还是十？ 张、个，还是口？), and the English lists them in that order. Meanings said to follow the pictures do (`order`). A question quoted in the English is asked in the Chinese too.
- Read polyphones by their sense in the line: 只 the measure word is zhī.
- Tracing is worded "Follow the stroke order". One of a pair takes 只 (两只耳朵), not 个.
- After any renumbering, 第N题, "item N", `follows`, picture anchors and the VCAA exercise map move with the items. Then check every line of `exercise_ref_stamps.json` by eye and rewrite it with `exercise_page_check.py --stamp`.
