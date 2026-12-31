# Arabic Multi-Dialect TTS

An open, honest evaluation of Arabic text-to-speech: which models exist, which dialects they actually speak, what their licences allow, how they score on the same fixed test set, and what happened when one of them was fine-tuned on Egyptian Cairene speech.

Most Arabic TTS comparisons hide the licence, so the winner cannot be shipped, or pool the dialects, so the one you care about disappears. This repository does neither.

## Table of contents

- [Overview](#overview)
- [Model landscape](#model-landscape)
- [Picks per dialect](#picks-per-dialect)
- [Dialect coverage](#dialect-coverage)
- [Licensing traps](#licensing-traps)
- [Results so far](#results-so-far)
- [Egyptian against MSA, the same sentences](#egyptian-against-msa-the-same-sentences)
- [Sample pack](#sample-pack)
- [Status](#status)
- [What is in the repository](#what-is-in-the-repository)
- [Run it on Colab](#run-it-on-colab)
- [Repository structure](#repository-structure)
- [Scope and what is not verified](#scope-and-what-is-not-verified)
- [Licence](#licence)
- [Author](#author)

## Overview

Three questions, answered with sources instead of claims:

1. **Which models can speak Arabic, and what dialect does each really cover?** A systematic sweep of 30+ artefacts, licences read from the weights repository itself: [docs/model-sweep.md](docs/model-sweep.md).
2. **How do they compare on the same lines?** A fixed test set of 84 lines across MSA, Egyptian, Saudi, Emirati, Algerian, Iraqi and Moroccan, one reference voice, per-dialect CER/WER/RTF: [docs/benchmark.md](docs/benchmark.md).
3. **Can a fine-tune improve Egyptian Arabic?** One was run, documented and scored. It made things worse, and that result is below rather than buried: [docs/finetune.md](docs/finetune.md).

The honest headline: **no open model covers all 21 Arabic varieties**, and the models with the best dialect coverage are the ones whose licences forbid client work.

Where the work stands right now, in one screen and written for someone picking it up cold, is kept with the project's working notes outside this repository.

## Model landscape

Licence read from the weights repository's own field, not from card prose. Full table, per checkpoint, with the "could not verify" column: [docs/model-sweep.md](docs/model-sweep.md).

| Model | Checkpoint | Dialects claimed | Weights licence | Commercial | Runs on |
|---|---|---|---|---|---|
| KemeTone (`Rabe3/kemetone`) | `kemetone.pth`, 81.8M | Egyptian Cairene | Apache-2.0 | Yes (voice rights separate) | CPU or GPU |
| Habibi-TTS (`SWivid/Habibi-TTS`) | `Specialized/EGY`, `ALG`, `IRQ`, `MAR`, `MSA`, `SAU`, `UAE`, `Unified` | 12 dialect IDs | Unified, SAU, UAE: CC-BY-NC-SA-4.0; ALG, EGY, IRQ, MAR, MSA: Apache-2.0 declared by the authors | EGY and MSA declared yes, on written confirmation; SAU, UAE, Unified no | GPU |
| `oddadmix/chatterbox-egyptian-v0` | Chatterbox fine-tune | Egyptian | MIT | Yes | GPU |
| `oddadmix/tiny-voca-neural-egyptian-code-switching` | `tiny-voca-neural-egyptian-code-switching.pt`, 5.73M | Egyptian, code-switching | Apache-2.0 | Yes | **CPU** |
| `oddadmix/tiny-voca-neural-levantine-code-switching` | `tiny-voca-neural-levantine-code-switching.pt`, 5.73M | Levantine mix (SY/LB/JO/PS) | Apache-2.0 | Yes | **CPU** |
| `oddadmix/tiny-voca-neural-saudi-code-switching` | `tiny-voca-neural-saudi-code-switching.pt`, 5.73M | Saudi, code-switching | Apache-2.0 | Yes | **CPU** |
| `oddadmix/lahgtna-chatterbox-v1` | Chatterbox fine-tune | EG, SA, MA, IQ | MIT | Yes | GPU |
| `AliAbdallah/egyptian-arabic-tts-chatterbox` | Chatterbox fine-tune | Egyptian | Apache-2.0 | Yes | GPU |
| `ehabnegm/lahgtna-omnivoice-egyptian` | OmniVoice fine-tune | Egyptian | Apache-2.0 | Yes | GPU |
| `oddadmix/tiny-voca-neural-egyptian-code-switching` | 18M | Egyptian, code-switching | Apache-2.0 | Yes | CPU |
| `oddadmix/Nabra-82M-v0.1` | `kokoro_arabic.pth` | MSA | Apache-2.0 | Yes | CPU or GPU |
| `NAMAA-Space/NAMAA-Saudi-TTS` | Chatterbox-based | Saudi | MIT | Yes | GPU |
| `NAMAA-Space/NAMAA-Saudi-TTS-V2` |, | Saudi | CC-BY-NC-SA-4.0 | No | GPU |
| `tokenaii/Replica-Harf-EG`, `-SA`, `-SY` | OmniVoice-based | Egyptian, Saudi, Syrian | Custom, non-commercial | No | GPU |
| `oddadmix/lahgtna-omnivoice-v2` | OmniVoice fine-tune | 13 dialects | None declared | No | GPU |
| `gijl/level-tts-ar` |, | Arabic, unspecified | None declared | No | GPU |
| SILMA (`silma-ai/silma-tts`) | 150M | MSA + English | Apache-2.0 | Yes | GPU |
| VoxCPM2 (`openbmb/VoxCPM2`) | 2B | Arabic, 30 languages | Apache-2.0 | Yes | GPU |
| MOSS-TTS v1.5 (`OpenMOSS-Team/MOSS-TTS-v1.5`) | 8B family | Arabic, 31 languages | Apache-2.0 | Yes | GPU |
| Chatterbox Multilingual V3 (`ResembleAI/chatterbox`) | 0.5B | Arabic, 21 languages | MIT | Yes | GPU |
| XTTS-v2 (`coqui/XTTS-v2`) | 0.5B | Arabic (MSA in practice) | CPML 1.0.0 | No (outputs included) | GPU |
| MMS-TTS Arabic (`facebook/mms-tts-ara`) | VITS | MSA, one speaker | CC-BY-NC-4.0 | No | CPU or GPU |
| Microsoft Edge read-aloud (`edge-tts`) | no weights | ar-EG, ar-SA, ar-SY, ar-JO, ar-AE | Service terms, not a model licence | No | none |

## Picks per dialect

Which dialects can actually be delivered today, dialect by dialect, with the licence and the blocker on each: [docs/dialect-coverage.md](docs/dialect-coverage.md).

- **Egyptian:** KemeTone, Apache-2.0 exactly as its [card](https://huggingface.co/Rabe3/kemetone) states it, no training needed. The weights are usable on that licence. Its single voice is modelled on a real person whom the card does not name, and the card's Responsible use section sets conditions on use rather than granting consent, so the voice needs its own permission.
- **Egyptian, when the voice must come from licensed audio:** `oddadmix/chatterbox-egyptian-v0` (MIT) or `AliAbdallah/egyptian-arabic-tts-chatterbox` (Apache-2.0) cloning a NileTTS speaker (Apache-2.0 audio).
- **Saudi:** `NAMAA-Space/NAMAA-Saudi-TTS` v1 (MIT). Version 2 is non-commercial.
- **MSA:** SILMA v1 or VoxCPM2, both Apache-2.0.
- **Levantine:** `oddadmix/tiny-voca-neural-levantine-code-switching` (Apache-2.0, CPU), a mix over Syrian, Lebanese, Jordanian and Palestinian forms together rather than one country's accent, measured at 0.0657 CER over the six business beats. The Syrian model with real quality, `tokenaii/Replica-Harf-SY`, stays out: it is explicitly non-commercial.
- **Iraqi, Moroccan, Algerian:** Habibi covers them and the authors declare Apache-2.0 for those checkpoints, but there is no licence file inside the checkpoint folders, so nothing goes to a client until the grant is confirmed in writing.

## Licensing traps

The most useful part of the sweep, because each of these looks usable until the licence is read:

- **`tokenaii/Replica-Harf` is non-commercial despite 481,000 downloads** on the Egyptian checkpoint alone. Its `license_name` is literally `tokenai-custom-non-commercial`.
- **Habibi's card declares Apache-2.0** for ALG, EGY, IRQ, MAR and MSA, and CC-BY-NC-SA-4.0 for the unified, SAU and UAE checkpoints, while the repository metadata field is a blanket `cc-by-nc-sa-4.0` with **no per-checkpoint LICENSE file**. The per-checkpoint statement is the grant and the blanket field does not erase it; what a client needs is that grant in writing, plus a look at the EGY training data, where MASC-EGY is CC-BY-NC and MGB-3 is YouTube with rights unstated.
- **`oddadmix/lahgtna-omnivoice-v2` and `gijl/level-tts-ar` declare no licence at all**, which means all rights reserved, not "free".
- **NAMAA Saudi TTS v1 is MIT, v2 is CC-BY-NC-SA.** Same family, opposite verdicts.
- **An unlicensed base taints every fine-tune built on it.** `k2-fsa/OmniVoice` has no licence field, so the OmniVoice fine-tunes above cannot be assumed usable on the strength of their own label alone.
- **A permissive field on non-commercial data is not permission.** The VoxCPM2 Arabic adapters declare Apache-2.0 while their training set is CC-BY-NC-SA and their own serving wrapper says non-commercial.

## Results so far

The Egyptian fine-tune ran on four Egyptian lines with a held-out reference voice, scored by the same ASR used across the benchmark. It made the model worse:

| Model | CER on 4 Egyptian lines |
|---|---|
| Habibi-EGY, base | **5.6%** |
| Habibi-EGY, fine-tuned on NileTTS | **8.8%** |

![CER before and after the Egyptian fine-tune](docs/results/cer_finetune_vs_base.png)

Two speakers in NileTTS, a small update budget on a free T4, and a model that already handled Egyptian are the likely reasons. The number is reported as it came out, and the commercial path moved to models that are both Egyptian and permissively licensed rather than to more Habibi training.

### Commercial models on the 12 Egyptian lines

Same fixed Egyptian lines, same harness, one ASR pass (`faster-whisper small`, int8 on CPU). These are the first measured numbers for the models whose weights licence allows client work:

| Engine | Voice | Licence | CER | WER |
|---|---|---|---|---|
| Microsoft Edge `ar-EG-ShakirNeural` | male | service terms, baseline only | **6.4%** | 22.8% |
| Microsoft Edge `ar-EG-SalmaNeural` | female | service terms, baseline only | **8.3%** | 24.0% |
| `oddadmix/tiny-voca-neural-egyptian-code-switching` | female | Apache-2.0 | 11.7% | 32.7% |
| `oddadmix/tiny-voca-neural-egyptian-code-switching` | male | Apache-2.0 | 11.9% | 31.7% |

Read it plainly. On Egyptian, the free Microsoft baseline is more intelligible than the open CPU model, and neither reaches the 5.6% that base Habibi scored, though that figure came from four lines and these come from twelve, so the two are not directly comparable. The tiny-voca model is a 5.73M-parameter model that runs at 0.03 real time on one CPU thread; the baseline is a Microsoft service and cannot be shipped as a product voice. Both facts are in the table because both matter.

Twelve lines is not a benchmark: one unusual line moves a row by a point or two. KemeTone measured **15.05%** CER on the same twelve lines in the Kaggle cuda float16 pass, which is the figure to quote because it is the one anyone can re-run; the same clips scored 13.98% on a Colab CPU int8 pass and 14.28% on a rescore, so the spread is the ASR pass rather than the audio. A diacritised pass gave 11.10% and is still pending a settled run. The two MIT Chatterbox fine-tunes are measured too, and both are worse: `chatterbox-egyptian-v0` 20.90% and `lahgtna-chatterbox-v1` 29.52% mean CER on the same twelve lines, against KemeTone's 13.98%. Both were grafted onto stock chatterbox with one s3gen tensor falling back to the stock value and speak in the stock default voice, so those are the fine-tunes' acoustic weights rather than their packaged pipelines. A full inventory of every measured number, with its set and its audio, is in [docs/results/README.md](docs/results/README.md).

### Saudi and Sudanese on 26 fixed lines

Two sets of 26 business lines, written for this evaluation, the same beats in both. On those 26 fixed lines the Saudi tiny-voca voice (`a000`) scores about **6%** strict CER: 5.17% on the CPU round, 6.09% under `large-v3`, and up to 6.84% on a second machine, with the numeric-aware reading between 2.39% and 3.29%. Same 26 lines, same clips; the spread is machine and scorer variation, not an unstable number. Every 26-line row below was scored with the repository's `faster-whisper small` scorer, and the Saudi rows were re-scored on the same clips with a `large-v3` cross-check:

| Dialect | Engine | Licence | Lines | Scorer | CER (strict) | CER (numeric-aware) | Worst line |
|---|---|---|---|---|---|---|---|
| Saudi | tiny-voca `a000` | Apache-2.0 | 26 | large-v3 | **6.09%** | 3.29% | SAU-26-19 31.82% |
| Saudi | tiny-voca `a000` | Apache-2.0 | 26 | small | 6.84% | 6.87% | SAU-26-19 27.27% |
| Saudi | NAMAA-Saudi-TTS v1 | MIT | 26 | large-v3 | **9.37%** | 6.23% | SAU-26-09 35.71% |
| Saudi | NAMAA-Saudi-TTS v1 | MIT | 26 | small | 19.47% | 17.54% | SAU-26-09 42.86% |
| Sudanese | sudanese-chatterbox, voice spk08 | MIT | 22 | large-v3 | **23.19%** | 20.62% | SUD-26-21 151.11% |
| Sudanese | sudanese-chatterbox, voice spk08 | MIT | 22 | small | 32.22% | 30.50% | SUD-26-21 151.11% |

Read it plainly. On the Saudi CPU voice the two scorers agree to within a point on the strict reading, 6.84% against 6.09%, so the recogniser does not inflate that voice. On the numeric-aware reading they part by a factor of two, 6.87% against 3.29%, because `large-v3` writes numbers as numerals, the strict normalisation deletes digits, and the price and duration lines are charged in opposite directions under the two readings. On the NAMAA voice the gap is a factor of two on the strict reading itself, 19.47% against 9.37%. So the strict figure under `large-v3` is the fairer one to quote for both Saudi engines, with the numeric-aware figure beside it, and `a000` at 6.09% strict and 3.29% numeric is ahead of NAMAA at 9.37%, so `a000` stays the Saudi recommendation and NAMAA is recorded as tried and worse. The 5.17% from the CPU round is the same voice under the same scorer on a different machine, which is a 1.7-point band in the int8 transcription rather than a different result. The Sudanese figure covers 22 of the 26 lines: four clips fail in synthesis on that runtime with a CUDA assert, and one scored line is a recogniser hallucination whose CER is above 1, which is why its worst line reads 151%. With that line excluded the Sudanese mean is 17.10% under large-v3. The method, the per-line tables and every failure are in [docs/round2-saudi-sudanese.md](docs/round2-saudi-sudanese.md).

### Levantine

No Levantine lines exist in the fixed test set, so there is no benchmark number. The six-beat business set is the closest thing: mean CER **0.0657**, per line .0250 / .1364 / .0208 / .2121 / .0000 / .0000, so two lines came back word perfect and one line carries most of the mean. Three earlier Levantine sentences written for a demo scored 0.0% to 13.5% CER with the same ASR, which is a sanity check that the audio is intelligible, not a result.

The reason that number is where it is matters more than the number. This engine diacritises its own input: its front end vowels Levantine runs with CATT (Apache-2.0, ONNX) before applying Arabic pronunciation rules, so it never sees undiacritised Arabic. It scored 0.0657 against the Emirati piper's 0.2705 on the same six beats with the same harness. The controlled test came later, on the Emirati build: the same six beats, the same voice, the same harness, with the text vowelled first, and the error fell **39%**, from 27.05% to 16.49%. The voweller used there is MSA and classical Arabic trained, so part of the gain is given back on Gulf text and one line got worse; [docs/findings.md](docs/findings.md) carries the numbers, the flaw and the counter-evidence. The same applies to the Saudi line below: demo lines, not benchmark rows. The model is `oddadmix/tiny-voca-neural-levantine-code-switching` (Apache-2.0, 5.73M parameters, CPU, two synthetic voices), and it is the first Levantine option in this sweep whose licence allows a paid deliverable. The Saudi sibling, `oddadmix/tiny-voca-neural-saudi-code-switching` (Apache-2.0, CPU), scored 2.9% and 4.3% CER on one Saudi demo line in its two voices.

### Listen

| File | Dialect | Model |
|---|---|---|
| [`levantine_male_line1.wav`](docs/results/levantine_male_line1.wav) | Levantine, male | tiny-voca Levantine, Apache-2.0 |
| [`levantine_female_line1.wav`](docs/results/levantine_female_line1.wav) | Levantine, female | tiny-voca Levantine, Apache-2.0 |
| [`levantine_male_line3.wav`](docs/results/levantine_male_line3.wav) | Levantine, male | tiny-voca Levantine, Apache-2.0 |
| [`levantine.mp3`](docs/results/levantine.mp3) | Levantine, female | tiny-voca Levantine, Apache-2.0, six-beat sample |
| [`saudi_female_line1.wav`](docs/results/saudi_female_line1.wav) | Saudi, female | tiny-voca Saudi, Apache-2.0 |
| [`egyptian_kemetone.mp3`](docs/results/egyptian_kemetone.mp3) | Egyptian | KemeTone, Apache-2.0, GPU run |
| [`msa_silma.mp3`](docs/results/msa_silma.mp3) | MSA | SILMA, Apache-2.0, GPU run |
| [`emirati.mp3`](docs/results/emirati.mp3) | Emirati | vadimbelsky Emirati piper, MIT, CPU, no vowelling. The pack entry |
| [`emirati_diacritised.mp3`](docs/results/emirati_diacritised.mp3) | Emirati | the same voice and lines with the text vowelled first. The controlled test, not a pack file |
| [`msa_nabra.mp3`](docs/results/msa_nabra.mp3) | MSA | Nabra-82M-v0.1, Apache-2.0, six-beat sample. The pack entry |
| [`egyptian_kemetone6.mp3`](docs/results/egyptian_kemetone6.mp3) | Egyptian | KemeTone, Apache-2.0, six-beat sample |
| [`msa_silma6.mp3`](docs/results/msa_silma6.mp3) | MSA | SILMA, Apache-2.0, reference-cloned voice. Higher accuracy, not the pack entry |

Every file in the folder, with the set it was measured on, is listed in [docs/results/README.md](docs/results/README.md).

Every file was transcribed back with `faster-whisper small` to confirm it is intelligible speech before it was committed. The Egyptian KemeTone sample (20.4 s) and the MSA SILMA sample (23.4 s) both come back as the script they were given, near verbatim.

### What is not measured, and why

The two MIT Chatterbox fine-tunes are scored, but not on their own pipelines. Their `from_local` fails against the `chatterbox` 0.1.7 wheel, whose S3Gen is older than the one they were trained with, so each was grafted onto stock `ResembleAI/chatterbox` with exactly one s3gen tensor falling back to the stock value and speaks in the stock default voice. Pinning `chatterbox-tts` to the version each was trained against would give the real pipeline and could change the numbers; that re-run is the first item on the next-actions list.

KemeTone was also run on a CPU here and produced no intelligible speech: every line, including a diacritised sentence from the model's own example script, came back from the ASR as an empty transcript. The cause was the local espeak-ng and phonemiser path, not the weights, and the GPU run settles it: the 20.4 s Egyptian sample above transcribes almost verbatim, and the twelve-line Colab pass gives 13.98% CER.

## Egyptian against MSA, the same sentences

Two files, one comparison: a scene brief and its line of dialogue, read in Egyptian Cairene Arabic and in Modern Standard Arabic by two Apache-2.0 models with synthetic voices. Same five sentences, same export settings, same loudness, so the only variable is the variety: [docs/comparison-egyptian-msa.md](docs/comparison-egyptian-msa.md).

| File | Variety | Duration | Engine | Licence | Real person or synthetic | Verdict |
|---|---|---|---|---|---|---|
| `comparison_egyptian_cairene.mp3` | Egyptian, Cairene | 22.6 s | `oddadmix/tiny-voca-neural-egyptian-code-switching` | Apache-2.0 | Synthetic, trained from scratch on synthetic speech | Cleared for client delivery |
| `comparison_msa.mp3` | Modern Standard Arabic | 24.1 s | `oddadmix/tiny-voca-arabic-v2.1` | Apache-2.0 | Synthetic, trained from scratch | Cleared for client delivery |

Neither file is a synthetic stand-in for a human voice: no real speaker, no reference clip and no consent question sits in the chain for either. **Listeners should be told the audio is generated.** Both voices are synthetic, and the Egyptian engine's card asks for that disclosure; it travels with both files. The one setting that differs between them is generation speed, 1.0 for Egyptian and 1.2 for MSA, because at its own pacing the MSA voice runs 29.5 s on the same sentences; the reason and the exact settings are in [docs/comparison-egyptian-msa.md](docs/comparison-egyptian-msa.md).

## Sample pack

Six dialects, the same six business beats each, one file each, 19 to 30 seconds, 64 kbps mono 24 kHz. **This pack is internal measurement and does not go to a buyer.** Six sentences per dialect shows that an engine runs; it does not show that the voice is good enough to ship, and what a client hears is the two-file comparison above. The pack is kept as the record of what six engines did on the same six beats. What each file is matters as much as how it scores, so the provenance of every voice sits beside its row: [docs/sample-pack.md](docs/sample-pack.md).

| Dialect | File | Duration | Mean CER | Voice, and what has to be cleared |
|---|---|---|---|---|
| Egyptian | [`egyptian_kemetone6.mp3`](docs/results/egyptian_kemetone6.mp3) | 29.6 s | **.1248** | KemeTone, Apache-2.0 as its card states. Voice modelled on a real person the card does not name; its Responsible use conditions are quoted in the pack record. |
| MSA | [`msa_nabra.mp3`](docs/results/msa_nabra.mp3) | 26.5 s | **.1132** | Nabra's own single speaker (`af_msa`), Apache-2.0. The card does not say whether that voice is a real person or synthetic. The pack entry. |
| Saudi | [`saudi_namaa.mp3`](docs/results/saudi_namaa.mp3) | 19.4 s | **.0913** | NAMAA's prosody on chatterbox's default speaker, MIT. That speaker's identity and consent are not stated by the model we load. |
| Levantine | [`levantine.mp3`](docs/results/levantine.mp3) | 26.1 s | **.0657** | tiny-voca Levantine, Apache-2.0, its own synthetic speaker, no real person in the chain. One file for a four-country mix, not a per-country accent. |
| Emirati | [`emirati.mp3`](docs/results/emirati.mp3) | 25.8 s | **.2705** | Piper, MIT, not cloned at inference. The training voice's provenance is unknown to us. No vowelling. |
| Sudanese | [`sudanese6.mp3`](docs/results/sudanese6.mp3) | 21.6 s | **.1525** | Sudanese Chatterbox, MIT, T3 fine-tune, speaking in chatterbox's default speaker. That speaker's identity and consent are not stated by the model we load. |

Each CER is a **ceiling**, the highest of four measurements of the same audio, with the spread in [docs/sample-pack.md](docs/sample-pack.md).

Two questions, two answers. On **licences** nothing external has to be cleared: three files are Apache-2.0 and three are MIT. On **voices** only Levantine is accounted for, trained from scratch on synthetic speech; MSA ships a voicepack whose origin the card does not state; and Egyptian, Emirati, Saudi and Sudanese rest on voices whose identity and consent are not stated in anything we hold. The reference-cloned voice is not in the pack. That last choice cost 2.4 times in accuracy on MSA: SILMA scored .043 on the same six beats and its voice is cloned from a reference clip with no speaker, dataset or consent stated, so the pack carries Nabra at .1044 instead. The worse number is the deliberate one, and it is written down rather than left for a reader to find.

## Status

The short, dated version of what is done, in flight, blocked and next is kept with the project's working notes outside this repository.

## What is in the repository

| Part | What it does | Status |
|---|---|---|
| Model sweep | 30+ Arabic-capable TTS artefacts, licence at the artefact level | complete, [docs/model-sweep.md](docs/model-sweep.md) |
| Model survey | deeper notes on 16 models: data, coverage, sources | complete, [docs/survey.md](docs/survey.md) |
| Licence review | what can be shipped to a paying client and what cannot | complete |
| Benchmark harness | fixed test set, per-engine runners, CER/WER/RTF, per-dialect table | code complete, Egyptian measured, other dialects pending |
| Egyptian fine-tune | Habibi-EGY on NileTTS, scored | run, did not help |
| Voice cloning | one reference voice, several engines, speaker similarity | code complete, run pending |
| Findings log | every verified fact with date, check and source | running, [docs/findings.md](docs/findings.md) |
| Round 2, 26 lines | Saudi measured on 26 fixed lines, five configurations, both scorers; Sudanese measured on the same set on a GPU, with a large-v3 cross-check on both | Saudi done, Sudanese measured (22 of 26 clips on the Kaggle stack), [docs/round2-saudi-sudanese.md](docs/round2-saudi-sudanese.md) |

## Run it on Colab

| Notebook | What it runs | Runtime |
|---|---|---|
| [01 Egyptian fine-tune](https://colab.research.google.com/github/elsayedelmandoh/arabic-multidialect-tts/blob/main/notebooks/01_egyptian_finetune_colab.ipynb) | fine-tunes Habibi-EGY on NileTTS, generates before/after samples, scores both | T4, 45-75 min |
| [02 Benchmark](https://colab.research.google.com/github/elsayedelmandoh/arabic-multidialect-tts/blob/main/notebooks/02_benchmark_colab.ipynb) | runs every engine over the fixed test set and builds the per-dialect table | T4, 60-120 min |
| [03 Voice cloning](https://colab.research.google.com/github/elsayedelmandoh/arabic-multidialect-tts/blob/main/notebooks/03_voice_cloning_colab.ipynb) | clones one reference voice across engines and scores speaker similarity | T4, about 20 min |
| [04 KemeTone eval](https://colab.research.google.com/github/elsayedelmandoh/arabic-multidialect-tts/blob/main/notebooks/04_kemetone_eval_colab.ipynb) | the untouched Apache-2.0 Egyptian model on our Egyptian lines | T4, about 10 min |
| [05 KemeTone fine-tune](https://colab.research.google.com/github/elsayedelmandoh/arabic-multidialect-tts/blob/main/notebooks/05_kemetone_finetune_colab.ipynb) | Kokoro/StyleTTS2 route with checkpoint, vocab and G2P assertions, then a bounded run | T4, bounded at 150 min |
| [06 Habibi 12-line eval](https://colab.research.google.com/github/elsayedelmandoh/arabic-multidialect-tts/blob/main/notebooks/06_habibi_12lines_colab.ipynb) | scores the Habibi fine-tune on the 12 Egyptian lines of the fixed test set | T4, about 20 min, after notebook 01 |
| [07 Commercial sample run](https://colab.research.google.com/github/elsayedelmandoh/arabic-multidialect-tts/blob/main/notebooks/07_commercial_sample_run_colab.ipynb) | KemeTone against a permissive model cloning a NileTTS speaker, with licence chains printed | T4, about 20 min |
| [08 Chatterbox Egyptian](https://colab.research.google.com/github/elsayedelmandoh/arabic-multidialect-tts/blob/main/notebooks/08_chatterbox_egyptian_colab.ipynb) | the two MIT Chatterbox fine-tunes on the 12 Egyptian lines, no reference clip, scored with the benchmark ASR | T4, about 15 min |
| [09 Round 2, Saudi and Sudanese](https://colab.research.google.com/github/elsayedelmandoh/arabic-multidialect-tts/blob/main/notebooks/09_round2_saudi_sudanese_colab.ipynb) | the 26-line round-2 sets: NAMAA v1 on Saudi, the Sudanese fine-tune with its four shipped voices A/B'd on six lines first, same scorer | T4, about 25-40 min |

Pick a T4 GPU runtime, then `Runtime > Run all`. Figures marked "about" are estimates for a free T4; the others are the bounds the notebooks themselves enforce.

## Repository structure

```
├── data/
│   └── testset.jsonl          # 84 fixed lines with source row and licence
├── docs/
│   ├── model-sweep.md         # every Arabic-capable artefact, licence, verdict
│   ├── survey.md              # deeper model notes with sources
│   ├── benchmark.md           # protocol and metrics
│   ├── finetune.md            # Egyptian fine-tune recipe and result
│   ├── kemetone-plan.md       # commercial path on KemeTone
│   ├── diacritisation.md      # diacritiser options and limits
│   ├── voice-cloning.md       # cloning protocol and consent rules
│   ├── findings.md            # running log of verified facts
│   ├── sample-pack.md         # the six-dialect pack, with per-voice provenance
│   ├── comparison-egyptian-msa.md  # Egyptian against MSA on the same five sentences
│   └── results/               # audio samples and charts
├── notebooks/                 # 01-08, Colab-ready
├── scripts/                   # test-set builder, charts, listening sheet, ingest
├── src/ttsbench/              # engines, runners, metrics, reporting
└── tests/                     # unit and end-to-end smoke tests
```

## Scope and what is not verified

- 30+ artefacts checked directly at the Hugging Face API; licence read from the weights repository's field, with `license_name` where the field is `other`.
- **Not verified:** written confirmation of Habibi's per-checkpoint grant (the card states it, no licence file exists), the full text of the tokenaii custom licence (no link on the repo), Microsoft Edge TTS commercial terms (not read in full), and every number in this repository except the four Habibi lines above.
- The test set covers 7 varieties, not 21. Redistributable dialect-authentic text exists for those seven; the rest would need gated or restricted corpora, and inventing dialect text would invalidate the benchmark.
- No model in this repository is described as trained from scratch. The Egyptian work is a documented fine-tune of an existing checkpoint on licensed data.

## Licence

Code: MIT. Test-set text: Apache-2.0 except the Saudi rows, which are CC-BY-NC-SA-4.0 (they derive from SADA); the licence is recorded per line. Fine-tuned weights: Apache-2.0 on the authors' declaration for the Habibi-EGY checkpoint once the written confirmation is in hand, and published as a research artefact until then.

## Author

**Elsayed Elmandoh**, NLP/LLM Engineer

- Website: https://elsayedelmandoh.github.io/
- GitHub: https://github.com/elsayedelmandoh
- LinkedIn: https://www.linkedin.com/in/elsayed-elmandoh-b5849a1b8/
