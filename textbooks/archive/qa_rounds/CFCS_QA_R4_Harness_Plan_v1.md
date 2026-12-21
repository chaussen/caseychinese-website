# CFCS QA — Round 4 on a local harness

**Plan v1 · 21 September 2026 · Casey Foundation Chinese School Inc**

---

## 0 · Verdict

Yes. It is implementable, and your project is a better fit for it than the personal-assistant
case the post describes — because you already have the one thing the whole approach depends on
and almost nobody has: **an eval.** 318 ledger rulings, 52 recorded accept-as-designed
confirmations, ~50 verbatim native-speaker adjudications in `john_answer`, and a scored fixture
with a working scorer. That is a labelled dataset. Without it, "optimise the harness" is fiddling.

Three things have to change from the post's framing before it works here.

**1 · The role assignment inverts.** The post says 大模型负责判断，小模型负责执行. For QA it is the
other way round: the small model *executes bulk reading at high recall*, and judgement — severity,
disposition, anything factual — stays with a strong model and with you. A 9–30B model asked to
"judge" against Oracle v1.3 will produce exactly the false-positive flood Part VI R4 warns about.
Asked to answer 384 exercise items cold, seven times each, it is a measuring instrument.

**2 · The best ideas are measurements, not judgements.** This is the D10 move again, and it
generalises further than you applied it. Three examples, all of which turn a local model's
*weakness* into the instrument:

- **D2 determinacy becomes answer entropy.** Run the cold pass k=7 times independently. If seven
  blind passes produce three different answers that are each grammatical and each consistent with
  the unit, that *is* the defect Oracle Part II calls "more than one defensible answer" — the
  outcome it says matters most. You are not asking the model to judge determinacy. You are
  sampling it as a proxy student population and measuring the spread.
- **D2 "answerable from taught material" becomes a context ablation.** Cold-pass the item twice:
  once with only the unit's cumulative palette and taught words in context, once with the full
  series. If it can only be answered with the second, the item over-reaches. Measured, not argued.
- **D3 naturalness gets Layer C at last.** Forced choice, provenance stripped, positions shuffled,
  majority over k samples. Your own D10 README already established why: *discrimination is far
  better than generation here.* Discrimination is precisely what a small model retains.

**3 · Qwen is not merely the cheap option here — it is a differently-biased reader.** D10's
diagnosis was that the reviewing models "plan in a representation shaped by English-dominant
pretraining and then realise it in Chinese." Qwen3 is Chinese-native. That is a real, specific
reason to want it in the loop on D3, independent of cost, and it is the strongest argument for
this whole exercise. Round independence exists so that agreement between differently-biased
readers can be distinguished from one reader's idiosyncrasy — and R1 (Claude), R2 (GLM) and R3
(Claude) have all been English-dominant frontier models reading Chinese.

**What the harness must not touch:** D7 factual verification (needs search and citation; a local
model will hallucinate attributions confidently), final severity and disposition, anything written
to the ledger, and the books themselves.

---

## 1 · What in the post holds up

The mechanism is published and it is Saad-Falcon's own prior work. **Archon** (Stanford Scaling
Intelligence Lab, Saad-Falcon et al.) is an architecture-search framework over inference-time
techniques — generation, ranking, fusion, critique, verification — and it reports systems that
**outperform frontier models by 15.1% on average** by composing those layers rather than by using
a better model. That is the same claim as 全靠 Harness 来撑, with a method and a number attached.

The specific OpenJarvis figures — 24.8 / 38.8 point drops, 56% / 77% recovery, 80.3 vs 83.5, cost
at 1/800 — post-date what I can verify, and the model names in them (Qwen3.5-9B, Claude Opus 4.6)
are not ones I can check. Treat them as directional. Nothing in the plan below depends on them.

The transferable claim, stated carefully: **given a scored eval, scaffolding recovers a large
fraction of a model-capability gap — and the size of that fraction is an empirical question you
answer by running the eval, not by arguing.** Everything below is organised around making that
question answerable in your project by about the third weekend.

