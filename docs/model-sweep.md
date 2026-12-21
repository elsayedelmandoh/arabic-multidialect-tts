# Arabic TTS model sweep

A systematic sweep, not a keyword search. Every artefact below was queried directly at `https://huggingface.co/api/models/<id>` on 21 December 2026; the licence column is the `cardData.license` field of the weights repo, with `license_name` where the field is `other`. Dialect claims come from the model card. "GPU" means whether a run needs a CUDA device.

Rule: when the licence field and the card prose disagree, the field wins and the artefact is treated as the more restrictive of the two.

## A. Arabic-first models, by dialect

| Model id | Checkpoint | Dialects claimed | Weights licence | Commercial | GPU |
|---|---|---|---|---|---|
| `SWivid/Habibi-TTS` | `Specialized/EGY/model_100000.safetensors` | Egyptian | `cc-by-nc-sa-4.0` (repo field; README claims Apache-2.0, **no per-checkpoint licence file exists**) | **No** | yes |
| `SWivid/Habibi-TTS` | `Specialized/ALG`, `IRQ`, `MAR` | Algerian, Iraqi, Moroccan | same repo field | **No** | yes |
| `SWivid/Habibi-TTS` | `Specialized/MSA`, `SAU`, `UAE` | MSA, Saudi, Emirati | same repo field | **No** | yes |
| `SWivid/Habibi-TTS` | `Unified/model_200000.safetensors` | 12 dialect IDs | same repo field | **No** | yes |
| `Rabe3/kemetone` | `kemetone.pth` (81.8M) | Egyptian Cairene | `apache-2.0` | **Yes** (voice modelled on a real person: voice rights separate) | CPU ok |
| `oddadmix/Nabra-82M-v0.1` | `kokoro_arabic.pth` | MSA | `apache-2.0` | Yes | CPU ok |
| `NAMAA-Space/NAMAA-Saudi-TTS` | Chatterbox-based | Saudi | `mit` | Yes | yes |
| `NAMAA-Space/NAMAA-Saudi-TTS-V2` | — | Saudi | `cc-by-nc-sa-4.0` | No | yes |
| `tokenaii/Replica-Harf-EG` | OmniVoice-based | Egyptian | `other` → `tokenai-custom-non-commercial` | **No** | yes |
| `tokenaii/Replica-Harf-SA` | OmniVoice-based | Saudi | same custom non-commercial | **No** | yes |
| `tokenaii/Replica-Harf-SY` | OmniVoice-based | Syrian | same custom non-commercial | **No** | yes |
| `oddadmix/chatterbox-egyptian-v0` | Chatterbox fine-tune | Egyptian | `mit` | Yes | yes |
| `oddadmix/lahgtna-chatterbox-v1` | Chatterbox fine-tune | EG, SA, MA, IQ (Lahgtna set) | `mit` | Yes | yes |
| `oddadmix/lahgtna-omnivoice-v2` | OmniVoice fine-tune | 13 dialects | **none declared** | No | yes |
| `ehabnegm/lahgtna-omnivoice-egyptian` | OmniVoice fine-tune | Egyptian | `apache-2.0` | Yes | yes |
| `AliAbdallah/egyptian-arabic-tts-chatterbox` | Chatterbox fine-tune | Egyptian | `apache-2.0` | Yes | yes |
| `oddadmix/tiny-voca-neural-egyptian-code-switching` | 18M, ONNX-ready | Egyptian + code-switching | `apache-2.0` | Yes | **CPU** |
| `gijl/level-tts-ar` | — | Arabic (unspecified) | **none declared** | No | yes |

## B. Multilingual models that list Arabic

