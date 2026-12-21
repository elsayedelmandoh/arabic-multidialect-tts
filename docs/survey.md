# Arabic text-to-speech models: what actually exists (survey, December 2026)

Checked on 20 December 2026, revised 21 December 2026. Every licence claim below comes from the Hugging Face API `license` field of the artefact itself (`https://huggingface.co/api/models/<repo>`), not from a summary, a badge or a blog post. Where the model card, the README or a wrapper repository says something different, both are quoted and the safe reading is the one this document uses.

Rule applied throughout: **when the licence field and the publisher's prose disagree, read which is the specific statement.** A publisher's explicit grant for a named checkpoint governs that checkpoint and a blanket metadata default does not erase it; where the publisher has said nothing specific, the field is all there is. Either way the artefact stays unconfirmed until the publisher says it in writing, and the training data is read alongside the licence.

---

## 1. Verified licence per artefact

| Model (repo) | HF `license` field | Publisher's other claim | Safe reading |
|---|---|---|---|
| `SWivid/Habibi-TTS` (per checkpoint) | Unified, SAU, UAE: **`cc-by-nc-sa-4.0`**. ALG, EGY, IRQ, MAR, MSA: repo field `cc-by-nc-sa-4.0`, card declares **Apache-2.0** | Card: "The unified, SAU, and UAE models are licensed under CC-BY-NC-SA-4.0, restricted by SADA and Mixat. All the rest (ALG, EGY, IRQ, MAR, MSA) are released under Apache 2.0 license." Code MIT. No per-checkpoint LICENSE file exists, and the author confirms in discussion #1 that the specialised checkpoints permit commercial use. | **Apache-2.0 for EGY and MSA as declared**, with written confirmation and a check of the EGY data chain before delivery |
| `silma-ai/silma-tts` | `apache-2.0` | Card: weights Apache-2.0, code MIT | **Apache-2.0**, consistent |
| `ResembleAI/chatterbox` | `mit` | Card: MIT, 0.5B, 21 languages + 4 dialect packs | **MIT**, consistent |
| `nineninesix/kani-tts-400m-ar` | `other` | Card body: "License: Apache 2.0"; the GitHub code repo carries an Apache-2.0 LICENSE | **Unconfirmed for commercial use.** The weights artefact declares `other`; the Apache claim is prose. Get confirmation before shipping. |
| `OpenMOSS-Team/MOSS-TTS-v1.5` | `apache-2.0` | GitHub LICENSE Apache-2.0 | **Apache-2.0**, consistent |
| `openbmb/VoxCPM2` | `apache-2.0` | Card: "Fully Open-Source & Commercial-Ready… Apache-2.0" | **Apache-2.0**, consistent |
| `VoxCPM-Kernel/VoxCPM2-Arabic-Dialects` | `apache-2.0` (gated: manual) | The serving wrapper (`kadirnar/voxcpm2-arabic-dialects-turbo`) states "Non-commercial license: commercial use needs the author's permission"; the training set is CC BY-NC-SA 4.0 | **Non-commercial.** An Apache field on an adapter trained on NC data is not enough; the publisher's own wrapper says otherwise. |
| `coqui/XTTS-v2` | `other` | Coqui Public Model License 1.0.0: "allows only non-commercial use of a machine learning model and its outputs" | **Non-commercial** |
| `facebook/mms-tts-ara` | `cc-by-nc-4.0` | Card: CC-BY-NC 4.0 | **Non-commercial** |
| `fishaudio/openaudio-s1-mini` | `cc-by-nc-sa-4.0` (card) | Card: CC-BY-NC-SA-4.0 | **Non-commercial** |
| `IbrahimSalah/Arabic-F5-TTS-v2` | `fair-noncommercial-research-license` | Card: "Non-Commercial License" | **Non-commercial** |
| `audarai/Audar-TTS-V1-Flash` | `other` (`audarai-open-license-v1.0`) | Card: "free for commercial use, redistribution, and modification"; the repo ships a 371-line LICENSE with redistribution conditions | **Custom licence, commercial use claimed.** Read the licence text before shipping; redistribution is conditional. |
| `oddadmix/lahgtna-omnivoice-v2` | *none* | Card: no licence | **No licence = all rights reserved.** Cannot be used in anything shipped. |

Parameter counts, dialect coverage and training data are unchanged from the previous revision of this document and come from the model cards.

---

## 2. What the coverage really looks like

**Dialect coverage is the exception.** Only three families expose dialect identity: Habibi (12 IDs: MSA, SAU, UAE, ALG, IRQ, EGY, MAR, OMN, TUN, LEV, SDN, LBY), the VoxCPM2 Arabic adapters (11 adapters / 17 dialects), and Audar (MSA + Gulf). Everything else treats Arabic as one language: the accent you hear comes from the reference clip, not from the text.

