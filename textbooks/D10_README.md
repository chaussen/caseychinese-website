# D10 · Idiomaticity — the gate, the data, and what it is worth

Casey Foundation Chinese School Inc · v0.1 · 13 September 2026

This answers the question you asked: can idiomaticity be validated when the models doing
the validating are trained mostly on English? Yes — but not by asking a model whether a
sentence is natural. The question has to be converted from a judgement into a measurement,
and "idiomatic" turns out to be three different measurements that need three different
instruments.

## The reframe

Idiomaticity is not subjective. It is a frequency claim about a speech community. 织云 versus
织云彩 is not a matter of taste — it is a claim that one has near-zero attestation in that
sense. What makes it *feel* subjective is that it gets asked at the wrong granularity. "Is
this sentence natural?" is unanswerable. "Does this verb–object pair occur in original
Chinese?" is a lookup. "Does this paragraph have the distributional shape of Chinese prose?"
is arithmetic.

Role prompting fails for a structural reason, and you were right to rule it out. A persona
changes surface register, not the generation process: the model still plans in a
representation shaped by English-dominant pretraining and then realises it in Chinese. The
persona adds 儿化, 呢/吧 and more 成语, which is why role-prompted output often reads *more*
fluent while still being calqued at the skeleton.

But there is an asymmetry worth exploiting. **Discrimination is far better than generation
here.** A model that writes 你们队最有力 will, shown it beside 你们队最有精神 with no
indication of provenance, pick the second. The failure is in composition and in self-review,
not in recognition. Layer C is built on that.

## The three layers

| Layer | What it measures | What it catches | State |
|---|---|---|---|
| **A · collocation attestation** | Does original Chinese form this word pair, given how common both words are? | Word-level calques: 说……的事, 很老的故事, 天上……黑 | Fires correctly when it fires; silent on 11/18 — see limits |
| **B · register profile** | Does this block have the distributional shape of Chinese prose, or of Chinese translated from English? | Skeleton calques — the class nothing per-sentence can see | Works well |
| **C · blind forced choice** | What would a Chinese writer put in this slot? | Word-choice questions frequency alone cannot settle | Harness built, not yet run |

A and B **rank**. C **adjudicates**. You **rule**. No layer decides anything.

## The data

Six sources, ~60 million characters, deliberately split into two poles.

**Original Chinese (the positive pole)**

| Source | Size | Why |
|---|---|---|
| PRC 语文 课文, grades 1–9 (547 texts, graded) | 211k chars | **The register match.** This is what a Chinese children's textbook actually sounds like. It is the reference Bands 1–4 are z-scored against. |
| Leipzig zho_news 2020 | 293k sentences | Original Chinese expository prose |
| Chinese Wikipedia (OPUS wikimedia) | 170k sentences | Encyclopedic, mostly original |

**Chinese translated from English (the negative pole)**

| Source | Size | Why |
|---|---|---|
| OPUS News-Commentary zh | 153k sentences | Expository, translated — register-comparable to the news corpus, which makes it the clean training pair |
| OpenSubtitles zh_cn | 700k lines | Conversational, overwhelmingly translated from English |

Having both poles is the point. Most translationese work has only one; with two you can train
a discriminator instead of guessing thresholds.

**Lexicon**: jieba (349k entries) for segmentation and POS.

## What it actually scores

**Layer B discriminator** — trained on original news vs English-sourced commentary, the
register-comparable pair. **89.8% five-fold CV accuracy**. The learned weights are exactly
what translation studies predicts, which is the best evidence it found signal rather than
noise:

| Feature | Weight | Reading |
|---|---:|---|
| clauses_per_sent | −3.99 | Translated Chinese has fewer, longer clauses — English hypotaxis |
| de_rate | +0.93 | 的-density: English attributive stacking |
| conn_rate | +0.87 | Explicit 因为/所以/但是 where Chinese uses parataxis |
| pron_subj_rate | −0.56 | Overt pronoun subjects |
| sent_len, clause_len | +0.51, +0.50 | Longer units |
| prep_rate | +0.37 | 对于/关于/通过 frames |
| ba_rate | −0.29 | 把 under-used in translation |

**Layer A + B on the Round 1 fixture** — the eighteen wording lines and five structural
passages you adjudicated, each paired with its repair. Results in `fixture_result.txt`.
**Layer A ranks 5/18 correctly with 11 ties** (mean separation +0.265). **Layer B ranks 3/4
scored structural pairs correctly**; the fifth is too short to profile.

The eleven ties are the honest headline: on most of your eighteen lines the frequency layer
has nothing to say either way, because the decisive pair involves a word too rare in a 60M
corpus to judge (织+云彩), or because the fault is a *relative* preference between two attested
options rather than an unattested pair (有力 vs 有精神). Frequency alone cannot settle those.
Layer C is the instrument for them, which is why it exists. Where Layer A does fire it fires
in the right direction — separation is positive on every non-tie except two.

**Layer A flag density on the repaired books**: 5.4 / 5.8 / 12.1 / 12.1 flags per 1000 汉字
for Bands 1–4. The Band 3–4 rate being double is consistent with those bands having longer,
more complex prose — but it is also where precision is worst.

## Limits — read this before trusting anything