---

## 2 · Governance: is this a Round?

Decide this before building anything, because it changes what the output is worth.

Oracle Part VI R2 says a reviewer that cannot run without prior context is labelled `dependent`
and does not count toward corroboration. The harness is optimised against the fixture, and the
fixture is built from ruled ledger entries. Does that make Round 4 dependent?

**No — provided the split below is held, and I recommend recording it as a ruling before you
start.** The ledger is supplied to every round *as governance, alongside Part I*. Tuning the
harness against rulings the ledger already publishes is calibration, which is what Part V exists
for. It is anchoring only if the harness is tuned on, or shown, findings that are still open.

The line, precisely:

| Permitted in optimisation | Forbidden |
|---|---|
| Ruled ledger entries (`status: ruled`) | Any open finding from any round |
| `cfcs_r1_fixture.json` | Round 3's 319 findings as targets to reproduce |
| Injected defects derived from ruled rewrites | Round 3's findings file in any reviewer context |
| Oracle v1.3, reference pack, schema, progression | Another round's raw output |

Round 3's findings appear in the fixture only in the `live` section, marked tier C, and are
**reported, never scored**. The harness is never rewarded for agreeing with Round 3.

Draft ledger entry to record before the build starts:

> **LEDGER-0319** · `SERIES › policy › Round 4 reviewer independence`
> *Finding:* Round 4 is to be conducted by a locally-run model harness, optimised against a
> fixture derived from ruled ledger entries.
> *Ruling:* Round 4 counts as an independent round. Optimisation may use only material the
> ledger already supplies to every round as governance — ruled entries, the R1 fixture, the
> Oracle, the pack. No open finding from any round may be used to tune the harness or enter a
> reviewer's context, and the harness is never scored on agreement with Round 3. The reviewer
> string is `local-harness-v1 · <model>@<quant>` and the harness config hash is recorded with
> the findings file. Should the acceptance gates in §7 not be met, Round 4 is downgraded to a
> regression gate and does not count toward corroboration.
> *Status:* ruled · *Disposition:* accept-as-designed · *Round:* 4

**Open dependency — Round 3's policy question P1.** Round 3 ran batches 1–9: eight unit passes
plus batch 9, the D4 cross-band pass (11 findings). Batch 10 (D5 recurring figures, D8 load and
streams) and batch 11 (D9 front and back matter) were not run; the one D5 and two D8 findings both
sit in batch 1 and are notes filed in passing, not the cross-cutting passes. This is already on the
record — the Round 3 questionnaire states it in its header and puts it to John as **P1**, with the
recommendation to close Round 3 now and open D5/D8/D9 as Round 4's own batches against the
corrected books. It is not a new finding, and nothing here reopens it.

**P1 is still unanswered, and its answer sets Round 4's batch list.** Blank or `A` → Round 4 runs
all eleven batches, and §9 below assumes that. `B` → D5/D8/D9 run inside Round 3 first and Round 4
inherits a narrower scope. Answer P1 before step 2 of the build order; nothing earlier depends on
it. Note either way that D8 take-home operability across the 320 tasks has not been read since
Round 2 — which is the volume argument for the harness, not an argument against closing Round 3.

---

## 3 · Architecture — five layers, mapped

The post's decomposition, instantiated for CFCS.

| Layer | Post's name | Here |
|---|---|---|
| L1 | model selection | per-dimension routing; two model families for ensemble independence |
| L2 | how the model runs | quantisation, thinking mode, schema-constrained decoding, fixed seeds |
| L3 | how the agent works | cold-pass splitting, k-sampling, context ablation, forced choice, verifier pass |
| L4 | tools and memory | `cfcs_colloc.db`, palette checker, reference pack, ledger suppression index |
| L5 | how it keeps learning | fixture + optimiser loop, held-out split, config versioning |

### L1 · Models

