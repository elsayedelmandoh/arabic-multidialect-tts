# Findings log

Running log of what was checked and what it said. Newest first. One entry per finding: date, what was checked, what it said, what it changes, source link. Kept in the same commit as the change it causes.

---

## 2026-12-21, Habibi licence corrected across the whole repository

- Checked: every file in the repo for Habibi plus apache/licence/commercial, including notebook markdown cells and generator scripts.
- Said: three stale claims survived the earlier correction. Notebook 01 called the Habibi-EGY checkpoint Apache-2.0 in its header and its download cell; docs/benchmark.md and docs/voice-cloning.md described the Habibi dataset licence in a way that could be read as the weights licence.
- Changes: notebook 01 header and section title now state CC-BY-NC-SA-4.0 and that nothing it produces may be sold; the dataset claims are marked dataset-only; the earlier "commercial path" wording is superseded by the sweep entry, which puts the commercial path on the MIT and Apache models. Generator scripts patched too, so regenerating cannot reintroduce the claim.
- Source: repository grep, same commit

---

## 2026-12-21, Systematic sweep replaces the keyword search

- Checked: 30+ artefacts queried individually at the HF API (Arabic-first per dialect, multilingual with Arabic, and non-weight baselines).
- Said: the commercially usable Arabic-dialect set is KemeTone (Apache, EGY), Nabra (Apache, MSA), NAMAA-Saudi-TTS v1 (MIT), oddadmix/chatterbox-egyptian-v0 (MIT), oddadmix/lahgtna-chatterbox-v1 (MIT), ehabnegm/lahgtna-omnivoice-egyptian (Apache), AliAbdallah/egyptian-arabic-tts-chatterbox (Apache), oddadmix/tiny-voca-neural-egyptian-code-switching (Apache, CPU). Non-commercial: every Habibi checkpoint (field cc-by-nc-sa-4.0), Replica-Harf-EG/SA/SY (custom non-commercial, 481k downloads on EG alone), NAMAA-Saudi-TTS-V2 (NC), XTTS-v2, MMS. No licence at all: gijl/level-tts-ar, k2-fsa/OmniVoice, lahgtna-omnivoice-v2.
- Changes: docs/model-sweep.md is the new table with per-dialect picks and an explicit "could not verify" section.
- Sources: https://huggingface.co/api/models/tokenaii/Replica-Harf-EG , https://huggingface.co/api/models/NAMAA-Space/NAMAA-Saudi-TTS , https://huggingface.co/api/models/oddadmix/chatterbox-egyptian-v0

## 2026-12-21, Habibi fine-tune made Egyptian CER worse

- Checked: the Colab run of notebook 01 on four Egyptian lines, scored by faster-whisper.
- Said: base Habibi-EGY CER 5.6%, fine-tuned 8.8% on the same lines and the same reference voice. The fine-tune degraded intelligibility.
- Changes: recorded as the honest result; the research demo's README will say the fine-tune did not help, and the commercial path moves to KemeTone and to permissive cloning rather than more Habibi training.
- Source: notebook 01 output (Colab run, 21 Dec)

## 2026-12-21, A sellable Egyptian voice may not need training at all

- Checked: which permissive engines can clone, and what audio is licensed to clone from.
- Said: Chatterbox V3 is MIT and clones from a reference clip; NileTTS audio is Apache-2.0, so a NileTTS speaker is the strongest licensed reference available without recording a donor. That produces Egyptian speech whose whole chain (weights + reference audio + test text) is licensed for commercial use, with no training run.
- Changes: notebook 07 runs KemeTone and Chatterbox-with-NileTTS-reference on the same 12 Egyptian lines, scores both with the benchmark ASR, and prints the licence chain for each. It is the fallback if the KemeTone fine-tune does not land by morning.
- Source: https://huggingface.co/ResembleAI/chatterbox , https://huggingface.co/datasets/KickItLikeShika/NileTTS-dataset

