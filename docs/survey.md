# Arabic text-to-speech models: what actually exists (survey, December 2026)

Checked on 20 December 2026 against the Hugging Face model cards, the publishers' repositories and papers. Every row carries its source. Where a publisher does not disclose training data, this document says so instead of guessing.

Scope: open-weight models that can synthesise Arabic, plus the datasets that can be used to train or fine-tune them. Closed APIs (ElevenLabs, Gemini TTS, SILMA's hosted v2) appear only where they are needed for context.

---

## 1. Summary table

| Model | Params | Arabic coverage | Weights licence | Commercial use | Training data (as stated) | Source |
|---|---|---|---|---|---|---|
| **Habibi-TTS** (SWivid / SJTU X-LANCE) | F5-TTS base (0.33B) | 12 assignable dialect IDs: MSA, SAU, UAE, ALG, IRQ, EGY, MAR, OMN, TUN, LEV, SDN, LBY; 20+ languoids | EGY, ALG, IRQ, MAR, MSA checkpoints **Apache-2.0**; Unified, SAU, UAE **CC-BY-NC-SA-4.0**; code MIT | Yes for the five Apache checkpoints | Open ASR corpora repurposed for TTS (MGB-2/3/5, FLEURS, Omnilingual ASR corpus, SADA, Mixat, UAE corpora, Darija corpora) | [HF](https://huggingface.co/SWivid/Habibi-TTS), [GitHub](https://github.com/SWivid/Habibi-TTS), [arXiv 2601.13802](https://arxiv.org/abs/2601.13802) |
| **SILMA TTS v1** (SILMA AI) | 150M | MSA + English | Weights **Apache-2.0**, code MIT | Yes | "tens of thousands of hours of high-quality public and proprietary data" (publisher's words, not itemised) | [HF](https://huggingface.co/silma-ai/silma-tts) |
| **Chatterbox Multilingual V3** (Resemble AI) | 0.5B | Arabic (ar) among 21 languages + 4 dialect packs (Portuguese/Spanish variants only, no Arabic dialect packs) | **MIT** | Yes | 0.5M hours cleaned data (publisher's figure) | [HF](https://huggingface.co/ResembleAI/chatterbox), [Resemble research post, 10 Jun 2026](https://www.resemble.ai/resources/chatterbox-multilingual-v3-tts-with-embedded-watermarking-for-25-languages) |
| **VoxCPM2** (OpenBMB) | 2B | Arabic among 30 languages, no dialect IDs in the base model | **Apache-2.0** | Yes for the base model | 2M+ hours multilingual (publisher's figure) | [HF](https://huggingface.co/openbmb/VoxCPM2) |
| **VoxCPM2 Arabic dialect adapters** (VoxCPM-Kernel) | LoRA on VoxCPM2 | 11 adapters / 17 dialects, dialect routing | **Non-commercial**, commercial use needs the author's permission | No | 135.3h across 17 dialects (Lahgtna + SADA + synthetic), CC BY-NC-SA 4.0, gated | [GitHub](https://github.com/kadirnar/voxcpm2-arabic-dialects-turbo), [dataset](https://huggingface.co/datasets/VoxCPM-Kernel/VoxCPM2-Arabic-Train-v2) |
| **KaniTTS Arabic** (nineninesix) | 400M | Arabic; wants diacritised text | **Apache-2.0** | Yes | laion/Emolia | [HF](https://huggingface.co/nineninesix/kani-tts-400m-ar) |
| **MOSS-TTS v1.5** (OpenMOSS) | 8B family | Arabic among 31 languages | **Apache-2.0** | Yes | Not disclosed on the card | [HF](https://huggingface.co/OpenMOSS-Team/MOSS-TTS-v1.5) |
| **Audar-TTS-V1-Flash** (Audar AI) | 553M | MSA + Gulf/Emirati dialects, Arabic-first, GGUF/CPU | **AudarAI Open v1.0** | Yes | Internal data; evaluated on their own Arabic benchmark | [HF](https://huggingface.co/audarai/Audar-TTS-V1-Flash) |
| **XTTS-v2** (Coqui) | ~0.47B | 17 languages incl. Arabic (MSA in practice) | **CPML 1.0.0, non-commercial**; code MPL-2.0 | No | Not itemised | [HF](https://huggingface.co/coqui/XTTS-v2), [licence text](https://huggingface.co/coqui/XTTS-v2/raw/main/LICENSE.txt) |
| **MMS-TTS-ara** (Meta) | VITS | MSA, single speaker | **CC-BY-NC-4.0** | No | Religious readings, one speaker (MMS paper) | [HF](https://huggingface.co/facebook/mms-tts-ara), [arXiv 2305.13516](https://arxiv.org/abs/2305.13516) |
| **Fish Speech S1-mini** (Fish Audio) | small S1 variant | Arabic among 13 languages | **CC-BY-NC-SA-4.0** | No | Not itemised | [HF](https://huggingface.co/fishaudio/openaudio-s1-mini) |
| **Arabic-F5-TTS-v2** (Ibrahim Salah) | F5-TTS base | MSA only, 300h | **Non-commercial** | No | ~300h clean MSA audio | [HF](https://huggingface.co/IbrahimSalah/Arabic-F5-TTS-v2) |
| **Lahgtna / OmniVoice** (oddadmix) | OmniVoice-based | EG, SA, MA, IQ (roadmap: SD, PS, LB, SY, LY, TN) | **No licence declared** | Cannot be assumed | Not disclosed | [HF](https://huggingface.co/oddadmix/lahgtna-omnivoice-v2) |

---

## 2. What the coverage really looks like

**Dialect coverage is the exception, not the rule.** Of the models above, only three expose dialect identity at all: Habibi (12 IDs), the VoxCPM2 Arabic adapters (17 dialects, non-commercial), and Audar (MSA + Gulf). Everything else synthesises Arabic as if it were one language, which in practice means MSA-leaning output with the speaker's accent coming from the reference clip, not from the text.

**Habibi is the only commercially usable model with Egyptian, Gulf, Iraqi, Algerian and Moroccan checkpoints under Apache-2.0.** That is why this project fine-tunes on it rather than on XTTS-v2 (better known, but CPML blocks commercial use) or on the VoxCPM2 adapters (better dialect routing, but non-commercial).

**The Habibi paper's own claim** is that the unified model matches or beats per-dialect specialised models, and is competitive with ElevenLabs' Eleven v3 (alpha) on intelligibility, speaker similarity and naturalness. The paper also releases the first standardised multi-dialect Arabic TTS benchmark: 7 dialect subsets, 11,000+ utterances, manually verified transcripts ([arXiv 2601.13802](https://arxiv.org/abs/2601.13802); data at [SWivid/Habibi](https://huggingface.co/datasets/SWivid/Habibi)).

**Dialect-by-dialect support table**

| Variety | Habibi | VoxCPM2 Arabic adapters | Audar | SILMA v1 | Chatterbox V3 | KaniTTS | MOSS-TTS |
|---|---|---|---|---|---|---|---|
| MSA | yes | yes | yes | yes | yes | yes | yes |
| Egyptian | yes (Apache) | yes (NC) | partial | no | no dialect control | no dialect control | no dialect control |
| Saudi / Gulf | yes (NC for SAU model) | yes (NC) | yes | v2 API only (Najdi) | no | no | no |
| Emirati | yes (NC) | yes (NC) | yes (Gulf) | no | no | no | no |
| Iraqi | yes (Apache) | yes (NC) | no | no | no | no | no |
| Moroccan | yes (Apache) | yes (NC) | no | no | no | no | no |
| Algerian | yes (Apache) | yes (NC) | no | no | no | no | no |
| Tunisian / Libyan / Sudanese / Omani / Yemeni / Levantine | dialect IDs exist in the unified model, no dedicated Apache checkpoint | partly (17-dialect set, NC) | no | no | no | no | no |

"no dialect control" means the model may produce dialect-flavoured speech if the reference clip is dialectal, but the text carries no dialect signal.

---

## 3. External benchmarks that already exist

- **Arabic TTS Arena** (Navid AI, released February 2026, refreshed daily): 31 Arabic TTS models, 8,793 human blind-listening votes, per-dialect Elo for MSA, Gulf, Egyptian, Levantine and Maghrebi. As of 20 December 2026 the top entries are Coda-V2 (1,396), AIC TTS v1 (1,164), Gemini 3.1 Flash TTS (1,149); among open models VoxCPM2 (1,065), SILMA TTS v2 MSA (1,060), Fish Speech S2 Pro (1,058), Chatterbox Multilingual V3 (1,045), XTTS-v2 (1,015), Habibi TTS (998), Arabic F5-TTS (964), KaniTTS Arabic (922). Source: [Benchmark Almanac](https://www.benchmarkalmanac.com/benchmarks/arabic-tts-arena/).
- The arena's own team published a correction in August 2026: an overall Elo averaged across dialects hid real per-dialect differences, and one model looked unbeatable only because most prompts were in Gulf dialect ([HF blog, 7 Aug 2026](https://huggingface.co/blog/Navid-AI/arena-integrity)). This is the reason our harness reports every dialect separately and never a single combined score.
- **Habibi's benchmark** (7 subsets, 11k+ utterances) is the only open multi-dialect Arabic TTS evaluation set with manually verified transcripts.

---

## 4. Datasets usable for Egyptian Cairene training

| Dataset | Size | Speakers | Licence | Verdict |
|---|---|---|---|---|
| **NileTTS** | 38.1h, 8,571 train clips | 2 | **Apache-2.0** | Usable, including commercially. Chosen for this project. [HF](https://huggingface.co/datasets/KickItLikeShika/NileTTS-dataset), [arXiv 2602.15675](https://arxiv.org/abs/2602.15675) |
| Dahab (Cairene, female) | 134.7h, 59,505 clips | 1 | No licence declared | Cannot be shipped |
| Rabe3 diacritised Egyptian corpus | ~334h | mixed | Mixed: masri rows CC-BY-NC-4.0, others per source | Non-commercial only |
| ehabnegm "Masri 100h" | 100h | 1 | CC-BY-NC-4.0 | Non-commercial only |
| Lahgtna v2 | 3,000h, 13 dialects | many | No licence declared | Cannot be shipped |
| SADA (Saudi) | — | — | CC-BY-NC-SA-4.0 | Non-commercial; also the reason Habibi's SAU model is NC |
| MASC | 1M+ samples | many | CC-BY-4.0 | ASR corpus, MSA read speech; usable but not dialect TTS data |
| Common Voice Arabic | community | many | CC0 | Usable, but unlabelled dialects and noisy |

**NileTTS limitation, stated up front:** two speakers. A fine-tune on it adapts the model to Cairene pronunciation and prosody, but it also pulls the model toward those two voices. Any speaker-similarity number must therefore be read against a held-out reference speaker, and the write-up says so.

---

## 5. What this means for selling Arabic voice work

1. **Commercially shippable today:** Habibi's Apache-2.0 checkpoints (EGY, ALG, IRQ, MAR, MSA), SILMA v1, Chatterbox V3, VoxCPM2 base, KaniTTS Arabic, MOSS-TTS v1.5, Audar-TTS.
2. **Not shippable to a paying client:** XTTS-v2 (CPML), MMS-TTS (CC-BY-NC), Fish Speech S1 (CC-BY-NC-SA), Arabic-F5-TTS-v2 (non-commercial), VoxCPM2 Arabic adapters (non-commercial), Lahgtna (no licence).
3. **Dialect-specific work** is only defensible on Habibi (Apache checkpoints) or on a model we fine-tune ourselves from an Apache base on Apache data. That is exactly the recipe this repository documents.
4. **No open model covers all 21 Arabic varieties.** Anyone claiming 21-dialect coverage with open weights today is overstating. What exists: 12 dialect IDs (Habibi), 17 dialects in a non-commercial adapter set, MSA everywhere else.