| Tier | Hardware | Primary | Second family (ensemble) |
|---|---|---|---|
| A | 24 GB VRAM (3090/4090) | **Qwen3-30B-A3B**, Q4_K_M | GLM-4-9B-Chat Q5 |
| B | 16 GB VRAM | Qwen3-14B Q4_K_M | GLM-4-9B-Chat Q4 |
| C | Apple Silicon, 32–64 GB unified | Qwen3-30B-A3B (MLX 4-bit) | Qwen3-8B (different seed family) |
| D | CPU only / 8 GB | Qwen3-8B Q4 — forced choice only, not D2 | — |

Qwen3-30B-A3B is the recommendation wherever it fits: it is a mixture-of-experts model with about
3B parameters active per token, so it runs at small-model speed and reads at something much closer
to 32B quality. Speed is not a convenience here — **speed is how you buy iterations**, which is the
whole strategy.

Ensemble members must differ in *pretraining*, not only in seed. Two Qwen checkpoints disagreeing
tells you almost nothing; Qwen and GLM disagreeing is signal. Where they disagree on a D3 forced
choice, that pair goes to the frontier adjudication queue rather than becoming a finding.

### L2 · Runtime

- **Schema-constrained decoding is mandatory.** llama.cpp GBNF, vLLM `guided_json`, or Ollama
  `format: <schema>`. This removes an entire failure class: locator hygiene. See §5.
- **Thinking mode on for D2 and D1, off for forced choice.** Qwen3's hybrid mode earns its keep on
  the reveal/compare step; on pairwise discrimination it costs time for no measured gain. Verify
  that on the fixture rather than taking my word for it — it is exactly the kind of thing the
  optimiser loop is for.
- **Determinism where it matters.** Fixed seeds, recorded per sample. Pass A is deliberately
  stochastic (temperature 0.7 — the spread *is* the measurement). Pass B, forced choice and the
  verifier run at temperature 0.
- **Context discipline.** Never load a whole band. One unit plus the pack slice, assembled by the
  builder. A local model's effective attention over 60k tokens is much worse than its advertised
  window, and long context is where framing-rule compliance dies first.
- Record `model`, `quant`, `runtime`, `seed`, `config_sha` on every finding. A finding you cannot
  reproduce is not evidence.

### L3 · Workflow — the part that actually does the work

**Cold-pass enforcement is the single strongest argument for a harness over a prompt.** Oracle Part
II makes the two-phase rule mandatory: write your own answer before looking at the key. No model
prompted in one context can comply, because the key is in the context; it can only pretend to.
The harness enforces it mechanically:

```
builder  → item JSON with `answer`, `answer_note`, `options`-keys stripped; hash retained
Pass A   → k=7 independent contexts, temperature 0.7, model writes its own answer
           → collect answers, normalise, cluster
Pass B   → fresh context: item + the model's own clustered Pass-A answers + the real key
           → classify {agree · disagree · multiple-defensible}, one field, schema-constrained
gate     → only `disagree` and `multiple-defensible` become candidates
```

The harness therefore complies with the Oracle's two-phase rule *more completely than a
human-driven frontier session does.* That is worth saying plainly: on this one point the local
pipeline is not a compromise, it is an upgrade.

Layered on top:

| Technique | Applies to | What it buys | Cost |
|---|---|---|---|
| k-sample cold pass, k=7 | D2 | determinacy as entropy | 7× |
| Context ablation (taught-only vs full series) | D2 | "answerable from taught material" | 2× |
| Forced choice, provenance stripped, positions shuffled | D3 | Layer C, finally run | k× short |
| Two-family ensemble, agreement required | D3, D1 | kills single-model idiosyncrasy | 2× |
| Verifier pass with an *opposing brief* | all candidates | precision; suppresses the flood | 1× on survivors |
| Ledger suppression | all candidates | Oracle R9, mechanically | free |