## 2026-12-21, KemeTone fine-tune notebook written, with assertions at every swap

- Checked: kokoro-deutsch and tts-finetune-recipes structure, KemeTone config.json vocab, example.py inference signature.
- Said: training needs (a) kemetone.pth converted to a net-keyed dict with the module. prefix stripped, (b) KemeTone 178-symbol config.json, (c) phonemes from EgyptianG2P rather than misaki.
- Changes: notebooks/05_kemetone_finetune_colab.ipynb asserts parameter count and decoder keys on the converted checkpoint, asserts every G2P symbol exists in the vocab on 50 clips, runs a one-epoch stage-1 dry run before the bounded full run, then scores 12 Egyptian lines. notebooks/06_habibi_12lines_colab.ipynb gives the Habibi fine-tune the same 12-line scoring. Neither has been executed on a GPU.
- Source: local notebooks 05 and 06

## 2026-12-20, No Egyptian diacritiser exists, and accuracy cannot be measured

- Checked: CAMeL Tools repo licence, CATT, Shakkelha; NileTTS metadata for gold diacritics.
- Said: CAMeL Tools MIT, CATT Apache-2.0, Shakkelha MIT, all MSA-trained; NileTTS transcripts are undiacritised with no gold diacritic layer, so diacritisation accuracy on this corpus cannot be scored.
- Changes: step 3 in docs/kemetone-plan.md rewritten; new docs/diacritisation.md records that the only defensible test is end-to-end CER with and without diacritisation, plus the unverified diacritiser training-corpus licence.
- Sources: https://github.com/CAMeL-Lab/camel_tools , https://github.com/abjadai/catt

## 2026-12-20, Kokoro fine-tuning route confirmed (step 2)

