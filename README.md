# Arabic Multi-Dialect TTS

An open, honest evaluation of Arabic text-to-speech: which models exist, which dialects they actually speak, what their licences allow, how they score on the same fixed test set, and what happens when you fine-tune one of them on Egyptian Cairene speech.

Most Arabic TTS comparisons either hide the licence (so the winner cannot be shipped) or average across dialects (so the dialect you care about disappears). This repository does neither.

## Table of contents

- [Overview](#overview)
- [What is in the repository](#what-is-in-the-repository)
- [Model survey](#model-survey)
- [Benchmark](#benchmark)
- [Egyptian Cairene fine-tune](#egyptian-cairene-fine-tune)
- [Voice cloning](#voice-cloning)
- [Licence review](#licence-review)
- [Findings log](#findings-log)
- [Repository structure](#repository-structure)
- [Quick start](#quick-start)
- [Licence](#licence)
- [Author](#author)

## Overview

Three questions, answered with sources instead of claims:

1. **Which open Arabic TTS models exist today, and what dialect does each really cover?** Survey of 13 models with licences, weights, training data and citations: [docs/survey.md](docs/survey.md).
2. **How do they compare on the same lines?** A fixed test set (84 lines across MSA, Egyptian, Saudi, Emirati, Algerian, Iraqi and Moroccan), the same reference voice for every engine, per-dialect CER/WER/RTF and a human listening protocol: [docs/benchmark.md](docs/benchmark.md).
3. **Can a fine-tune actually improve Egyptian Arabic?** A documented fine-tune of the Habibi-EGY checkpoint (CC-BY-NC-SA-4.0) on the Apache-2.0 NileTTS corpus, with the licence consequence stated: [docs/finetune.md](docs/finetune.md).

The honest headline: **no open model covers all 21 Arabic varieties.** Habibi exposes 12 dialect IDs, the VoxCPM2 Arabic adapters cover 17 dialects under a non-commercial licence, and everything else treats Arabic as one language. That gap is the reason this project exists.

## What is in the repository

| Part | What it does | Status |
|---|---|---|
| Model survey | 13 models, licences, dialect coverage, training data, citations | complete, [docs/survey.md](docs/survey.md) |
| Licence review | what can be shipped to a paying client and what cannot | complete, [docs/licence-review.md](docs/licence-review.md) |
| Findings log | every verified fact with date, check and source | running, [docs/findings.md](docs/findings.md) |
| Model sweep | every Arabic-capable TTS artefact, licence field, dialect claim, commercial verdict | 21 Dec, [docs/model-sweep.md](docs/model-sweep.md) |
| Benchmark harness | fixed test set, per-engine runners, CER/WER/RTF, per-dialect table | code complete, runs in progress |
| Egyptian fine-tune | Habibi-EGY + NileTTS, Colab notebook, samples | notebook ready, first run in progress |
| Voice cloning check | one reference voice, several engines, speaker similarity | code complete, run in progress |

Status labels are updated when results land. Nothing in the tables below is a claim until the run behind it is committed.

## Model survey

The survey covers Habibi-TTS, SILMA TTS v1, Chatterbox Multilingual V3, VoxCPM2 and its Arabic dialect adapters, KaniTTS Arabic, MOSS-TTS v1.5, Audar-TTS-V1-Flash, XTTS-v2, MMS-TTS-ara, Fish Speech S1-mini, Arabic-F5-TTS-v2 and Lahgtna.

Each entry records: parameter count, real dialect coverage, weights licence, whether commercial use is allowed, training data as stated by the publisher, and a link to the source. Where a publisher does not disclose the training data, the survey says so.

Key finding, verified per artefact: the commercially usable open models are SILMA v1 (Apache-2.0), Chatterbox V3 (MIT), VoxCPM2 base (Apache-2.0) and MOSS-TTS v1.5 (Apache-2.0), plus Audar under its custom licence. Every Habibi checkpoint declares **CC-BY-NC-SA-4.0** at the artefact level even though its README claims Apache-2.0 for five of them, and KaniTTS Arabic declares `other` while its card says Apache 2.0. Both are treated as non-commercial until the publishers confirm in writing.

## Benchmark

- **Test set:** 84 lines, 12 per variety, from the open Habibi benchmark (Apache-2.0 except the Saudi rows, which are CC-BY-NC-SA-4.0). Every line carries its source row and licence in `data/testset.jsonl`.
- **Metrics:** CER and WER from a single ASR pass, RTF from wall clock, failures counted, everything reported per dialect.
- **No pooled score.** The Arabic TTS Arena team showed in August 2026 that an overall Elo across dialects hid the differences that matter.

Results table lands in `results/results.md` after the first full run.

## Egyptian Cairene fine-tune

- **Base:** Habibi-EGY, CC-BY-NC-SA-4.0 at the artefact level (F5-TTS architecture).
- **Data:** NileTTS, 38.1 h Egyptian Cairene, Apache-2.0.
- **Recipe:** the Habibi authors' finetune path, learning rate 7.5e-5, bounded Colab runs with checkpoints, documented in [docs/finetune.md](docs/finetune.md).
- **Output licence:** CC-BY-NC-SA-4.0, inherited from the base. Non-commercial and share-alike: research and portfolio work, not a client-shippable model.

Samples land in `docs/results/` after the first run, with the CER of base versus fine-tuned on the same four lines.

## Commercial path

KemeTone (`Rabe3/kemetone`, Apache-2.0) is the only Egyptian Cairene base that can be sold, but its single voice is modelled on a real person. The sellable version is KemeTone fine-tuned on NileTTS speakers, whose audio is Apache-2.0. What that build needs, in order, with the two risky steps named: [docs/kemetone-plan.md](docs/kemetone-plan.md).

## Voice cloning

One reference voice, several engines, four Egyptian lines, speaker-embedding similarity plus a listening check: [docs/voice-cloning.md](docs/voice-cloning.md). The reference is a licensed corpus speaker by default; a personal recording can be swapped in with one argument.

## Licence review

[docs/licence-review.md](docs/licence-review.md) answers the question a client actually asks: can this be shipped? Short version: XTTS-v2, MMS-TTS, Fish Speech S1-mini, Arabic-F5-TTS-v2 and the VoxCPM2 Arabic adapters cannot be used for paid work; Habibi's Egyptian, Algerian, Iraqi, Moroccan and MSA checkpoints, SILMA v1, Chatterbox V3, VoxCPM2 base, KaniTTS and MOSS-TTS can.

## Findings log

Every verified fact lands in [docs/findings.md](docs/findings.md) as it is found: licences, dataset availability, model quirks, failed downloads. Newest first, with the source link.

## Repository structure

```
├── data/
│   └── testset.jsonl          # 84 fixed lines with source row and licence
├── docs/
│   ├── survey.md              # model survey, citations
│   ├── licence-review.md      # commercial-use review
│   ├── benchmark.md           # protocol and metrics
│   ├── finetune.md            # Egyptian fine-tune recipe
│   ├── voice-cloning.md       # cloning protocol and consent rules
│   └── results/               # audio samples and charts
├── notebooks/
│   ├── 01_egyptian_finetune_colab.ipynb
│   ├── 02_benchmark_colab.ipynb
│   └── 03_voice_cloning_colab.ipynb
├── scripts/
│   └── build_testset.py       # rebuilds data/testset.jsonl from the source dataset
└── src/ttsbench/
    ├── engines.py             # one adapter per model, licence declared
    ├── run.py                 # run one engine over the test set
    ├── report.py              # CER/WER scoring and the results table
    ├── cloning.py             # voice-cloning comparison
    ├── metrics.py             # Arabic normalisation, CER/WER
    └── testset.py             # test-set loader
```

## Run it on Colab

| Notebook | What it does |
|---|---|
| [01 Egyptian fine-tune](https://colab.research.google.com/github/elsayedelmandoh/arabic-multidialect-tts/blob/main/notebooks/01_egyptian_finetune_colab.ipynb) | fine-tunes Habibi-EGY on NileTTS, generates before/after samples, scores both |
| [02 Benchmark](https://colab.research.google.com/github/elsayedelmandoh/arabic-multidialect-tts/blob/main/notebooks/02_benchmark_colab.ipynb) | runs every engine over the fixed test set and builds the per-dialect table |
| [03 Voice cloning](https://colab.research.google.com/github/elsayedelmandoh/arabic-multidialect-tts/blob/main/notebooks/03_voice_cloning_colab.ipynb) | clones one reference voice across engines and scores speaker similarity |
| [04 KemeTone eval](https://colab.research.google.com/github/elsayedelmandoh/arabic-multidialect-tts/blob/main/notebooks/04_kemetone_eval_colab.ipynb) | the untouched Apache-2.0 Egyptian model on our Egyptian lines |
| [05 KemeTone fine-tune](https://colab.research.google.com/github/elsayedelmandoh/arabic-multidialect-tts/blob/main/notebooks/05_kemetone_finetune_colab.ipynb) | Kokoro/StyleTTS2 route: checkpoint conversion, G2P and vocab swaps with assertions, 50-clip dry run, then the full run |
| [06 Habibi 12-line eval](https://colab.research.google.com/github/elsayedelmandoh/arabic-multidialect-tts/blob/main/notebooks/06_habibi_12lines_colab.ipynb) | scores the Habibi fine-tune on the 12 Egyptian lines of the fixed test set |
| [07 Commercial sample run](https://colab.research.google.com/github/elsayedelmandoh/arabic-multidialect-tts/blob/main/notebooks/07_commercial_sample_run_colab.ipynb) | KemeTone vs a permissive model cloning a NileTTS speaker, with the licence chain printed |

Pick a T4 GPU runtime, then `Runtime > Run all`.

## Quick start

```bash
pip install -e .
python scripts/build_testset.py --per-variety 12 --out data/testset.jsonl
python -m ttsbench.run --engine habibi_egy --testset data/testset.jsonl \
  --out runs/habibi_egy --ref-audio refs/ref_egy.wav --ref-text refs/ref_egy.txt
python -m ttsbench.report --runs runs --out results
```

The engines need a GPU; the notebooks are set up for a free Colab T4.

## Licence

Code: MIT. Test-set text: Apache-2.0 except the Saudi rows, which are CC-BY-NC-SA-4.0 (they derive from SADA); the licence is recorded per line. Fine-tuned weights: CC-BY-NC-SA-4.0, inherited from the Habibi-EGY base.

## Author

**Elsayed Elmandoh** — NLP/LLM Engineer

- Website: https://elsayedelmandoh.github.io/
- GitHub: https://github.com/elsayedelmandoh
- LinkedIn: https://www.linkedin.com/in/elsayed-elmandoh-b5849a1b8/