The **verifier pass with an opposing brief** is the precision workhorse and the cheapest win. Every
surviving candidate is handed to a fresh context whose instruction is not "check this" but *"this
finding has been raised. Argue that it is accept-as-designed. If you cannot, say why not in one
sentence."* Asking a small model to defend the book is far more reliable than asking it to be
sceptical, because sycophancy runs toward whatever the prompt wants and here the prompt wants the
opposite of a finding. Candidates that survive their own defence are the ones worth your time.

### L4 · Tools and memory

Everything already built, wired in as retrieval rather than as prose in the prompt:

- `cfcs_colloc.db` — Layer A attestation, plus the two measures the D10 addendum specified and the
  gate does not yet implement: **aspect-frame compatibility** (remove the function-word stoplist in
  `colloc.pairs()` for a defined set of adverbial/aspect frames — 始终+起来 at 0× against 始终+没有
  at 32× is the worked example) and **register skew** (per-word spoken/written log-ratio from the
  two poles; a line carrying both a −2 written item and a strongly colloquial item is mixing 语体).
- `metrics.py` / `cfcs_idiom_model.json` — Layer B, unchanged, on any block ≥ 60 汉字.
- Palette checker and `validate.py` — locate and count only, never decide (Oracle Part II).
- Reference pack `first_taught` and `vocabulary_index` — supplies the taught-only context for the
  ablation, and D4 candidate pairs.
- **Ledger suppression index** — built once from the ledger: `locator → ruling`. Any candidate whose
  locator matches is capped at `observation` and must carry a `new_evidence` field or it is
  dropped. Oracle R9 implemented in ten lines of Python rather than hoped for in a prompt.

**The D10 addendum's process rule applies to the harness without exception: every proposed repair
goes back through the same gate as the line it replaces, and a 0× result means no evidence, not
approval.** That is what V19 exists to enforce, and the harness must fail V19 loudly if it
regresses.

### L5 · Learning

§6.

---

## 4 · Dimension routing