- Checked: Jeevav62/tts-finetune-recipes kokoro recipe, semidark/kokoro-deutsch, yl4579/StyleTTS2, hexgrad/kokoro.
- Said: hexgrad/kokoro is inference-only; training uses the StyleTTS2 fork semidark/kokoro-deutsch (Apache-2.0) with train_first.py / train_second.py; recipe needs Python 3.12, torch 2.8, 12 GB VRAM minimum, and a converted base checkpoint (module. prefix stripped into a net key, loaded with strict=False). Vocab comes from config.json; G2P is misaki (English).
- Changes: for KemeTone the route is that fork plus two swaps (KemeTone's 178-symbol vocab/config, and the Egyptian G2P instead of misaki). Step 2 marked done in docs/kemetone-plan.md; remaining risk is that no published Arabic fine-tune uses this fork.
- Sources: https://github.com/Jeevav62/tts-finetune-recipes/tree/main/kokoro-recipe , https://github.com/semidark/kokoro-deutsch

## 2026-12-20, KemeTone added to the harness; its fine-tune route is Kokoro, not F5-TTS

- Checked: KemeTone `example.py` and quick start.
- Said: inference is KModel(repo_id, config, model) + EgyptianG2P()(text) + model(ipa, voice[len(ipa)-1]) at 24 kHz; install needs the repo requirements.txt plus system espeak-ng.
- Changes: KemeToneEngine added to src/ttsbench/engines.py (Apache-2.0, commercial flag true); notebook 04 evaluates the untouched model on the 12 EGY lines; docs/kemetone-plan.md sets out the commercial fine-tune with the diacritiser and the Kokoro training route as the two risky steps.
- Source: https://huggingface.co/Rabe3/kemetone/raw/main/example.py

## 2026-12-20, KemeTone is a real Apache-2.0 Egyptian Cairene model

- Checked: HF API and README for `Rabe3/kemetone`; the base `oddadmix/Nabra-82M-v0.1`; the grandparent `hexgrad/Kokoro-82M`.
- Said: licence field `apache-2.0` on both KemeTone and Nabra; 81.8M params, 24 kHz, single female Cairene voice, StyleTTS2/Kokoro architecture, CPU-capable, ships its own Egyptian G2P (required, the weights were trained on its phonemes), 510-token context, diacritised input strongly preferred. Card: "This voice is modelled on a real person" with no consent statement.
- Changes: added to the survey and the licence review as the first commercially usable Egyptian base; the voice-rights caveat recorded separately from the weights licence.
- Source: https://huggingface.co/Rabe3/kemetone

## 2026-12-20, SILMA has one TTS artefact, not a small and a large

- Checked: `https://huggingface.co/api/models?author=silma-ai`, SILMA TTS card.
- Said: only `silma-ai/silma-tts` (150M, `apache-2.0`); the leaderboard's "v1 Small" and "v1 Large" are variants of that one release. Card supports cloning from under 8 s and requires documented consent.
- Changes: no separate "small" artefact to licence-check.
- Source: https://huggingface.co/silma-ai/silma-tts

## 2026-12-20, Arabic-Speech-Handbook is an index, not a licence authority

- Checked: `h9-tec/Arabic-Speech-Handbook` README (447 lines).
- Said: dataset tables with access/licence columns, a licensing chapter, SADA/Mixat propagation explained; also repeats Habibi's Apache-2.0 claim for ALG/EGY/IRQ/MAR/MSA, which the artefact field contradicts. Lists Common Voice (CC0), FLEURS (CC-BY) as the safe commercial data; MGB-3 and ArzEn as research; MAdel121/arabic-egy-cleaned ~72 h Egyptian ASR.
- Changes: used as a source of leads only; every licence still checked on the artefact.
- Source: https://github.com/h9-tec/Arabic-Speech-Handbook

## 2026-12-20, NAMAA-Egyptian-TTS does not exist where the handbook says

- Checked: HF model search for `namaa`, `egyptian`, `egyptian tts`.
- Said: no NAMAA-Egyptian-TTS artefact; the only Egyptian TTS model returned besides KemeTone is `Trelis/egyptian-arabic-tts-research` with no licence field.
- Changes: not cited anywhere in the docs; logged as unverified.
- Source: https://huggingface.co/api/models?search=egyptian

## 2026-12-20, No saved post contains a voice with consent to clone

- Checked: the leads he flagged from his saved LinkedIn posts, and the model cards behind them.
- Said: KemeTone's voice is "modelled on a real person"; no post states a speaker consented to being cloned.
- Changes: the project never clones a stranger's voice; the reference stays a licensed corpus speaker or his own recording with permission.
- Source: https://huggingface.co/Rabe3/kemetone

## 2026-12-20, Habibi's artefact licence is CC-BY-NC-SA-4.0, not Apache-2.0

- Checked: HF API for `SWivid/Habibi-TTS`, the repo's file list, and its README.
- Said: `cardData.license = cc-by-nc-sa-4.0`; no per-checkpoint LICENSE file exists anywhere in the repo; the README says "the rest specialized models (ALG, EGY, IRQ, MAR, MSA) are released under Apache 2.0 license".
- Changes: every Habibi checkpoint is treated as non-commercial; the fine-tuned weights are CC-BY-NC-SA-4.0; the survey, licence review, README and finetune doc corrected.
- Source: https://huggingface.co/api/models/SWivid/Habibi-TTS

## 2026-12-20, KaniTTS Arabic declares `other`, its card says Apache 2.0

- Checked: HF API for `nineninesix/kani-tts-400m-ar`; repo file list (no LICENSE file); the GitHub code repo `nineninesix-ai/kani-tts` does ship an Apache-2.0 LICENSE.
- Said: weights licence field `other`; card body "License: Apache 2.0"; no licence file on the weights repo.
- Changes: commercial use unconfirmed until the publisher states it on the weights artefact.
- Source: https://huggingface.co/api/models/nineninesix/kani-tts-400m-ar

## 2026-12-20, VoxCPM2 Arabic adapters: permissive field, non-commercial reality

- Checked: HF API for `VoxCPM-Kernel/VoxCPM2-Arabic-Dialects` (gated: manual), the wrapper `kadirnar/voxcpm2-arabic-dialects-turbo`, and the training set card.
- Said: field `apache-2.0`; wrapper states "Non-commercial license: commercial use needs the author's permission"; training set is CC BY-NC-SA 4.0 and gated.
- Changes: adapters treated as non-commercial; the 17-dialect text is not usable without accepting the gate.
- Source: https://github.com/kadirnar/voxcpm2-arabic-dialects-turbo

## 2026-12-20, Licence fields that check out

- Checked: HF API for SILMA, Chatterbox, MOSS-TTS v1.5, VoxCPM2 base, XTTS-v2, MMS-TTS-ara, Arabic-F5-TTS-v2, Audar, Lahgtna.
- Said: `silma-ai/silma-tts` apache-2.0; `ResembleAI/chatterbox` mit; `OpenMOSS-Team/MOSS-TTS-v1.5` apache-2.0; `openbmb/VoxCPM2` apache-2.0; `coqui/XTTS-v2` other (CPML, non-commercial); `facebook/mms-tts-ara` cc-by-nc-4.0; `IbrahimSalah/Arabic-F5-TTS-v2` fair-noncommercial-research-license; `audarai/Audar-TTS-V1-Flash` other (AudarAI Open v1.0, commercial claimed, 371-line licence); `oddadmix/lahgtna-omnivoice-v2` none.
- Changes: verdict table in `docs/licence-review.md`.
- Sources: https://huggingface.co/api/models/silma-ai/silma-tts , https://huggingface.co/api/models/ResembleAI/chatterbox , https://huggingface.co/api/models/OpenMOSS-Team/MOSS-TTS-v1.5 , https://huggingface.co/api/models/coqui/XTTS-v2 , https://huggingface.co/api/models/facebook/mms-tts-ara , https://huggingface.co/api/models/IbrahimSalah/Arabic-F5-TTS-v2 , https://huggingface.co/api/models/audarai/Audar-TTS-V1-Flash

## 2026-12-20, Habibi benchmark dataset: Apache-2.0 except SAU (dataset, not weights)

- Checked: dataset card and file tree of `SWivid/Habibi`, plus the datasets-server `splits` endpoint.
- Said: 7 configs (MSA, EGY, SAU, UAE, ALG, IRQ, MAR), split `test`, 2.78 GB total; card: "Most subsets are licensed under Apache 2.0, except for SAU sourced from the CC-BY-NC-SA-4.0 SADA".
- Changes: test set keeps 84 lines with a per-line licence field; SAU rows are NC-SA. This is the **dataset** licence; the Habibi **weights** declare cc-by-nc-sa-4.0 for every checkpoint, so the two must never be conflated.
- Source: https://huggingface.co/datasets/SWivid/Habibi

## 2026-12-20, Habibi's ALG subset contains Levantine material

- Checked: sampled ALG lines from the dataset.
- Said: several lines are from a Syrian TV interview ("إتفضلوا على الشام… في سوريا الحبيبة"), labelled ALG by the source corpus.
- Changes: stated as a caveat in `docs/benchmark.md`; dialect labels are the source corpus's, not per-line verified.
- Source: https://huggingface.co/datasets/SWivid/Habibi (config ALG)

## 2026-12-20, VoxCPM2 Arabic 17-dialect set is gated

- Checked: HF API for `VoxCPM-Kernel/VoxCPM2-Arabic-Train-v2`; `stats.json` fetch.
- Said: gated (manual approval); 135.3 h, 47,574 segments, 17 dialects, CC BY-NC-SA 4.0.
- Changes: cannot be used as test text without his HF account accepting the gate, and even then it is non-commercial. Test set stays at 7 varieties.
- Source: https://huggingface.co/datasets/VoxCPM-Kernel/VoxCPM2-Arabic-Train-v2

## 2026-12-20, Lahgtna v2 has no licence

- Checked: HF API and card for `oddadmix/dialectal-arabic-lahgtna-v2`.
- Said: 611K utterances, 3,000+ h, 13 dialects, dialectal transcripts; `license` field absent.
- Changes: cannot be used for training or redistribution. Excluded from the data plan.
- Source: https://huggingface.co/datasets/oddadmix/dialectal-arabic-lahgtna-v2

## 2026-12-20, NileTTS is the only clean Egyptian TTS corpus

- Checked: `KickItLikeShika/NileTTS-dataset` metadata and card; compared with Dahab, Rabe3, masri 100h.
- Said: NileTTS 38.1 h, 8,571 train clips, columns `audio_file|text|speaker_name`, **2 speakers**, Apache-2.0. Dahab 134.7 h has no licence; Rabe3 ~334 h is mixed with CC-BY-NC masri rows; masri 100h is CC-BY-NC-4.0.
- Changes: NileTTS chosen for the fine-tune; the two-speaker limitation documented.
- Source: https://huggingface.co/datasets/KickItLikeShika/NileTTS-dataset

## 2026-12-20, F5-TTS finetune paths and checkpoint handling

- Checked: F5-TTS source (`finetune_cli.py`, `trainer.py`, `model/dataset.py`, `infer/utils_infer.py`).
- Said: custom datasets load from `data/<dataset_name>_<tokenizer>`; checkpoints go to `ckpts/<dataset_name>`; a `.safetensors` pretrained file is wrapped as `ema_model_state_dict` on load; `use_ema=False` loads the online weights; `epochs` × batches drives total updates, so a wall-clock cap is the practical control.
- Changes: notebook uses `--tokenizer custom --tokenizer_path <EGY vocab>`, `--dataset_name nile_egy` → `data/nile_egy_custom`, 500-update checkpoints, 100-minute cap.
- Source: https://github.com/SWivid/F5-TTS/blob/main/src/f5_tts/train/finetune_cli.py

## 2026-12-20, Habibi's own finetune recipe

- Checked: `SWivid/Habibi-TTS` issue #2 (author reply).
- Said: use the F5-TTS training framework, "char" tokenizer for Arabic, learning rate 7.5e-5, replace vocab with the pretrained one, place the checkpoint under `ckpts/<model>_<mel>_<tokenizer>_<dataset>`.
- Changes: recipe in `docs/finetune.md` and the notebook's settings.
- Source: https://github.com/SWivid/Habibi-TTS/issues/2

## 2026-12-20, Arabic TTS Arena pools dialects and its own team said so

- Checked: Benchmark Almanac leaderboard page and the Navid AI integrity post.
- Said: 31 models, 8,793 blind votes, per-dialect Elo; August 2026 post: an overall Elo across dialects hid real differences, one model looked unbeatable because most prompts were Gulf.
- Changes: this benchmark reports per dialect only, never pooled.
- Sources: https://www.benchmarkalmanac.com/benchmarks/arabic-tts-arena/ , https://huggingface.co/blog/Navid-AI/arena-integrity

## 2026-12-20, datasets-server gives one Habibi clip without the 2.78 GB download

- Checked: `datasets-server/rows` for `SWivid/Habibi` config EGY.
- Said: each row carries a signed `audio.src` URL plus text, duration, speaker id.
- Changes: the notebook pulls a single held-out reference clip this way instead of downloading the dataset.
- Source: https://datasets-server.huggingface.co/rows?dataset=SWivid%2FHabibi&config=EGY&split=test&offset=0&length=1

## 2026-12-20, Pushing from the sandbox: repo deploy key, push by URL

- Checked: workspace git configuration and SSH reachability to github.com.
- Said: the workspace git remote is managed and cannot be changed; `ssh -T git@github.com` reaches GitHub; a write-enabled deploy key added to the repo lets `git push <ssh-url> main:main` work.
- Changes: deploy key installed on `arabic-multidialect-tts` only; pushes done by URL.
- Source: repo Settings → Deploy keys
