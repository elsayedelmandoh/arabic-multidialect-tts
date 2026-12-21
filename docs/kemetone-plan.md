# Commercial path: an Egyptian voice we can actually sell

The problem this solves: the Habibi fine-tune carries an unresolved licence question (the card declares Apache-2.0 for EGY, but there is no per-checkpoint licence file and the EGY data chain includes MASC-EGY and MGB-3), so it cannot go to a client until that is settled. KemeTone is Apache-2.0 with a clean chain, but its single voice is modelled on a real person, so *that voice* cannot be sold either. The sellable thing is a model whose voice comes from data we are allowed to use: **KemeTone's architecture, fine-tuned on licensed recordings**, so the resulting voice is ours to deliver. NileTTS was the planned data source and is out: its audio is synthesised with NotebookLM, so its `apache-2.0` tag is not a grant from the rights holder of that audio (https://huggingface.co/datasets/KickItLikeShika/NileTTS-dataset/raw/main/README.md).

Everything below is a plan, not a result. Dates are working estimates from 20 December 2026.

## What the build needs, in order

| # | Step | Why it is needed | Risk | Estimate |
|---|---|---|---|---|
| 1 | **Evaluate untouched KemeTone on the 12 Egyptian lines** (`notebooks/04_kemetone_eval_colab.ipynb`) | Establishes the baseline CER and whether the model is worth fine-tuning at all | Low: inference only | 20-21 Dec, one Colab run |
| 2 | ~~Confirm the training route~~ **DONE 20 Dec** | Route exists: `Jeevav62/tts-finetune-recipes` `kokoro-recipe` (MIT) on top of `semidark/kokoro-deutsch` (Apache-2.0), a StyleTTS2 fork for Kokoro fine-tuning with `train_first.py` / `train_second.py`, support models, two-stage training (~75 min stage 1, ~3 h stage 2 with GAN on a 4090), Python 3.12 + torch 2.8, 12 GB VRAM minimum. Two adaptations for KemeTone: swap in KemeTone's 178-symbol `config.json` vocab, and replace misaki with the Egyptian G2P in `01_prepare_dataset.py`. Base checkpoint = `kemetone.pth` with the `module.` prefix stripped into a `net` key, loaded `strict=False`. Remaining risk: no published Arabic Kokoro fine-tune uses this fork, and a vocab/G2P swap can break the text encoder shape | 20 Dec (done) |
| 3 | **Diacritise the training transcripts** | KemeTone's G2P needs diacritics to place short vowels; NileTTS transcripts have none. Tool: CAMeL Tools (MIT code, the MLE disambiguator Nabra's card uses). Two limits: every available diacritiser is MSA-trained, and the diacritiser's own training-corpus licence is unverified. Accuracy on NileTTS **cannot be measured** (no gold diacritics); what can be measured is end-to-end CER with and without diacritisation. Details: `docs/diacritisation.md` | **High**, and the measurement is indirect | 22-23 Dec |
| 4 | **Pick the voice** | One speaker from licensed recordings becomes the product voice. The recordings have to be bought or commissioned: SpeechData quotes from $65 per audio hour for Egyptian with signed commercial consent, Avenzoar records studio Cairene, Alexandrian and Sa'idi with explicit synthetic-voice consent. NileTTS cannot be the source, because its audio is synthesised | Medium: cost and lead time | 23 Dec |
| 5 | **Build the Kokoro-format dataset** | Audio at 24 kHz, phoneme strings from the Egyptian G2P, voice embedding per speaker, train/val split | Medium | 23-24 Dec |
| 6 | **Fine-tune on a Colab T4, bounded** | Same discipline as the Habibi run: wall-clock cap, checkpoints every N steps, resume | Medium: Kokoro training is heavier per step than F5-TTS at this size, but the model is 82M | 24-27 Dec, 2-4 sessions |
| 7 | **Evaluate: CER, listening, speaker check** | Same 12 Egyptian lines, same ASR, plus a blind listen against untouched KemeTone | Low | 27-28 Dec |
| 8 | **Licence pack for a client** | Chain: Kokoro-82M (Apache-2.0) to Nabra-82M (Apache-2.0) to KemeTone (Apache-2.0) to our fine-tune (Apache-2.0); data: the licensed recording contract and the speaker's synthetic-voice consent | Low | 23 Dec |
| 9 | **Publish** | Weights on Hugging Face under his account, README, samples in `docs/results/` | Low | 29-30 Dec |

**Honest total:** 20 December to about 30 December. Step 2 is confirmed and no longer a blocker; step 3 (diacritisation) is now the one that can still cost a day or fail. If step 2 fails, the fallback is to ship the untouched KemeTone with a licensed voice donor of our own recorded on NileTTS-style material, which is a different product.

## What is explicitly not claimed

- That a KemeTone fine-tune will sound better than KemeTone. It may not; single-voice models resist re-voicing.
- That the diacritiser will be accurate on Egyptian. It is the weakest link and it is measurable: diacritise a held-out set and compare against human-checked transcripts from the licensed recordings, since NileTTS offers no gold diacritics.
- That this replaces the Habibi work. Habibi stays as the research demo, and its licence position is recorded per checkpoint in `licence-review.md`: declared Apache-2.0 for EGY, gated on written confirmation and on the EGY data chain.

## Decision needed

Whether to spend the days on steps 2-7 now, or to stop at step 1 (a real CER number for the untouched Apache-2.0 Egyptian model) and take the commercial question to the client with that number in hand.
