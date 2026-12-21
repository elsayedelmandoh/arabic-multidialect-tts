# Arabic TTS model sweep

A systematic sweep, not a keyword search. Every artefact below was queried directly at `https://huggingface.co/api/models/<id>` on 21 December 2026; the licence column is the `cardData.license` field of the weights repo, with `license_name` where the field is `other`. Dialect claims come from the model card. "GPU" means whether a run needs a CUDA device.

Rule: when the licence field and the card prose disagree, read which of the two is the specific statement. A publisher's explicit grant for a named checkpoint governs that checkpoint, and a blanket metadata default does not erase it; where the publisher has said nothing specific, the field is all there is. Either way the artefact is treated as unconfirmed until the publisher says it in writing, and the training data is read alongside the licence.

## A. Arabic-first models, by dialect

| Model id | Checkpoint | Dialects claimed | Weights licence | Commercial | GPU |
|---|---|---|---|---|---|
| `SWivid/Habibi-TTS` | `Specialized/EGY/model_100000.safetensors` | Egyptian | Repo field `cc-by-nc-sa-4.0`; card declares **Apache-2.0**; no per-checkpoint licence file | **Declared yes**; written confirmation and a data-chain check needed | yes |
| `SWivid/Habibi-TTS` | `Specialized/ALG`, `IRQ`, `MAR` | Algerian, Iraqi, Moroccan | Same: blanket field `cc-by-nc-sa-4.0`, card declares Apache-2.0 | **Declared yes**; confirmation needed | yes |
| `SWivid/Habibi-TTS` | `Specialized/MSA` | MSA | Same: blanket field `cc-by-nc-sa-4.0`, card declares Apache-2.0 | **Declared yes**; confirmation needed | yes |
| `SWivid/Habibi-TTS` | `Specialized/SAU`, `UAE` | Saudi, Emirati | `cc-by-nc-sa-4.0` (card and field agree) | **No** | yes |
| `SWivid/Habibi-TTS` | `Unified/model_200000.safetensors` | 12 dialect IDs | `cc-by-nc-sa-4.0` (card and field agree; the author cites SADA) | **No** | yes |
| `Rabe3/kemetone` | `kemetone.pth` (81.8M) | Egyptian Cairene | `apache-2.0` | **Yes** (voice modelled on a real person: voice rights separate) | CPU ok |
| `oddadmix/Nabra-82M-v0.1` | `kokoro_arabic.pth` | MSA | `apache-2.0` | Yes | CPU ok |
| `NAMAA-Space/NAMAA-Saudi-TTS` | Chatterbox-based | Saudi | `mit` | Yes | yes |
| `NAMAA-Space/NAMAA-Saudi-TTS-V2` |, | Saudi | `cc-by-nc-sa-4.0` | No | yes |
| `tokenaii/Replica-Harf-EG` | OmniVoice-based | Egyptian | `other` → `tokenai-custom-non-commercial` | **No** | yes |
| `tokenaii/Replica-Harf-SA` | OmniVoice-based | Saudi | same custom non-commercial | **No** | yes |
| `tokenaii/Replica-Harf-SY` | OmniVoice-based | Syrian | same custom non-commercial | **No** | yes |
| `oddadmix/chatterbox-egyptian-v0` | Chatterbox fine-tune | Egyptian | `mit` | Yes | yes |
| `oddadmix/lahgtna-chatterbox-v1` | Chatterbox fine-tune | EG, SA, MA, IQ (Lahgtna set) | `mit` | Yes | yes |
| `oddadmix/lahgtna-omnivoice-v2` | OmniVoice fine-tune | 13 dialects | **none declared** | No | yes |
| `ehabnegm/lahgtna-omnivoice-egyptian` | OmniVoice fine-tune | Egyptian | `apache-2.0` | Yes | yes |
| `AliAbdallah/egyptian-arabic-tts-chatterbox` | Chatterbox fine-tune | Egyptian | `apache-2.0` | Yes | yes |
| `oddadmix/tiny-voca-neural-egyptian-code-switching` | `tiny-voca-neural-egyptian-code-switching.pt`, 5.73M | Egyptian + code-switching | `apache-2.0` | Yes | **CPU** |
| `oddadmix/tiny-voca-neural-levantine-code-switching` | `tiny-voca-neural-levantine-code-switching.pt`, 5.73M, ONNX included | Levantine mix (Syrian, Lebanese, Jordanian, Palestinian) + code-switching | `apache-2.0` | Yes | **CPU** |
| `oddadmix/tiny-voca-neural-saudi-code-switching` | `tiny-voca-neural-saudi-code-switching.pt`, 5.73M, ONNX included | Saudi + code-switching | `apache-2.0` | Yes | **CPU** |
| `gijl/level-tts-ar` |, | Arabic (unspecified) | **none declared** | No | yes |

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
| Egyptian, if the voice must come from licensed audio | **KemeTone** (`Rabe3/kemetone`, Apache-2.0), or a fine-tune of it on licensed recordings | Chain is Apache end to end: KemeTone to `oddadmix/Nabra-82M-v0.1` to `hexgrad/Kokoro-82M`. The earlier advice here, cloning a NileTTS speaker, is withdrawn: NileTTS audio is synthesised with NotebookLM, so its `apache-2.0` tag is not a grant from the rights holder of that audio. |
| Egyptian, CPU-only | **`oddadmix/tiny-voca-neural-egyptian-code-switching`** (Apache-2.0, 5.73M) | The same architecture the Egyptian CPU package `egyptian-tts-tiny-voca` already uses. Measured at 11.7% CER on 12 Egyptian lines, behind the free Edge baseline; see the README. |
| Saudi | **`NAMAA-Space/NAMAA-Saudi-TTS`** (MIT), or **`oddadmix/tiny-voca-neural-saudi-code-switching`** (Apache-2.0, CPU) | V2 is NC. The tiny-voca Saudi checkpoint runs on a CPU thread and needs no GPU. |
| Levantine / Syrian | **`oddadmix/tiny-voca-neural-levantine-code-switching`** (Apache-2.0, 5.73M, CPU) | Corrected 21 Dec 2026: the earlier sweep missed this sibling of the Egyptian checkpoint. Both voices are synthetic, so no real person's voice is involved, and the licence file is in the repo. `tokenaii/Replica-Harf-SY` remains research-only. |
| MSA | **`silma-ai/silma-tts`** or **`openbmb/VoxCPM2`** (both Apache-2.0) | Permissive and multilingual. |
| Iraqi / Moroccan / Algerian | Habibi `Specialized/ALG`, `IRQ`, `MAR` | The authors declare Apache-2.0 for these; the blocker is the missing per-checkpoint licence file plus the data chain, not the grant. |

