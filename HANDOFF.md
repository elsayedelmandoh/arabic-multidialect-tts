# Handoff

What this repository holds, what the deliverable is, what the numbers are, and what comes next. Written to be read cold.

## Where the work stands

The repository answers three questions with sources instead of claims: which Arabic TTS models exist and what dialect each covers ([docs/model-sweep.md](docs/model-sweep.md)), how they score on the same fixed lines ([docs/benchmark.md](docs/benchmark.md)), and whether a fine-tune improved Egyptian ([docs/finetune.md](docs/finetune.md), it did not).

The deliverable a client hears is now two files, not six. The six-dialect pack is kept as internal measurement. Everything below is in the repository with the audio that produced it.

## The deliverable: Egyptian Cairene against MSA

Two files, the same five sentences, a scene brief and the line of dialogue inside it, so the only variable between them is the variety.

| File | Variety | Duration | Engine | Licence | Voice | Verdict |
|---|---|---|---|---|---|---|
| `docs/results/comparison_egyptian_cairene.mp3` | Egyptian, Cairene | 22.6 s | `oddadmix/tiny-voca-neural-egyptian-code-switching` | Apache-2.0 | `arzcs_female`, synthetic | Cleared for client delivery |
| `docs/results/comparison_msa.mp3` | Modern Standard Arabic | 24.1 s | `oddadmix/tiny-voca-arabic-v2.1` | Apache-2.0 | `a000`, synthetic | Cleared for client delivery |

Both engines were trained from scratch and neither carries a real speaker, a reference clip or a consent question. Listeners should be told the audio is generated; the Egyptian card asks for that disclosure and it travels with both files.

Settings are identical on both: 24 kHz mono, mp3 CBR 64 kbps, ends trimmed below -40 dBFS, active RMS -20.0 dBFS measured on the speech, peaks -1.41 and -5.96 dBFS. One setting differs: the MSA file is generated at speed 1.2, because at its own pacing the same five sentences run 29.5 s against 22.7 s for the Egyptian voice.

The record, with the sentences in both varieties, the measurements, both decode transcripts and what each file proves: [docs/comparison-egyptian-msa.md](docs/comparison-egyptian-msa.md). No CER was measured on these two files and the record says so.

## The numbers already measured

Everything here is in [docs/results/README.md](docs/results/README.md) with the set it was measured on and the ASR pass that produced it. ASR for every row is `faster-whisper small`, Arabic, after the normalisation in `src/ttsbench/metrics.py`.

**Fixed set, 12 Egyptian lines** (`data/testset.jsonl`, 84 lines in total):

| Engine | CER |
|---|---|
| Microsoft Edge `ar-EG-ShakirNeural` | 6.4% |
| Microsoft Edge `ar-EG-SalmaNeural` | 8.3% |
| `oddadmix/tiny-voca-neural-egyptian-code-switching`, female | 11.7% |
| the same, male | 11.9% |
| `Rabe3/kemetone` | 15.05% (Kaggle cuda pass; 13.98% Colab and 14.28% rescore on the same clips) |
| `oddadmix/chatterbox-egyptian-v0` | 20.90%, range 3.90% to 47.92% |
| `oddadmix/lahgtna-chatterbox-v1` | 29.52%, range 9.09% to 64.52% |

The free baseline wins on these lines, and that is stated in the README rather than buried.

**Round 2, the 26-line sets** ([docs/round2-saudi-sudanese.md](docs/round2-saudi-sudanese.md)), built because six lines cannot rank two working engines:

| Dialect | Engine | 26-line mean CER | Numeric-aware | Worst line |
|---|---|---|---|---|
| Saudi | `Messam174/tiny-voca-arabic-TTS-saudi`, voice `a000`, Apache-2.0, CPU | **5.17%** | 2.39% | 33.33% (`SAU-26-09`) |
| Saudi | `oddadmix/tiny-voca-neural-saudi-code-switching`, `sacs_female`, Apache-2.0, CPU | **6.09%** | 4.35% | 28.57% (`SAU-26-09`) |
| Sudanese | `MuntasirElagami/sudanese-chatterbox`, voice `spk08`, MIT, GPU | **23.19%** over 22 of 26 lines (`large-v3`), 32.22% under `small` | 20.62% (`large-v3`), 30.50% (`small`) | 151.11% (`SUD-26-21`, a recogniser hallucination) |