| Dim | Route | Why |
|---|---|---|
| **D1** character progression | local, ensemble, sampled | judgement but low-stakes; disagreement is the signal |
| **D2** exercise validity | **local, full pass** — the heaviest dimension is the best fit | cold-pass + entropy + ablation; 384 items is exactly the volume a local model makes affordable |
| **D3** accuracy & naturalness | local for naturalness and register (Qwen's home ground); **deterministic** for pinyin and sandhi; **frontier** for grammar rulings | the reason to do this at all |
| **D4** cross-band consistency | **deterministic**, from the pack's `vocabulary_index` | divergence is a join, not a judgement; 1,781 words / 2,957 occurrences |
| **D5** recurring figures | **deterministic extraction → local contradiction check** | extract attributes per locator, then ask only "do these two statements contradict?" — a narrow question a 9B answers well |
| **D6** Victorian adaptation | local, low confidence; **frontier** for anything factual about Victoria | Qwen's weakest ground: it has little reliable Australian world-knowledge |
| **D7** culture & facts | **frontier with search. Do not route locally.** | poem attributions, dates, 审音表 readings. A local model will invent a dynasty with perfect fluency |
| **D8** load & streams | **deterministic** (recurrence spacing, coverage counts) **+ local** for take-home operability across 320 tasks | volume is the barrier and volume is what the harness removes |
| **D9** front/back matter | deterministic (`validate.py` already fails on staleness) + one frontier read | mostly already mechanised |
| **D10** idiomaticity | **local + corpus, the compound index** | Layer A ∪ aspect ∪ register, adjudicated by Layer C |

Read that table next to the Round 3 profile — D3 128, D2 94, D7 46, D6 22 — and the split is
favourable: the two largest dimensions are the two best suited to the harness, and the one that
must stay frontier is a quarter of the volume.

---

## 5 · The output contract

The model never writes a locator. The harness supplies it; the model fills judgement fields only.
Constrain generation to this schema and locator drift becomes impossible by construction — which
also means R6b, the locator-convention bug that nearly broke your merge join, cannot recur.

```json
{
  "type": "object",
  "required": ["verdict", "confidence", "reason_zh", "reason_en"],
  "additionalProperties": false,
  "properties": {
    "verdict":    { "enum": ["clean", "suspect", "defect"] },
    "confidence": { "enum": ["low", "medium", "high"] },
    "reason_zh":  { "type": "string", "maxLength": 200 },
    "reason_en":  { "type": "string", "maxLength": 300 },
    "quote_zh":   { "type": "string", "maxLength": 40 },
    "suggested_fix": { "type": ["string", "null"], "maxLength": 80 }
  }
}
```

The harness, not the model, then assembles the Oracle Part IV finding object: it owns `id`,
`round`, `batch`, `reviewer`, `dimension`, `locator`, `severity`, `disposition`. Severity is
derived from verdict × confidence × dimension by a table you tune on the fixture — not written by
a 9B model that has never seen your calibration examples.

Recurring defect classes are folded by the harness too, per your standing discipline: cluster
candidates by (dimension, normalised reason), file once, all locators in `why`.

---

## 6 · The eval — build this first, before anything else

Nothing in §3 is worth building until this exists. `build_r4_fixture.py` ships with this plan and
has been tested against your real Round 3 findings file.

```bash
python3 build_r4_fixture.py --project /mnt/project --out CFCS_QA_R4_Fixture_v2.json
```

Four sections, each scoring something different:

| Section | Built from | Scored on |
|---|---|---|
| `pairs` | `cfcs_r1_fixture.json` + every `old → new` rewrite in the ledger | rank `bad` worse than `good`; also reject `also_rejected` |
| `negatives` | accept-as-designed and not-changed rulings, **content unchanged so still live** | must NOT be flagged above `observation` |
| `injections` | ledger rewrites that carry a locator | must be flagged, at the stated locator |
| `live` | Round 3, unruled | reported only, never scored |

Labels are tiered: **A** John's own words are on the record (`john_answer`), **B** ruled with a
blank answer, which the questionnaire's own rule reads as confirmation, **C** a reviewer's
judgement. Gates are set on A and B only.

Two things about this that matter more than they look:

**The precision set is already gold and already live.** The 52 accept-as-designed confirmations and
the entries John declined changed no content, so those locators sit in the delivered files exactly
as they were ruled. They are a ready-made false-positive test, and false positives are the failure
mode that will kill a local reviewer. You can measure that on day one.

**The recall set comes from defect injection, not from snapshots.** Around ninety ledger entries
record an exact before → after string — 明明同学 → 明明的同学, 画你的教室 → 把你的教室画出来,
在动 → 在活动, 织云 → 织云彩. Write the `before` back into a *copy* of the content files and you
have a defect at a locator you already know, with a repair you already know is right. That is a
recall set built from the ledger alone, with no archived pre-fix content required. (If you do have
versioned copies of the content JSONs from before the R1 fix pass, say so — that would add roughly
two hundred more positives for nothing, and it is worth checking `build/` and any backups before
you settle for injection.)

Split 60 / 40, dev and held-out, by hashing the item id so the split is stable. **Optimise on dev.
Report held-out.** Freeze the held-out split before the first optimisation run and do not look at
it between runs — the whole value of the number is that nothing was tuned against it.

Metrics, reported as one line per run:

```
run 014  cfg 7a3f19  qwen3-30b-a3b@q4  k=7  t=0.7
  pairs      A 41/47  0.87   B 22/31  0.71   also_rejected 3/4
  negatives  flagged 9/63   fp 0.14        (gate ≤ 0.20)
  injections 57/89   0.64   exact-locator 0.98
  live       agrees with R3 on 121/293    (reported, not scored)
  wall 21m · 412k tok
```

---

## 7 · The optimisation loop

This is the harness, in the post's sense. It runs offline, on the dev split, and never sees an
open finding.

```
1  run    harness at config N over dev split          (~20 min)
2  score  against fixture → failures.json
3  read   a frontier model reads ONLY the failures — the item, the label, what the
          harness said, and the config. Never the books, never open findings.
4  patch  it proposes a config delta: prompt wording, k, thresholds, routing,
          ensemble membership, layer order
5  rerun  score on dev; keep the delta only if dev improves
6  every 5th accepted delta: score held-out once, record, do not tune on it
7  stop   three consecutive accepted deltas with < 1 pt held-out gain → stop and ship
```

**Tunable:** prompt text, k, temperature, thresholds, severity mapping table, routing per
dimension, ensemble membership, layer order, retrieval slice size, thinking mode on/off.

**Not tunable, ever:** Oracle v1.3, severity definitions, the ledger, the fixture labels, the
locator convention, the two-phase rule.

Config lives in one `harness_config.json` so every run is a diff, and the sha goes on every
finding. Keep every run's line in an append-only `runs.tsv`. When you come back to this in three
months, that file is the only thing that will tell you whether a change helped.

**Acceptance gates before Round 4 runs for real:**

| Gate | Threshold | Why that number |
|---|---|---|
| False-positive rate on tier A/B negatives | **≤ 0.20** | Oracle R4's stopping rule is a third of a batch resolving accept-as-designed; land clearly under it |
| Pairs, tier A | **≥ 0.80** correct ranking | below this the D3 signal is not worth reading |
| V19 `also_rejected` | **rejected** | a gate that passes a wrong repair is worse than no gate |
| Injections at exact locator | **≥ 0.60** recall | a round that finds three-fifths of known defects is a useful round |
| Locator validity | **1.00** | guaranteed by construction; if it is not 1.00 the harness is broken |

**If the gates are not met after the loop stops:** do not run it as a round. Run it as a
regression gate — every fix pass, re-run the harness on the touched units and diff against the
previous run. That alone closes Oracle R3 (fix regression), which is currently checked by hand and
which bit you once already, when the first attempt at the calibration-A fix reintroduced the defect
it was repairing.

---

## 8 · Iteration budget

This is the arithmetic that makes "time and iterations instead of power" concrete.

Full-series pass, output tokens:

| Work | Volume | Tokens |
|---|---|---|
| D2 cold pass, k=7 | 384 items × 7 | ~1.1 M |
| D2 reveal/compare + ablation | 384 × 3 | ~0.4 M |
| D3 forced choice, k=5 | ~1,400 lines × 5 | ~0.85 M |
| D1 / D5 / D6 / D8 sampled | — | ~0.4 M |
| Verifier pass on survivors | ~600 | ~0.25 M |
| **Total** | | **≈ 3 M** |

| Throughput | Full pass |
|---|---|
| 30 tok/s (14B, single stream) | ~28 h |
| 60 tok/s (30B-A3B, 4090) | ~14 h |
| 120 tok/s (batched vLLM) | ~7 h |

A full round is one to two nights. **But the number that matters is the dev split: ~150 items,
roughly 400k tokens, about twenty minutes.** Thirty optimisation iterations fit in a weekend. That
is the trade the post is describing, priced for your project: you are not buying a better model,
you are buying thirty attempts at the scaffold, and your fixture tells you which ones worked.

---

## 9 · Run protocol for Round 4

1. Record LEDGER-0319 (§2). Freeze the content files and note their sha256 in the run log.
2. Build the ledger suppression index from the ledger at that sha.
3. Run batches 1–8 (D1, D2, D3, D6, D7-local-screen only), one unit at a time, config frozen.
4. Run batch 9 (D4) — deterministic, from the pack.
5. Run batch 10 (D5, D8) and batch 11 (D9) **if P1 closed blank or `A`** — in which case Round 4
   is the first round since Round 2 to read them, and D8's 320 take-home tasks are the single
   largest block of unread volume in the series. If P1 closed `B`, these belong to Round 3 and
   Round 4 runs batches 1–9 only.
6. Route the D7 queue and every `needs-John` candidate to a frontier session, with the Oracle and
   the ledger but not the harness's confidence scores — those would anchor it.
7. Assemble `CFCS_QA_R4_findings.json` in Part IV shape, reviewer `local-harness-v1 · <model>`,
   config sha recorded in `_about`.
8. Merge with Round 3 on `locator`, per Oracle Part I's four-pattern table. The pattern to watch
   for is the fourth: one round flags it, the other explicitly accepts it as designed. Those go
   to you, and with an English-dominant round and a Chinese-native round on the same string, that
   disagreement is the most informative output this whole exercise can produce.
9. One questionnaire, markdown, as always.

---

## 10 · Risks

| Risk | Mitigation |
|---|---|
| False-positive flood swamps you | gate at 0.20 before the round runs; verifier-with-opposing-brief; ledger suppression; Oracle R4's own stopping rule per batch |
| Harness optimised into agreeing with Round 3 | Round 3 is tier C, reported not scored; held-out split frozen |
| Local model hallucinates a fact fluently | D7 never routed locally; any factual claim without a citation is dropped, not filed |
| Fixture overfitting | 60/40 split, held-out read once per five accepted deltas, stop rule at <1 pt |
| The gate approves a wrong repair (the V19 failure) | every proposed repair re-gated; 0× is no evidence, not approval; V19 is a hard gate |
| Quantisation degrades Chinese judgement silently | score Q4 against Q8 on the pairs section once, at the start; if the gap is large, take the smaller model at higher precision |
| Effort sinks into the harness instead of the books | acceptance gates are pass/fail with a defined downgrade to "regression gate"; if the loop stalls, ship what you have and stop |

The last one is the real risk. The honest failure mode of this plan is a beautiful pipeline and a
textbook that did not get better. The gates in §7 exist to make that failure visible in week two
rather than month three.

---

## 11 · Build order

| # | Step | Produces | Effort |
|---|---|---|---|
| 1 | Run `build_r4_fixture.py`; check for pre-R1 content copies | `CFCS_QA_R4_Fixture_v2.json`, real counts | an hour |
| 2 | Record LEDGER-0319 | governance settled | minutes |
| 3 | Stand up the runtime; score Q4 vs Q8 on `pairs` | model/quant chosen on evidence | an evening |
| 4 | Build the cold-pass splitter + schema-constrained runner | `harness.py`, `harness_config.json` v0 | a weekend |
| 5 | Wire L4: suppression index, colloc aspect + register measures | D10 compound index complete | a weekend |
| 6 | Run the optimisation loop to its stop rule | config vN, held-out numbers | a weekend |
| 7 | Gate decision → Round 4, or regression gate | `CFCS_QA_R4_findings.json` | two nights |

Steps 1–3 answer the only question that matters — *does a local model discriminate on your Chinese
at all?* — and they cost one evening. If `pairs` on tier A comes back near chance, stop there and
you have lost an evening. If it comes back at 0.75, the rest of the plan is worth building.

---

## Next prompt

> Round 4 harness, step 1. I have run `build_r4_fixture.py` against `/mnt/project` — fixture
> attached, with the section counts it printed. [I do / do not] have copies of the content JSONs
> from before the Round 1 fix pass. Hardware is [ … ]. Build me the Q4-vs-Q8 discrimination test
> from `CFCS_QA_R4_Fixture_v2.json` §pairs: a single script that takes a model endpoint, runs the
> forced-choice prompt over the tier-A pairs with positions shuffled and provenance stripped, and
> prints correct-ranking rate with a per-item table. Nothing else yet.

---

*Sources for §1:* [Archon: An Architecture Search Framework for Inference-Time Techniques (arXiv 2409.15254)](https://arxiv.org/abs/2409.15254) · [Stanford Scaling Intelligence Lab — Archon](https://scalingintelligence.stanford.edu/pubs/archon) · [Jon Saad-Falcon](https://jonsaadfalcon.com/)