**What that means for a client.** With the licences verified above, the commercially usable dialect-capable options are: Habibi's specialised checkpoints for EGY, MSA, ALG, IRQ and MAR, which the authors declare Apache-2.0, subject to written confirmation and to the EGY data chain; plus the permissive models with their own dialect checkpoints (KemeTone for Egyptian, NAMAA v1 for Saudi, the tiny-voca checkpoints, the piper Emirati voice). MSA-capable commercial options are real: SILMA v1, Chatterbox V3, VoxCPM2 base, MOSS-TTS v1.5 (all Apache-2.0 or MIT).

| Variety | Habibi | VoxCPM2 adapters | Audar | SILMA v1 | Chatterbox V3 | MOSS-TTS |
|---|---|---|---|---|---|---|
| MSA | yes (NC) | yes (NC) | yes | yes | yes | yes |
| Egyptian | yes (NC) | yes (NC) | partial | no | no dialect control | no dialect control |
| Saudi / Gulf | yes (NC) | yes (NC) | yes | v2 API only (Najdi) | no | no |
| Emirati | yes (NC) | yes (NC) | yes (Gulf) | no | no | no |
| Iraqi / Moroccan / Algerian | yes (NC) | yes (NC) | no | no | no | no |
| Tunisian / Libyan / Sudanese / Omani / Yemeni / Levantine | dialect IDs in the unified model only | partly (NC) | no | no | no | no |

---

## 3. External benchmarks that already exist

- **Arabic TTS Arena** (Navid AI, February 2026, refreshed daily): 31 models, 8,793 human blind votes, per-dialect Elo for MSA, Gulf, Egyptian, Levantine and Maghrebi. Top entries on 20 December 2026: Coda-V2 (1,396), AIC TTS v1 (1,164), Gemini 3.1 Flash TTS (1,149); among open models VoxCPM2 (1,065), SILMA v2 MSA (1,060), Fish Speech S2 Pro (1,058), Chatterbox V3 (1,045), XTTS-v2 (1,015), Habibi (998), Arabic F5-TTS (964), KaniTTS Arabic (922). Source: https://www.benchmarkalmanac.com/benchmarks/arabic-tts-arena/
- The arena team's own August 2026 correction: an overall Elo across dialects hid real per-dialect differences (https://huggingface.co/blog/Navid-AI/arena-integrity). That is why this project reports per dialect and never pools.
- **Habibi's benchmark** (7 subsets, 11k+ utterances, manually verified transcripts) is the only open multi-dialect Arabic TTS evaluation set.

---

## 4. Datasets for Egyptian Cairene training

| Dataset | Size | Speakers | Licence (verified) | Verdict |
|---|---|---|---|---|
| NileTTS | 38.1h, 8,571 train clips | 2 (NotebookLM voices) | `apache-2.0` tag set by the uploader over synthetic audio | **Not usable.** The card's Data Collection Pipeline section says the content was generated by Gemini and Claude and the audio synthesised with NotebookLM, then transcribed with Whisper Large and diarised with ECAPA-TDNN, and it states that the audio "was generated synthetically, not recorded from human speakers". The Apache-2.0 tag is the uploader's claim over audio generated by a Google product, not a grant from the rights holder of that audio. Source: https://huggingface.co/datasets/KickItLikeShika/NileTTS-dataset/raw/main/README.md |
| Common Voice Arabic | community | many | CC0 | Usable; unlabelled dialects |
| MASC (`abdusah/masc`, `arbml/MASC`) | 1M+ samples | many | `cc-by-nc-4.0` on `abdusah/masc`; `arbml/MASC` declares no licence | Cannot ship; MSA read speech |
| Dahab (Cairene, female) | 134.7h | 1 | none declared | Cannot ship |
| Lahgtna v2 | 3,000h, 13 dialects | many | none declared | Cannot ship |
| SADA (Saudi) |, |, | CC-BY-NC-SA-4.0 | Non-commercial; the reason Habibi's SAU model is NC |
| Rabe3 Egyptian corpus | ~334h | mixed | mixed, masri rows CC-BY-NC-4.0 | Non-commercial |

