# CFCS ladder upgrade: final read

Date: 2026-12-19. All four books are complete, on `main`, pushed. One thing is left for you: read and sign. Everything in it is decided, and nothing waits on an answer from you.

## 1. Status

| | B1 (F–2) | B2 (3–5) | B3 (6–8) | B4 (9–10) |
|---|---|---|---|---|
| Language verdict | PASS | PASS | PASS | PASS |
| Structure verdict | PASS | PASS | PASS | PASS |
| Verdicts on the same hash | yes | yes | yes | yes |
| `publishable` in the gate | true | true | true | **false**, see 4 |

The language agent reviewed all 246 changed strings, passed the lot with 15 field patches, then confirmed the patched hashes of B1, B3 and B4 after they were applied verbatim. B2 needed no patch. Gate: `CFCS_R6_Gate_Status.json`.

Checks at the end: `validate_governance.py` 0 errors, 0 warnings on all four; `r5_check.py` 0 failures; `r6_structure_check.py` with pypinyin: no notes or fails; `pinyin_sync.py` 0 drift on all four; `build_backmatter.py` idempotent; `cfcs_ladder_check.py` 0 FAIL (24 before). Reader regenerated.

## 2. Before and after (`cfcs_ladder_check.py`, counts only)

| Measure | B1 | B2 | B3 | B4 |
|---|---|---|---|---|
| Items per unit | 18 → 18 | 12 → 15 | 12 → 15 | 12 → 16 |
| Open share | 33% → 33% | 17% → 33% | 17% → 33% | 25% → 44% |
| Texts that are two-way dialogues | 0 → 2 of 8 | 0 → 2 of 8 | 4 → 4 of 8 | 0 → 2 of 8 |
| Largest text type | 100% prose → 3 of 8 | 100% → 4 of 8 | 4 of 8 | 100% → 2 of 8 |
| Authentic types | | | | article, letter, essay, speech |
| Sentence ramp (U6–8 minus U1–3) | +1.8 | +1.4 | +3.2 | −1.8 → +2.9 |
| Culture comparison | 6 → 8 of 8 | 5 → 8 | 5 → 8 | 6 → 8 |
| Exercises on a pattern no text models | 0 | 3 → 0 | 0 | 4 → 0 |

Full table: `_run/before_after.md`. B4 is now a Years 9–10 book on the language agent's reading too: a letter that argues in three points, an essay with 华人/华侨/华裔, a speech that opens on a real event and returns to it.

## 3. What changed (your rulings J1–J8 followed)

- **Amounts (J3):** 80 open items added (B2 +3, B3 +3, B4 +4 per unit); the original items are unchanged.
- **Interaction texts:** B1U1, B1U6, B2U6, B2U8, B4U1, B4U3 turned from monologue into dialogue, reusing their sentences.
- **B4 text types:** U2 article, U5 letter, U6 essay, U8 speech.
- **Grandparents canon:** in Australia in B1, moved back to China (B3U3), visit in B3U8 and B4U8. Oracle D5 reserves this to you, so it is one decision to sign.
- **B1U7:** classroom layout made consistent.
- **Culture:** five comparison sentences added, with glossed rows.
- **Vocabulary:** one L-tier row, B4U2 虽然 (AGENTS.md rule 9). Words the rewrites pushed out of B4U2, U5, U8 were put back.
- **Fields:** `text_type` and `setting` on all 32 texts (schema v2.2).
- **Rules:** P1–P8 applied under your delegation (Oracle D11–D13, Workflow amounts, schema v2.2, `--ladder` flag, gate cleanup). The ledger was not touched.

Every decision with the alternative and the cost to reverse: `_run/DECISION_LOG.md` (D1–D26). Every changed string with before and after: `_run/changed_strings.jsonl`.

## 4. What your signature does

1. Signs the 246 changed strings and the rule changes P1–P8 as authority.
2. Lifts B4's retained-draft status (LEDGER-0320). That is why its gate entry shows `publishable: false` while both verdicts match. I can't write the ledger. Once you sign, B4 can be set to true.
3. Settles the grandparents canon (D8).

## 5. Known limits, none blocking

- **Open-answer convention differs by band:** B4's 16 writing items carry a marker with no model paragraph, while B2 and B3 open items carry samples. I recommend B4's policy for senior years (D25). No exercise content was reopened (J3).
- **B4 sentence lengths are uneven** (B4U2 and U5 have long list sentences). Not a rule breach.
- **B1 and B3 vocabulary-in-text coverage** is unchanged from baseline.
- **Not done:** a full grammar inventory by reading every item (the 15-pattern registry was checked), and a blind review by a third reader.
- **Ladder checker:** counts only. It judges nothing, and its thresholds are the ladder's proposals.

## 6. To reverse anything

Restore the field from `_run/baseline/content_bN.json` (or `git revert`), then run `build_backmatter.py` twice, `validate_governance.py` and `r5_check.py`.