Three things to carry from that round: the strict scorer deletes ASR digits and so scored a correctly spoken price as a total loss, which is why a numeric-aware second reading now sits beside every round-2 row (the strict figure is still the one quoted); **the Sudanese row covers 22 of the 26 clips, not 26** - four clips fail in synthesis on that runtime with a CUDA assert, and one scored line is a recogniser hallucination whose CER is above 1, which is why its worst line reads 151% and why the mean is 17.10% with that line left out; and the Sudanese engine still needs a GPU, its T3 weights being 2.14 GB against a 2 GB CPU box, while the only Sudanese model that fits on CPU is CC-BY-NC-4.0. [Notebook 09](notebooks/09_round2_saudi_sudanese_colab.ipynb) runs it.

**Six-line business sets, one per dialect**, each figure a ceiling, the highest of four measurements of the same audio, with the spread in [docs/sample-pack.md](docs/sample-pack.md):

| Dialect | Engine | Ceiling CER |
|---|---|---|
| Egyptian (Cairene) | `Rabe3/kemetone` | .1248 |
| MSA | `oddadmix/Nabra-82M-v0.1` | .1132 |
| Saudi | `NAMAA-Space/NAMAA-Saudi-TTS` | .0913 |
| Levantine | `oddadmix/tiny-voca-neural-levantine-code-switching` | .0657 |
| Emirati | `vadimbelsky/arabic-emirati-female-piper` | .2705 |
| Sudanese | `MuntasirElagami/sudanese-chatterbox` | .1525 |

Two more measurements sit beside those rows: `AliAbdallah/egyptian-arabic-tts-chatterbox` at .199 on the Egyptian business set, and the same Emirati piper voice with the text vowelled first at .1649, a 39% cut with line 3 worse after than before.

The Egyptian fine-tune was run and scored: 8.8% against 5.6% for the base on four lines. It made the model worse, and that result is published as it came out.

Coverage, dialect by dialect, with the blocker named on each row: [docs/dialect-coverage.md](docs/dialect-coverage.md). Six of twenty-two dialects can be sold today without qualification, six are partial and ten cannot be sold, checked 21 December 2026.

## The six-dialect pack is internal measurement

[docs/sample-pack.md](docs/sample-pack.md) holds six dialects on the same six business beats, one file each, with the provenance of every voice beside its row. It is not a deliverable and does not go to a buyer: six sentences per dialect shows that an engine runs, not that the voice is good enough to ship, and a listener asked to judge six accents is being asked to do two jobs at once. The pack stays in the repository as the record of what those six engines did on the same six beats, and its audio stays in `docs/results/`.

## What is not established

- **KemeTone's voice.** The weights are Apache-2.0 exactly as the card states it. The card's Responsible use section says "This voice is modelled on a real person. Please treat it accordingly:" and sets conditions on use. That is a condition set by the publisher, not a consent from the person, and the card names no one.
- **Nabra's speaker.** The card does not say whether `af_msa` is a recording of a real person or a synthetic voice.
- **NAMAA and the Sudanese Chatterbox fine-tune.** Both speak in chatterbox's default speaker, whose identity and consent are not stated by the model that is loaded.
- **The Emirati piper voice.** The training voice's provenance is unknown: the speaker is unnamed and no consent statement is published.
- **Habibi's per-checkpoint grant.** The card declares Apache-2.0 for ALG, EGY, IRQ, MAR and MSA and CC-BY-NC-SA-4.0 for unified, SAU and UAE, while the repository field is a blanket `cc-by-nc-sa-4.0` and no per-checkpoint licence file exists. Written confirmation is outstanding.
- **SILMA's reference clip.** Its voice is zero-shot cloned from a clip published with no speaker, dataset or consent stated, which is why the MSA business row is Nabra at .1044 and not SILMA at .043, at a 2.4x cost in accuracy.
- **KemeTone's diacritised pass at 0.1110** is pending, and the Emirati vowelling test is a cross-dialect step because the voweller is trained on MSA and classical Arabic.

## What comes next

1. ~~Run notebook 09 for the Sudanese 26 lines and NAMAA v1 on the Saudi 26, so both dialects sit on one set at last.~~ Done: both dialects sit on one set, and the numbers are in [docs/round2-saudi-sudanese.md](docs/round2-saudi-sudanese.md).
2. Pin `chatterbox-tts` to the version each MIT fine-tune was trained against and re-run notebook 08, so those two rows are measured on their real pipelines rather than on a graft with the stock voice.
3. Run the fixed set for the permissive engines that claim MSA, Saudi, Emirati, Iraqi and Moroccan, so the benchmark covers more than one dialect.
4. Run human listening round 1 blind on the Egyptian lines, so CER is not the only evidence.
5. Keep the disclosure line with the two comparison files wherever they go: the audio is generated, not recorded.

## How work is done here

Commit identity, licence reading, number discipline and test rules: [AGENTS.md](AGENTS.md). The current status in one screen is kept with the project's working notes outside this repository; the public summary is the [Status section of the README](README.md#status).
