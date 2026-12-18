# Before and after, against ladder v1 (counts only)

Baseline = `main` at `d9d9244` as it stood when the run began. After = working tree now (uncommitted). Source: `cfcs_ladder_check.py`.

| check | before | after |
|---|---|---|
| B1 items per unit = 18 | PASS — per unit: 18,18,18,18,18,18,18,18 | PASS — per unit: 18,18,18,18,18,18,18,18 |
| B1 open share ≥ 33% | PASS — 33% (48 of 144) | PASS — 33% (48 of 144) |
| B1 interaction share ≥ 25% | FAIL — 0% dialogue texts | PASS — 25% dialogue texts |
| B1 largest text_type ≤ 50% (no text_type field; `form` used) | FAIL — prose 100% | n/a (check added after baseline) |
| B1 sentence ramp (U6–8 minus U1–3) ≥ 1.0 | PASS — +2.1 | PASS — +1.9 |
| B1 culture block marks a comparison (count) 8 of 8 | FAIL — 6 of 8 | PASS — 8 of 8 |
| B1 prose texts carry `setting` (proposed R3) | FAIL — missing in units [1, 2, 3, 4, 5, 6, 7, 8] | PASS — all present |
| B2 items per unit = 15 | FAIL — per unit: 12,12,12,12,12,12,12,12 | PASS — per unit: 15,15,15,15,15,15,15,15 |
| B2 open share ≥ 33% | FAIL — 17% (16 of 96) | PASS — 33% (40 of 120) |
| B2 interaction share ≥ 25% | FAIL — 0% dialogue texts | PASS — 25% dialogue texts |
| B2 largest text_type ≤ 50% (no text_type field; `form` used) | FAIL — prose 100% | n/a (check added after baseline) |
| B2 sentence ramp (U6–8 minus U1–3) ≥ 1.0 | PASS — +1.4 | FAIL — +0.3 |
| B2 culture block marks a comparison (count) 8 of 8 | FAIL — 5 of 8 | PASS — 8 of 8 |
| B2 prose texts carry `setting` (proposed R3) | FAIL — missing in units [1, 2, 3, 4, 5, 6, 7, 8] | PASS — all present |
| B3 items per unit = 15 | FAIL — per unit: 12,12,12,12,12,12,12,12 | PASS — per unit: 15,15,15,15,15,15,15,15 |
| B3 open share ≥ 33% | FAIL — 17% (16 of 96) | PASS — 33% (40 of 120) |
| B3 interaction share ≥ 50% | PASS — 50% dialogue texts | PASS — 50% dialogue texts |
| B3 largest text_type ≤ 50% (no text_type field; `form` used) | PASS — prose 50% | n/a (check added after baseline) |
| B3 sentence ramp (U6–8 minus U1–3) ≥ 1.0 | PASS — +3.0 | PASS — +3.2 |
| B3 culture block marks a comparison (count) 8 of 8 | FAIL — 5 of 8 | PASS — 8 of 8 |
| B3 prose texts carry `setting` (proposed R3) | FAIL — missing in units [3, 6, 7, 8] | PASS — all present |
| B4 items per unit = 16 | FAIL — per unit: 12,12,12,12,12,12,12,12 | PASS — per unit: 16,16,16,16,16,16,16,16 |
| B4 open share ≥ 44% | FAIL — 25% (24 of 96) | PASS — 44% (56 of 128) |
| B4 interaction share ≥ 25% | FAIL — 0% dialogue texts | PASS — 25% dialogue texts |
| B4 largest text_type ≤ 50% (no text_type field; `form` used) | FAIL — prose 100% | n/a (check added after baseline) |
| B4 sentence ramp (U6–8 minus U1–3) ≥ 1.0 | FAIL — -1.8 | PASS — +2.9 |
| B4 culture block marks a comparison (count) 8 of 8 | FAIL — 6 of 8 | PASS — 8 of 8 |
| B4 prose texts carry `setting` (proposed R3) | FAIL — missing in units [1, 2, 3, 4, 5, 6, 7, 8] | PASS — all present |
| B1U8 to B2U1 mean sentence drop ≤ 1.0 | PASS — 9.2 → 11.5 | PASS — 9.2 → 11.5 |
| B2U8 to B3U1 mean sentence drop ≤ 1.0 | FAIL — 12.1 → 10.7 | PASS — 11.5 → 10.7 |
| B3U8 to B4U1 mean sentence drop ≤ 1.0 | PASS — 15.0 → 17.2 | PASS — 15.4 → 14.7 |
| open share non-decreasing B1→B4 | FAIL — 33% → 17% → 17% → 25% | PASS — 33% → 33% → 33% → 44% |
| exercises rely only on patterns an earlier or same-unit 课文 contains | FAIL — 10 item(s): B1U4 item 12: 把; B2U2 item 1: 一边…一边; B2U3 item 10: 因为…所以; B2U3 item 10: 但是; B2 | PASS — 0 item(s) |
| B1 largest text_type ≤ 50% | n/a (check added after baseline) | PASS — {'dialogue': 2, 'description': 3, 'narrative': 2, 'diary': 1} |
| B2 largest text_type ≤ 50% | n/a (check added after baseline) | PASS — {'narrative': 2, 'description': 4, 'dialogue': 2} |
| B3 largest text_type ≤ 50% | n/a (check added after baseline) | PASS — {'dialogue': 4, 'narrative': 1, 'essay': 1, 'report': 1, 'description': 1} |
| B4 largest text_type ≤ 50% | n/a (check added after baseline) | PASS — {'dialogue': 2, 'article': 1, 'narrative': 2, 'letter': 1, 'essay': 1, 'speech': 1} |
| B4 at least 3 authentic text types (declared text_type) | n/a (check added after baseline) | PASS — 4: article, essay, letter, speech |

FAIL count: 24 before, 1 after.

The one remaining FAIL is the B2 sentence-length ramp (UNRESOLVED, see packet §5).

Caveats: (1) the culture-comparison locator was widened during the run (it first looked only for 澳大利亚/英文 etc.); the baseline column used the narrow one, so "6 of 8" understates the baseline. Re-run on baseline with the wide locator: B1 6, B2 6, B3 7, B4 8 of 8. (2) Rows marked n/a changed their label when `text_type` fields were added.