## E. Could not verify

- **Habibi per-dialect licences.** The card states that the unified, SAU and UAE checkpoints are CC-BY-NC-SA-4.0 and that ALG, EGY, IRQ, MAR and MSA are released under Apache 2.0; the repo metadata field is a blanket `cc-by-nc-sa-4.0` and there is no licence file inside any checkpoint folder; the author confirms in [discussion #1](https://huggingface.co/SWivid/Habibi-TTS/discussions/1) that the specialised checkpoints permit commercial use. The grant is therefore as declared, and what is unresolved is the paperwork (written confirmation) and the EGY data chain (MASC-EGY `cc-by-nc-4.0`, MGB-3 YouTube rights unstated). Sources: https://huggingface.co/api/models/SWivid/Habibi-TTS and https://huggingface.co/SWivid/Habibi-TTS/raw/main/README.md .
- **`gijl/level-tts-ar`**, no licence field, so it cannot be assessed at all.
- **`k2-fsa/OmniVoice`**, no licence field on the base model, which makes every fine-tune built on it questionable regardless of the fine-tune's own label.
- **`tokenaii/Replica-Harf-*`**, the custom licence has no link and no text on the repo; the name says non-commercial and that is all there is to go on.
- **Edge TTS commercial terms**, the service terms were not read in full; the statement above is the conservative reading.

## F. Measurement status

Measured so far on the 12 Egyptian lines of the fixed test set, one ASR pass (`faster-whisper small`, int8 on CPU): tiny-voca Egyptian 11.7% (female) and 11.9% (male) CER, Microsoft Edge `ar-EG` 6.4% (male) and 8.3% (female) as a free baseline. Habibi-EGY was measured earlier on four lines only (base 5.6%, fine-tune 8.8%), so it is not directly comparable with the twelve-line rows.

Still unmeasured: KemeTone, `chatterbox-egyptian-v0`, `lahgtna-chatterbox-v1`, and every dialect other than Egyptian and the three Levantine demo sentences. Those runs need a CUDA device; the engines are wired in `src/ttsbench/engines.py` and the notebooks drive them.