**What is left for Egyptian Cairene.** Real recorded Egyptian speech that is licensed exists only at ASR grade: Omnilingual ASR Corpus is CC-BY-4.0 and contains 25.1 h of Egyptian, FLEURS is CC-BY-4.0, and Common Voice is CC0 but its datasheet forbids cloning or imitating a speaker. Everything else fails: MASC-EGY is CC-BY-NC, SADA is CC-BY-NC-SA, MGB-3 is YouTube with rights unstated, Dahab and Lahgtna declare nothing, the Masri sets are CC-BY-NC, and NileTTS is synthetic. The clean route is a model whose chain is Apache end to end, KemeTone (`Rabe3/kemetone` Apache-2.0, base `oddadmix/Nabra-82M-v0.1` Apache-2.0, base `hexgrad/Kokoro-82M` Apache-2.0), which is Egyptian Cairene and runs on a CPU, plus licensed recordings bought or commissioned from a vendor (SpeechData from $65 per audio hour, Avenzoar for studio Cairene, Alexandrian and Sa'idi).

---

## 5. Corrections to the previous revision

Two earlier revisions are recorded below in date order. The first read Habibi's specialised checkpoints through the repository's blanket licence field; the second follows the authors' explicit per-checkpoint statement. The latest entry governs.

**21 December 2026.** MASC was listed in section 4 as CC-BY-4.0 and usable. Its Hugging Face licence field is `cc-by-nc-4.0` on `abdusah/masc` (https://huggingface.co/api/datasets/abdusah/masc), and `arbml/MASC` publishes no card and no licence field (https://huggingface.co/api/datasets/arbml/MASC), so it cannot flow into shipped weights. MASC joins Dahab, Lahgtna v2, SADA and Rabe3 on the cannot-ship side.

---

## 6. Egyptian-specific models found after the first pass (verified 2026-12-20)

| Model | What it is | HF `license` field | Notes | Source |
|---|---|---|---|---|
| **KemeTone** (`Rabe3/kemetone`) | 81.8M, 24 kHz, single female Cairene voice, CPU-friendly, StyleTTS2/Kokoro architecture; fine-tune of Nabra-82M, itself built on Kokoro-82M | **`apache-2.0`** | Egyptian G2P front-end ships with the weights and is required. Diacritised input strongly preferred. One voice only, no cloning. **The voice is modelled on a real person**; the card asks users not to impersonate, to disclose synthetic speech, and states downstream users are responsible for personality-rights law. Weights are commercially usable; the voice itself is a separate permission question. | https://huggingface.co/Rabe3/kemetone |
| **Nabra-82M** (`oddadmix/Nabra-82M-v0.1`) | Kokoro-82M fine-tune, MSA, single female voice `af_msa` | **`apache-2.0`** | The base KemeTone was fine-tuned from. MSA, not Egyptian. | https://huggingface.co/oddadmix/Nabra-82M-v0.1 |
| **NAMAA-Egyptian-TTS** | Cited by the Arabic-Speech-Handbook as "MIT weights" | **not found** | A Hugging Face model search on 2026-12-20 (`search=namaa`, `search=egyptian`) returned no such artefact. Unverified until a link exists; do not cite it. | Handbook section 7, https://github.com/h9-tec/Arabic-Speech-Handbook |

**SILMA TTS "Small MSA":** the SILMA organisation publishes exactly one TTS artefact, `silma-ai/silma-tts` (150M, `apache-2.0`), so the leaderboard's "v1 Small / v1 Large" entries are variants of one released model, not separate artefacts. Voice cloning from under 8 seconds of reference audio is supported; the card requires documented consent from the speaker.

**Arabic-Speech-Handbook** (`h9-tec/Arabic-Speech-Handbook`, 37 stars): a catalogue of Arabic speech datasets with an access/licence column and a licensing chapter. Useful as an index. It repeats the Habibi README claim that ALG/EGY/IRQ/MAR/MSA ship under Apache 2.0 and treats the blanket repository field as decisive, so it is a secondary source rather than a licence authority; the per-checkpoint reading in section 1 governs here. Its commercially safe list is Common Voice (CC0), FLEURS (CC-BY), self-collected data, and Apache/MIT weights trained on permissive data. Egyptian corpora it lists: MGB-3 (research), ArzEn (research), EYASE (free, unclear), MAdel121/arabic-egy-cleaned (~72 h Egyptian ASR), SawtArabi (benchmark).

**21 December 2026, Habibi read per checkpoint.** Section 1 previously treated every Habibi checkpoint as non-commercial on the strength of the repository's blanket `cc-by-nc-sa-4.0` metadata field. The card states explicitly that the unified, SAU and UAE checkpoints are CC-BY-NC-SA-4.0 and that ALG, EGY, IRQ, MAR and MSA are released under Apache 2.0, the code is MIT, and the author confirms in discussion #1 that the specialised checkpoints permit commercial use. The record now follows the per-checkpoint grant. What remains is written confirmation, the EGY data chain (MASC-EGY `cc-by-nc-4.0`, MGB-3 YouTube with rights unstated) and the F5-TTS base, which is `cc-by-nc-4.0`. Sources: https://huggingface.co/api/models/SWivid/Habibi-TTS , https://huggingface.co/SWivid/Habibi-TTS/raw/main/README.md , https://huggingface.co/SWivid/Habibi-TTS/discussions/1 , https://huggingface.co/api/models/SWivid/F5-TTS .

**21 December 2026, NileTTS moved out of the usable list.** Section 4 listed NileTTS as usable, including commercially, on the strength of its `apache-2.0` tag. Its card's Data Collection Pipeline section says the content was generated by Gemini and Claude, the audio synthesised with NotebookLM, the transcripts produced with Whisper Large and the speakers separated with ECAPA-TDNN, and it describes the audio as generated synthetically rather than recorded from human speakers. An uploader's tag over audio generated by a Google product is not a grant from the rights holder of that audio, so NileTTS cannot be the basis of client deliverable weights. Source: https://huggingface.co/datasets/KickItLikeShika/NileTTS-dataset/raw/main/README.md
