# CFCS run 2: the pedagogy reviewer — final read

Date: 2026-12-19. Branch `claude/project-thread-mygvaq`, not yet merged into `main`. Everything is unsigned. No book is publishable until the language agent confirms the new text and an independent reader confirms the pedagogy verdict.

## 1. What you asked for, and where it is

| You asked | Where it is |
|---|---|
| A new reviewer for content like the B1U1 text | `CFCS_Pedagogy_Reviewer.md` (role, checks, severity), `pedagogy_check.py` (locates, never judges), third gate side in `CFCS_R6_Joint_Gate_Proposal.md` §9 |
| Text forms in VCAA | Reviewer §3: text types per band, each tied to the VCAA F–10 wording (for example VC2LC2E03 "single-idea phrases" for Book 1) |
| "How can lesson 1 have revision content?" | Oracle D14. The B1U1 复习 block is gone. `r5_check.py` and `validate_governance.py` now fail any review in B1U1, and any review of a unit's own characters, recognise row included |
| Run every test and apply fixes | Section 3 |

## 2. Lesson 1 now

The unit opens with 问好歌. The 课文 is one meeting:

> 王老师：你们好！我是中文老师。
> 明明：老师好！我叫明明。我是学生。
> 王老师：明明，你好！你是不是中国人？
> 明明：我不是中国人，我是澳大利亚人。我学中文。
> 王老师：这是谁？
> 明明：这是小红。她也是学生，她是我同学。
> 小红：老师好！我叫小红。我是中国人，我也学中文。
> 明明：老师，您叫什么名字？
> 王老师：我姓王，你们叫我王老师。
> 小红：王老师好！
> 王老师：明明、小红，我们下次再见！
> 明明：王老师再见！小红，再见！
> 小红：明明，再见！

Setting: 在学校里，明明和小红见到王老师。 Gone: 你会说什么中文, 下课了, 请你也说一说, the two-turn monologue.

## 3. Checks, end of run (all four books)

| Check | Result |
|---|---|
| `validate_governance.py` | 0 errors, 0 warnings, each book |
| `r5_check.py` (now with D14) | 0 failures |
| `r6_structure_check.py` (pypinyin) | 0 failures, 0 notes |
| `pinyin_sync.py`, report only | 0 sandhi, 0 drift, each book |
| `cfcs_ladder_check.py` | 0 FAIL |
| `pedagogy_check.py` | 0 unwaived locations (45 located at the start; 10 judged not defects) |
| `build_backmatter.py`, `render_r5.py` student and teacher | idempotent |
| Not run here | `idiom_gate.py` (its database is not in the repo), `audit.py` (needs jieba and a reference file). Legacy `validate.py` unchanged at 195 errors |

## 4. What changed

132 field changes (`_run2/changed_strings.jsonl`), 51 with new Chinese.

- **Book 1:** all 8 texts. U1 rewritten; U2, U4, U5 are now labelled talks to the class (`presentation`); U3, U7, U8 no longer greet or question the reader; U6 ends inside the meal; U7 打开书 without 把; U8 diary no longer opens 你好！我叫明明. Four 拓展阅读 lose a closing question to the reader. The 写一写 item in every unit asks for whole sentences (your audit item 6). Two copy tasks quoted lines not in their 课文; fixed.
- **Book 2:** U1 and U3 labelled talks; U2, U4, U5 lose the closing question; U6 and U8 no longer have one person speaking twice in a row or narration presented as speech.
- **Books 3 and 4:** B3U1 拓展阅读 loses a closing question; B4U1 and B4U3 merge same-speaker turns; B4U1 拓展阅读 loses a closing question. No new Chinese.
- **Rules:** listed as Q1–Q8 in `CFCS_R5_DECISIONS_OPEN.md`. The 19 Dec decision D26 (characters hand the reader a prompt) is reversed.
- **Your observations:** `CFCS_John_Observations.md` logs O1–O4 and your ten manual-audit notes. One remains open: M10 (vocabulary-in-text coverage, structure lane).

## 5. What your signature does, and what is still needed first

Still needed, before signing:

1. **Language agent:** review the changed strings (`CFCS_Language_Agent_Brief_Run2.md`, list in `_run2/language_review_strings.jsonl`) and confirm B3 and B4 by delta. Its verdict outranks this run on wording.
2. **An independent pedagogy read:** this run wrote and reviewed in one session, so its pedagogy verdict is a self-review (`independent: false`). Any second reader that did not write the change, run by `CFCS_Pedagogy_Reviewer.md`, can confirm it.

Your signature then:

1. Signs the rule changes Q1–Q8 and the content changes.
2. Rules on LEDGER-0204 and LEDGER-0206, which still say B1U1's old review and text were "confirmed as it stands".
3. Lets the branch merge into `main`.

## 6. Decisions taken for you

22 entries with the alternative and the cost to reverse: `_run2/DECISION_LOG.md`. The ones you are most likely to want to see: E1 (remove, not relabel, the Lesson 1 review), E8 (`presentation` as a text type), E10 (Book 1 grammar order: 了, 会, 想 from U3; 能 from U4; 最 from U6), E11 (把 from Book 3, 拓展阅读 from Book 2).

## 7. To reverse anything

Restore the field from `_run2/baseline/content_bN.json`, or `git revert` the run's commit, then `build_backmatter.py` twice, `validate_governance.py`, `r5_check.py`, `pedagogy_check.py`.

## 8. Run 2b — to publishable (19 Dec, after the language review)

**Gate now:** B1, B2 and B3 are publishable: language, structure and pedagogy all pass on the same hash (`CFCS_R6_Gate_Status.json`). B4 passes all three and stays a retained draft only because of LEDGER-0320.

**What happened:** two independent pedagogy reads and three language checks, all on Opus (your 19 Dec word), none by the session that wrote the changes. Every A, B, P-A and P-B finding was applied. Biggest finds: review tasks in Books 3 and 4 pointed at the current unit (fixed in 18 units, with two new checks so it cannot come back); seven 头 readings printed as tou; a B4U8 true/false key that marked correct answers wrong; 24 take-home tasks asking for a recording that does not exist (your M8). M10 is closed by a rule: every must-know word is read or practised in its unit (43 added to matching exercises).

**Open for the next revision (advisory, none blocks):** listed in `_run2/DECISION_LOG.md` E30.

**Only you can:** sign the content and rules (runs 2 and 2b, P1–P3, M11), rule on LEDGER-0204 and LEDGER-0206 (they still "confirm" B1U1's old review and text), and lift LEDGER-0320 if Book 4 should ship.
