# Arabic text-to-speech models: what actually exists (survey, December 2026)

Checked on 20 December 2026. Every licence claim below comes from the Hugging Face API `license` field of the artefact itself (`https://huggingface.co/api/models/<repo>`), not from a summary, a badge or a blog post. Where the model card, the README or a wrapper repository says something different, both are quoted and the safe reading is the one this document uses.

Rule applied throughout: **when the licence field and the publisher's prose disagree, the artefact is treated as the more restrictive of the two until the publisher confirms in writing.**

---

## 1. Verified licence per artefact

| Model (repo) | HF `license` field | Publisher's other claim | Safe reading |
|---|---|---|---|
| `SWivid/Habibi-TTS` (all checkpoints: Unified, SAU, UAE, ALG, EGY, IRQ, MAR, MSA) | **`cc-by-nc-sa-4.0`** | Repo README: "The unified, SAU, and UAE models are licensed under CC-BY-NC-SA-4.0… The rest specialized models (ALG, EGY, IRQ, MAR, MSA) are released under Apache 2.0 license." No per-checkpoint LICENSE file exists in the repo; the only licence file is the repo-level field. | **Non-commercial.** The Apache-2.0 claim exists only as README prose and is not attached to any artefact. Ship a Habibi checkpoint to a client only with written confirmation from the authors. |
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

**What that means for a client.** With the licences verified above, the commercially usable dialect-capable options are: none with a confirmed per-dialect checkpoint, unless the Habibi authors confirm Apache-2.0 for the specialised checkpoints or a different base is fine-tuned on licensed data. MSA-capable commercial options are real: SILMA v1, Chatterbox V3, VoxCPM2 base, MOSS-TTS v1.5 (all Apache/MIT fields), plus Audar under its custom licence.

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
| NileTTS | 38.1h, 8,571 train clips | 2 | Apache-2.0 (card and field) | Usable, including commercially |
| Common Voice Arabic | community | many | CC0 | Usable; unlabelled dialects |
| MASC | 1M+ samples | many | CC-BY-4.0 | Usable; MSA read speech |
| Dahab (Cairene, female) | 134.7h | 1 | none declared | Cannot ship |
| Lahgtna v2 | 3,000h, 13 dialects | many | none declared | Cannot ship |
| SADA (Saudi) | — | — | CC-BY-NC-SA-4.0 | Non-commercial; the reason Habibi's SAU model is NC |
| Rabe3 Egyptian corpus | ~334h | mixed | mixed, masri rows CC-BY-NC-4.0 | Non-commercial |

NileTTS limitation: two speakers. A fine-tune on it adapts pronunciation and prosody but also pulls the model toward those two voices.

---

## 5. Corrections to the previous revision

An earlier version of this document reported the Habibi EGY, ALG, IRQ, MAR and MSA checkpoints as Apache-2.0. That was taken from the repository README and was wrong as a per-artefact claim: the Hugging Face licence field for `SWivid/Habibi-TTS` is `cc-by-nc-sa-4.0`, and no per-checkpoint licence file exists. The correction is applied here and in `licence-review.md`, and it changes the commercial verdict for every Habibi checkpoint, including the one this project fine-tunes.
