# Benchmark protocol

## What is measured

One fixed test set, every engine, identical lines and identical reference voice. Per dialect, not pooled: an overall average hides exactly the differences this benchmark exists to show (the Arabic TTS Arena team documented that failure in their own leaderboard in August 2026, https://huggingface.co/blog/Navid-AI/arena-integrity).

**Test set.** `data/testset.jsonl`, 84 lines: 12 per variety for MSA, EGY, SAU, UAE, ALG, IRQ, MAR. Text comes from the open Habibi benchmark **dataset** (`SWivid/Habibi`: Apache-2.0 except the SAU subset, which is CC-BY-NC-SA-4.0 because it derives from SADA). That dataset licence is separate from the Habibi **model weights**, which declare CC-BY-NC-SA-4.0 for every checkpoint. Lines were filtered for TTS suitability: Arabic script only, no digits or Latin, 5-20 words, no ASR stutter, de-duplicated. Every record carries its source row and licence, so the data can be audited line by line.

**Why not 21 dialects.** No open corpus today provides redistributable, dialect-authentic text for all 21 Arabic varieties. Habibi's open benchmark covers 7; the 17-dialect VoxCPM2 manifest is gated and CC-BY-NC-SA; MADAR's 25-city corpus needs a research agreement. Inventing dialect text would invalidate the benchmark, so the set covers what can be cited and the gap is stated rather than filled with guesses. Expanding it is a data-licensing task, not a coding task.

**Source caveats, stated rather than hidden.**
- The Habibi ALG subset is built from broadcast material and includes segments by Levantine speakers (for example a Syrian TV interview); the dialect label follows the source corpus, not a per-line verification.
- The SAU subset is conversational and keeps fillers and false starts that survived filtering.
- Short fragments are allowed: TTS is often asked to read a phrase, not a paragraph.
- Filtering removed ASR stutters, filler markers, cut-off words, dangling connectors and near-duplicates (token Jaccard above 0.7 within a variety).

**Reference voice.** One Egyptian speaker from the Habibi benchmark dataset (Apache-2.0 for the Egyptian subset), held out from training. Same clip for every engine so differences come from the model.

## Objective metrics

| Metric | What it means | How |
|---|---|---|
| CER | character error rate between the test line and the ASR transcript of the generated audio | faster-whisper `small`, Arabic, after diacritic/punctuation normalisation (`src/ttsbench/metrics.py`) |
| WER | same at word level | same pass |
| RTF | seconds of compute per second of audio | wall clock in `run.py` |
| Failures | clips the engine could not produce | recorded, counted, never dropped |

CER measures intelligibility as heard by that ASR model. It is not a quality score: a robotic voice can have low CER and still be unpleasant. That is why the human protocol exists.

## Human listening protocol

Round 1 (current): one listener, the repository author, Egyptian Arabic native. For each variety, the listener hears the same line from each engine in random order, blind to which engine, and scores three things on a 1-5 scale: intelligibility, dialect authenticity (does it sound like that dialect, not MSA read with an accent), and naturalness. Plus a preference pick per line.

Round 2 (when more listeners exist): three or more native listeners per dialect group, same blind randomised order, report mean and spread. The protocol is written so extra listeners can be added without changing the harness: results are stored per listener in `results/human/<listener>.csv` and aggregated by `scripts/aggregate_human.py`.

**Dialect authenticity needs a native ear per dialect.** One Egyptian listener can judge EGY and MSA; judging Gulf, Iraqi, Algerian or Moroccan authenticity without native speakers would be a guess. Until native listeners are added, authenticity is reported only for the varieties the listener speaks, and the rest are marked "not rated".

## Reproducing

```bash
python -m ttsbench.run --engine habibi_egy --testset data/testset.jsonl \
  --out runs/habibi_egy --ref-audio refs/ref_egy.wav --ref-text refs/ref_egy.txt
python -m ttsbench.report --runs runs --out results --asr small
```

Or run `notebooks/02_benchmark_colab.ipynb` on a free Colab T4.

## Reporting rules

1. Every model appears with its licence and a commercial-use flag; a non-commercial model is never presented as a client option.
2. Bad numbers stay in the table. A model that fails on Maghrebi is a finding.
3. No pooled score across dialects.
4. Numbers are reported with the ASR model that produced them.
