# Language agent: review of run 2 (2026-12-19)

Pull `main`. Read `AGENTS.md` and `archive/qa_rounds/CFCS_R6_Language_Agent_Contract.md`; both still apply.

## What to review

`_run2/language_review_strings.jsonl` lists every Chinese and pinyin field that run 2 changed, with `locator`, `before`, `after` and `kind`:

- `new or reworded Chinese`: review in full.
- `deletion, merge or label only` and `instruction`: confirm or correct.

Read each string in its unit in `content_b1.json` … `content_b4.json`, not on its own. Judge it by your own standards. Anything else you notice in those units may be reported too.

## What to return

1. Field patches: unit, block, current text, wanted text, one-line reason.
2. Per book: verdict (`PASS`, `PASS_WITH_WAIVERS` or `BLOCK`) with open A, B and C counts, as in `archive/qa_rounds/CFCS_R6_Joint_Gate_Proposal.md` §3–5, on the `content_sha256` in `archive/qa_rounds/CFCS_R6_Gate_Status.json`.

Do not edit the ledger, the gate file or generated blocks.

---

## Mandatory Naturalness & Idiomaticity Rules (Post-UAT)

Added 2026-12-26 from `04_REVIEWER_RULES_VCAA_AND_QA_SPECS.md`. These rules supersede any looser guidance on conjunctions, commas or register.

### 1.1 Anti-Calque Rule for `也` Overuse & Wrong `也` Logic

- **Hard Rule L1 (`很多.*，也很多` banned):** Never translate English *"many are X, and also many are Y"* as `很多……，也很多……`. Replace with `不少……，也有不少……`, `很多……，还有……`, or a single clause with `、` / `还有`.
  - Verified violations: `B1 U6/U7/U8 extension[11].radical_corner.explain_zh`, `B2 U1 extension[11].radical_corner.explain_zh` — `很多……，也很多……` → `很多……，也有不少……` / `很多……，也有很多……`.
- **Hard Rule L2 (No English-glue `也` in parallel predicates):** In short narrative sentences, culture notes and instructions, prefer juxtaposition (`、` or natural pause) over repetitive `，也`.
  - Example: `我们看书，也写字。` → `我们看书、写字。`
  - Example: `同学们自己写，自己画，也在上面写自己的名字。` → `同学们自己写、自己画，还在上面写自己的名字。`
  - **Threshold:** Any single Chinese string (`*_zh` / `*.zh`) with `len < 40` and `count("，也") >= 1` is **WARN**; any string with `count("，也") >= 2` is **FAIL** unless it is an explicit taught grammar pattern (`不X，也不Y`, `会X，也会Y`, `有X，也有Y` inside `text` / `i_can` / `characters_core`).

### 1.2 Topic–Comment Commas & Natural Oral Chinese

- **Hard Rule L3 (No unnecessary comma after short topic starter):** Chinese oral prose uses topic–comment syntax directly without a comma when the topic is 1–4 characters and clearly separated from the predicate.
  - Banned pattern: `年夜饭，一家人一起吃。` → `年夜饭一家人一起吃。`
  - Banned pattern: `字，写在田字格里。` → `字写在田字格里。`
  - Prefer topic-fronting in dialogues where natural: `你的中文书在我这里。我给你。` → `你的中文书在我书包里，我给你。` / `书我给你。`
- **Hard Rule L4 (No redundant logic in dialogue):** Check consecutive lines for overlap (`在我的书包里面` + `你的中文书在我这里`). State location once.

### 1.3 Asymmetrical & Unpaired Phrases

- **Hard Rule L5 (Prosodic pairing for parallel modifiers/lists):** In descriptive clauses, keep parallel adjectival/verb phrases matched in syllable count (2+2 or 1+1, never 2+1).
  - Example: `外面有烟花，火红的、黄的` → `外面有烟花，红的、黄的` (1+1) **or** `火红的、金黄的` (2+2).
  - Example: keep line lengths matched across rhyming couplets (`天天长大不用愁`).
  - Example: `从前没有钟，人看太阳` → `从前没有钟，人们靠太阳看时间。`

### 1.4 Foreign Loanword & Stray Latin Check

- **Hard Rule L6 (Zero stray foreign words / unapproved Latin in Chinese fields):**
  - Remove `Ciao` everywhere; use `hello` (or `你好` in Chinese context).
  - In `*_zh` / `*.zh` fields, Latin text is allowed **only** for: (a) explicit English proper nouns/examples clearly contrasted with Chinese in `culture` (e.g., `Mr Smith`, `the fifth of May` — ideally wrapped in quotes or moved into `body_en` where possible), and (b) approved acronyms (`VCAA`, `CFCS`, `PDF`).
  - Audit hits to verify: `Smith, Wang` (`B1 U1 culture`), `brother, sister` (`B1 U2 culture`), `the fifth of May` (`B2 U1 culture`).

### 1.5 Age-Appropriate Register & Non-Core Content Priority

- **Hard Rule L7 (Naturalness hierarchy):**
  1. Core `text` / `characters_core`: naturalness may bend *slightly* only to recycle taught target vocabulary/grammar — never to the point of awkward translationese.
  2. Outside core (`culture`, `radical_corner`, `exercises` prompts, `activity`, `take_home`): **idiomatic, age-appropriate modern Chinese is strictly mandatory.**
- **Hard Rule L8 (No unnatural literal prompts):**
  - Avoid `字和它从前的样子` → use `看看这些字以前是什么样子的，连一连` (only if matching is actually present).
  - Avoid `把人和他们的动物连起来` → use `根据课文，连一连每个人喜欢什么动物` (or rewrite as Q&A if there is no matching line UI).
  - Avoid `给你` as an answer to `你有没有妹妹？` → use `这是妹妹。`