| Model id | Arabic coverage | Weights licence | Commercial | GPU |
|---|---|---|---|---|
| `coqui/XTTS-v2` | Arabic (MSA in practice), 17 languages | `other` → CPML 1.0.0 | **No** (outputs included) | yes |
| `ResembleAI/chatterbox` (Multilingual V3) | Arabic, 21 languages + 4 non-Arabic dialect packs | `mit` | Yes | yes |
| `openbmb/VoxCPM2` | Arabic, 30 languages | `apache-2.0` | Yes | yes (2B) |
| `OpenMOSS-Team/MOSS-TTS-v1.5` | Arabic, 31 languages | `apache-2.0` | Yes | yes (8B family) |
| `silma-ai/silma-tts` | MSA + English, cloning from <8 s | `apache-2.0` | Yes | yes |
| `nineninesix/kani-tts-400m-ar` | Arabic (wants diacritics) | `other` (card says Apache 2.0) | Unconfirmed | yes |
| `audarai/Audar-TTS-V1-Flash` | MSA + Gulf | `other` → AudarAI Open v1.0 | Yes under custom terms | CPU ok (GGUF) |
| `facebook/mms-tts-ara` | MSA, one speaker | `cc-by-nc-4.0` | No | CPU ok |
| `k2-fsa/OmniVoice` | multilingual (Arabic listed by third-party fine-tunes) | **none declared** | No | yes |
| `SWivid/F5-TTS` (base) | no Arabic; the Arabic variants are community fine-tunes | `cc-by-nc-4.0` (Emilia-trained) | No | yes |

## C. No weights at all

| Option | Voices | Licence | Commercial | GPU |
|---|---|---|---|---|
| **Microsoft Edge read-aloud TTS** (`edge-tts`) | `ar-EG-SalmaNeural`, `ar-EG-ShakirNeural`, `ar-SA-*`, `ar-SY-*`, `ar-JO-*`, `ar-AE-*` and more | Not open weights. Use is governed by Microsoft's service terms for the Edge read-aloud feature; there is no licence for standalone commercial synthesis | **No**, not as a product voice | none |

Edge TTS is the baseline we should have measured first: free, instant, no hosting. It belongs in the comparison as a reference point, not as something to ship.

## D. What I would pick, per dialect

| Dialect | Pick | Why |
|---|---|---|
| Egyptian | **KemeTone** (`Rabe3/kemetone`, Apache-2.0) | The only Egyptian model with a permissive weights licence and no training needed. Voice rights are a separate conversation. |
| Egyptian, if the voice must come from licensed audio | **`oddadmix/chatterbox-egyptian-v0`** (MIT) or **`AliAbdallah/egyptian-arabic-tts-chatterbox`** (Apache-2.0) cloning a NileTTS speaker | MIT/Apache weights + Apache-2.0 reference audio = a chain a client can accept. |
| Egyptian, CPU-only | **`oddadmix/tiny-voca-neural-egyptian-code-switching`** (Apache-2.0, 18M) | Already packaged for CPU in `egyptian-tts-tiny-voca`. |
| Saudi | **`NAMAA-Space/NAMAA-Saudi-TTS`** (MIT) | The only Saudi model with a permissive field; V2 is NC. |
| Levantine / Syrian | **`tokenaii/Replica-Harf-SY`** only for research; nothing shippable | Its licence is explicitly non-commercial. |
| MSA | **`silma-ai/silma-tts`** or **`openbmb/VoxCPM2`** (both Apache-2.0) | Permissive and multilingual. |
| Iraqi / Moroccan / Algerian | nothing shippable today | Habibi's checkpoints are NC at the artefact level. |

## E. Could not verify

- **Habibi per-dialect licences.** The parent's correction says the EGY checkpoint is Apache-2.0 per the model card. The card does say that in prose. The weights artefact still declares `cc-by-nc-sa-4.0`, and there is no per-checkpoint LICENSE file anywhere in the repo, so the Apache claim is not attached to anything a client could point at. Until the authors publish a licence file on the checkpoint or confirm in writing, the safe verdict is non-commercial. This is a question for the authors, not something a table can settle.
- **`gijl/level-tts-ar`** — no licence field, so it cannot be assessed at all.
- **`k2-fsa/OmniVoice`** — no licence field on the base model, which makes every fine-tune built on it questionable regardless of the fine-tune's own label.
- **`tokenaii/Replica-Harf-*`** — the custom licence has no link and no text on the repo; the name says non-commercial and that is all there is to go on.
- **Edge TTS commercial terms** — the service terms were not read in full; the statement above is the conservative reading.

## F. Measurement status

The four Egyptian sentences were already measured for Habibi-EGY base and its fine-tune (base CER 5.6%, fine-tune 8.8%, so the fine-tune made it worse). The rest of this table is unmeasured: no GPU in this environment. The engines are wired in `src/ttsbench/engines.py` and the notebooks run them, but the numbers have to come from a Colab run.
