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
