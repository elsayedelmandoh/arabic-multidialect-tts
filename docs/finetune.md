# Egyptian Cairene fine-tune: recipe

## What is trained

**Base:** `SWivid/Habibi-TTS`, `Specialized/EGY/model_100000.safetensors`, an F5-TTS-architecture checkpoint specialised for Egyptian Arabic. The authors declare Apache-2.0 for this checkpoint on the card; the repository metadata field is a blanket `cc-by-nc-sa-4.0` and there is no licence file inside the checkpoint folder, so written confirmation is needed before delivery, and the checkpoint's training data (MASC-EGY `cc-by-nc-4.0`, MGB-3 YouTube with rights unstated) is a separate open question. See `docs/licence-review.md`.

**Data:** NileTTS (`KickItLikeShika/NileTTS-dataset`, Apache-2.0), 38.1 h of Egyptian Cairene speech, 8,571 training clips, 2 speakers, 24 kHz. A filtered subset (40-200 characters per clip, no digits, at least 8 words) is used so a free Colab session can finish a meaningful number of updates.

**Output licence:** the base is declared Apache-2.0 by the authors and the data is Apache-2.0, so the fine-tuned weights may be released under **Apache-2.0** once the per-checkpoint grant is confirmed in writing and the EGY data chain is settled. Until both are in hand the weights are published as a research and portfolio artefact, not as a client deliverable.

This is a fine-tune, not a model trained from scratch, and no document in this repository says otherwise.

## Why this base

| Candidate | Why not |
|---|---|
| XTTS-v2 | CPML 1.0.0: non-commercial, model and outputs. Cannot be used for client work. |
| VoxCPM2 + Arabic dialect adapters | Better dialect routing (17 dialects), but the adapters are non-commercial and the training set is CC-BY-NC-SA and gated. |
| Arabic-F5-TTS-v2 | 300 h of MSA, non-commercial licence. |
| SILMA TTS v1 | Apache-2.0, but MSA-focused and no Egyptian checkpoint. Still benchmarked for reference. |
| **Habibi-EGY** | Already Egyptian, with a documented finetune path. Declared Apache-2.0 by the authors, with the paperwork and the data chain still to clear (see `licence-review.md`). Usable for research now; for a client once the confirmation is in writing. |

## Recipe

Following the Habibi author's own guidance in [SWivid/Habibi-TTS#2](https://github.com/SWivid/Habibi-TTS/issues/2):

| Setting | Value | Note |
|---|---|---|
| Training code | [F5-TTS](https://github.com/SWivid/F5-TTS) `finetune_cli`, MIT | the framework Habibi was trained with |
| Tokenizer | `custom`, EGY `vocab.txt` | must match the pretrained checkpoint's text embedding |
| Learning rate | 7.5e-5 | the authors' value |
| Batch | 2,400 frames, grad accumulation 2, max 16 sequences | fits a 16 GB T4 |
| Updates | 3,000 target, 500-update checkpoints | ~70 updates per epoch at 1,200 clips |
| Time cap | 100 minutes per session | stops itself so Colab never kills the run mid-checkpoint |
| Inference | F5-TTS `F5TTS(..., use_ema=False)` | EMA lags in early fine-tunes |

## How to run it

1. Open `notebooks/01_egyptian_finetune_colab.ipynb` in Colab, GPU runtime T4.
2. `Runtime > Run all`. It downloads the checkpoint and the NileTTS subset, generates baseline samples, fine-tunes, regenerates the same four lines, scores both with an ASR model and downloads a zip.

Everything is bounded: if the session dies, re-running resumes from the last checkpoint because F5-TTS reloads `model_last.pt` or the highest `model_*.pt`.

## What the numbers mean, and what they do not

- **CER before vs after** measures whether the fine-tune made the model more intelligible on Egyptian lines. It is computed by the same ASR model for both, so the comparison is fair.
- **Speaker similarity** is reported against a held-out Egyptian speaker that appears in neither the base model's training data nor NileTTS. With only two speakers in NileTTS, similarity to *those* voices would be meaningless as a generalisation test.
- **Listening** is still required: CER can improve while prosody gets worse. The samples in `docs/results/` are there to be heard, not just counted.

## Known limitations

0. **Demo lines.** They come from NileTTS, are held out of the fine-tuning subset, and are not in the Habibi test split, so the demo cannot leak benchmark data.

1. **Two speakers in NileTTS.** The fine-tune pulls the model toward those voices; zero-shot cloning of other voices can degrade. A second data source with more speakers (all Apache-2.0 or CC0) would fix this and is the next data task.
2. **Domain.** NileTTS is podcast-style speech; read-aloud style and short commands may drift.
3. **Diacritics.** Habibi does not require diacritised text; KaniTTS does. The test set is undiacritised, which is the realistic case for product input.
4. **No perceptual evaluation yet.** Only objective scores and one listener so far.