1. **Layer A has poor precision, and I know why.** My original pole is *written* (news,
   Wikipedia) and my translated pole includes *conversational* subtitles. So ordinary spoken
   collocations — 说中文, 常常去, 妈妈…吃 — come back flagged "translated-Chinese only" when
   they are simply spoken rather than journalistic. The 语文 课文 corpus is the right
   counterweight but at 100k tokens against 14.5M it is swamped even upweighted 30×.
   **The single highest-value next step is a conversational/narrative ORIGINAL Chinese corpus**
   — children's fiction, 儿童文学, 故事书 — of a few million characters. That one addition
   should move Layer A from "noisy hint" to "usable gate".

2. **60M characters is small for collocation work.** BCC is ~15 billion. A pair being unseen
   here is weak evidence; a pair being unseen with high expected count is moderate evidence.
   That is why the report prints `seen N× / expected M×` rather than a verdict.

3. **Window co-occurrence is not a dependency parse.** Pairs are counted within 4 tokens in a
   clause. A real parser on both sides would be better; it is not affordable on one core
   against 60M characters. The substitution suggester is noisy for the same reason — POS
   filtering helps, it does not fix it.

4. **Layer C has not been run.** The harness writes the packs; the adjudication pass has not
   happened. That is Round 2 work and it is where most of the remaining value is.

5. **Layer B needs ~60 汉字** to profile a block, so short exercise stems are invisible to it.

## Honest summary

Layer B is ready to use and catches the class of defect that nothing else catches. Layer A is
a candidate generator with a known precision problem and a known fix. Layer C is the piece
that actually answers word-choice questions, and it is built but unrun. Taken together this
is a measurable gate with a published accuracy, which is better than an unmeasured judgement —
and the fixture means its accuracy can be tracked instead of assumed.

## Files

| File | What |
|---|---|
| `idiom_gate.py` | The gate. `python3 idiom_gate.py content_b3.json --json out.json --pack pack.json` |
| `colloc.py` | Layer A — attestation and the substitution suggester |
| `metrics.py` | Layer B — the fifteen distributional features |
| `fixture_score.py` | Scores the gate against the Round 1 fixture |
| `cfcs_r1_fixture.json` | **The eval.** 18 wording pairs + 5 structural pairs, adjudicated by you |
| `cfcs_idiom_model.json` | Discriminator weights + graded-textbook register references |
| `cfcs_vocab.json` | The 5,158 words the books use — what the DB is keyed on |
| `build_corpus.py` | Downloads and cleans all six corpora from scratch |
| `build_colloc.py` | Rebuilds the frequency DB. Re-run when vocabulary changes |
| `d10_b1..b4.json` | Full D10 findings for the four repaired books |
| `d10_b1..b4_pack.json` | Layer C packs — provenance stripped, ready for an independent pass |
| `cfcs_colloc.db` | 113 MB frequency database. Rebuildable from the two build scripts |

`cfcs_colloc.db` is large; it is data, not a textbook artifact, so it sits beside the
repo rather than in project knowledge. Everything else is small.

---

## Addendum · 13 September 2026 — the compound-index correction

John rejected both the flagged line **and my repair**:

| | |
|---|---|
| in the book | 声音始终没有**大起来** |
| my repair | 声音始终没有**提高** — also wrong |
| John's | 声音**一直**没有**变大** |

Three faults compounding, and the gate as built sees only the first:

**(a) Collocation.** 声音+大起来 is unattested — Layer A had this. But 提高 does not take 声音
either; the collocation is **提高音量**. Layer A could not have told me: 音量 occurs 4.4 per
million and 提高+音量 is unattested in 60M characters. The DB returned 0 for my repair *and*
0 for the original, i.e. no opinion — which I read as permission. It was not.

**(b) Aspect frame.** 始终 modifies a persisting state; 起来 marks the onset of a change. They
fight. This is measurable with the table already built: 始终+起来 occurs **0×** across both
poles while 始终+没有 occurs 32×. It is invisible to the current gate only because
`colloc.pairs()` stoplists function words before pairing. Removing that for a defined set of
adverbial/aspect frames is a small change with real yield.

**(c) Register mixing inside one line.** 大起来 is colloquial; 始终没有 is written. Also
measurable from data already present — per-word spoken/written skew from the two poles:

| word | spoken /M | written /M | skew |
|---|---:|---:|---:|
| 始终 | 27.7 | 126.5 | **−2.15 written** |
| 一直 | 723.1 | 451.9 | +0.68 neutral |
| 音量 | 1.3 | 4.4 | −1.21 written |
| 大起来 | 0.0 | 0.0 | unattested |

A line carrying both a −2 and a strongly colloquial item is mixing 语体. Nothing in the gate
looks for that yet.

### What this changes

1. **Idiomaticity is a compound index, not a lookup.** At minimum: collocation × aspect-frame
   compatibility × register consistency. The current gate implements one of three. The data
   for the other two is already in `cfcs_colloc.db`.
2. **Process fault, and the important one: repairs were never re-gated.** I proposed 提高
   without running it back through Layer A. Every proposed repair must go through the same
   gate as the line it replaces, and a `0×` result means *no evidence*, not *approved*.
3. **The corpus lost to a native speaker here, and that is the case for Layer C.** When the
   decisive word is rare, frequency is silent. Silence is where blind forced choice earns its
   place — and Layer C is still unrun.

Filed as fixture entry **V19**, with John's ruling and my rejected repair both recorded, so
any future gate is scored on whether it rejects *both* wrong versions.
