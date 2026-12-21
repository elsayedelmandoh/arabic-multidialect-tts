# Licence review: what can be shipped to a paying client

Written for scoping client work, not as legal advice. Every verdict rests on the licence field the artefact itself declares on Hugging Face (`/api/models/<repo>` → `cardData.license`), cross-checked against the card and, where they disagree, resolved to the more restrictive reading.

Checked 20 December 2026. Revised after a correction: an earlier version treated Habibi's specialised checkpoints as Apache-2.0 on the strength of README prose. The artefact licence field says otherwise. See section 5.

---

## 1. Verdict table

| Model | Licence field | Can a paying client use it? |
|---|---|---|
| **Habibi-TTS**, every checkpoint (Unified, SAU, UAE, ALG, EGY, IRQ, MAR, MSA) | `cc-by-nc-sa-4.0` | **No**, not without written confirmation from the authors. The README claims Apache-2.0 for ALG/EGY/IRQ/MAR/MSA, but no per-checkpoint licence file exists and the repository licence is CC-BY-NC-SA-4.0. |
| **SILMA TTS v1** (`silma-ai/silma-tts`) | `apache-2.0` | **Yes** |
| **KemeTone** (`Rabe3/kemetone`) | `apache-2.0` | **Weights yes, voice not established.** Apache-2.0 exactly as the card states it: `license` field `apache-2.0`, specifications table "Licence | Apache 2.0", and "Released under Apache 2.0, inheriting the licence of the Kokoro architecture it builds on"; no separate LICENSE file is published ([card](https://huggingface.co/Rabe3/kemetone)). 81.8M, Egyptian Cairene, CPU. The card's Responsible use section says "This voice is modelled on a real person. Please treat it accordingly:" and sets conditions on use, but it names no one and it is not a consent from the person whose voice it is, so the voice needs its own permission before client delivery. |
| **Nabra-82M** (`oddadmix/Nabra-82M-v0.1`) | `apache-2.0` | **Yes**, MSA, single female voice; same voice-rights caveat. |
| **Chatterbox Multilingual V3** (`ResembleAI/chatterbox`) | `mit` | **Yes** |
| **VoxCPM2 base** (`openbmb/VoxCPM2`) | `apache-2.0` | **Yes** |
| **MOSS-TTS v1.5** (`OpenMOSS-Team/MOSS-TTS-v1.5`) | `apache-2.0` | **Yes** |
| **KaniTTS Arabic** (`nineninesix/kani-tts-400m-ar`) | `other` | **Not confirmed.** Card says Apache 2.0; the weights artefact says `other`. Confirm with the publisher first. |
| **Audar-TTS-V1-Flash** (`audarai/Audar-TTS-V1-Flash`) | `other` (AudarAI Open License v1.0) | **Yes under its custom licence**, which the publisher describes as free for commercial use. Redistribution is conditional; read the 371-line licence before shipping. |
| **VoxCPM2 Arabic dialect adapters** (`VoxCPM-Kernel/VoxCPM2-Arabic-Dialects`) | `apache-2.0`, but trained on CC-BY-NC-SA data and the serving wrapper says non-commercial | **No** |
| **XTTS-v2** (`coqui/XTTS-v2`) | `other` = CPML 1.0.0 | **No**: "allows only non-commercial use of a machine learning model and its outputs" |
| **MMS-TTS-ara** (`facebook/mms-tts-ara`) | `cc-by-nc-4.0` | **No** |
| **Fish Speech S1-mini** (`fishaudio/openaudio-s1-mini`) | `cc-by-nc-sa-4.0` | **No** |
| **Arabic-F5-TTS-v2** (`IbrahimSalah/Arabic-F5-TTS-v2`) | `fair-noncommercial-research-license` | **No** |
| **Lahgtna** (`oddadmix/lahgtna-omnivoice-v2`) | none declared | **No.** No licence means all rights reserved. |

---

## 2. What this project's fine-tune inherits

The Egyptian fine-tune starts from `SWivid/Habibi-TTS` `Specialized/EGY`, whose artefact licence is **CC-BY-NC-SA-4.0**. Data is NileTTS (Apache-2.0). The restrictive side wins:

- **The fine-tuned weights are non-commercial and share-alike.** They may be released under CC-BY-NC-SA-4.0 for research and portfolio use. They may not be published as Apache-2.0 and may not be sold or shipped to a client as things stand.
- Every document in this repository says that, and the README does not claim a commercial licence for the weights.

Two routes to a commercially shippable Egyptian voice, both honest:

1. **Ask the Habibi authors** to confirm in writing that `Specialized/EGY` is Apache-2.0 as their README states, and to attach a licence file to the checkpoint. If they do, the chain becomes clean.
2. **Fine-tune a base whose artefact licence is permissive**, SILMA v1 (Apache-2.0), VoxCPM2 base (Apache-2.0), MOSS-TTS v1.5 (Apache-2.0), Chatterbox (MIT), on Apache-2.0/CC0 Egyptian data (NileTTS, Common Voice). None of these ships an Egyptian checkpoint, so the fine-tune would be doing more work (MSA to Egyptian adaptation), but the licence chain would be clean from end to end.

---

## 3. Why the field beats the prose

Three of the models above have a licence field that contradicts a friendlier claim somewhere else in the same repository:

- Habibi: field `cc-by-nc-sa-4.0`, README says five checkpoints are Apache-2.0.
- KaniTTS Arabic: field `other`, card body says "License: Apache 2.0".
- VoxCPM2 Arabic adapters: field `apache-2.0`, wrapper repo says non-commercial and the training set is CC-BY-NC-SA.

A client contract will be read against the licence attached to the artefact that was delivered. A README sentence is not a licence grant, and a permissive field on a derivative trained on NC data does not launder the data's terms. Hence the rule at the top of the survey: when field and prose disagree, take the restrictive reading until the publisher confirms.

---

## 4. Dataset licences that flow into the weights

| Dataset | Licence | Effect |
|---|---|---|
| NileTTS (38.1h Egyptian) | Apache-2.0 | Clean |
| Common Voice Arabic | CC0 | Clean |
| MASC (`abdusah/masc`, `arbml/MASC`) | `cc-by-nc-4.0` on `abdusah/masc`; `arbml/MASC` publishes no card or licence field | Non-commercial: cannot flow into shipped weights |
| SADA | CC-BY-NC-SA-4.0 | Non-commercial, share-alike |
| Lahgtna v2, Dahab, Rabe3 (mixed) | none / NC | Cannot be used for shipped or openly relicensed weights |

---

## 5. Correction record

**20 December 2026.** The first version of this document, and of `survey.md`, listed Habibi EGY/ALG/IRQ/MAR/MSA as Apache-2.0 and therefore commercially usable. That came from the repository README. The Hugging Face licence field for `SWivid/Habibi-TTS` is `cc-by-nc-sa-4.0`, and there is no per-checkpoint licence file. All Habibi verdicts are corrected to non-commercial, and the fine-tune's own licence with them. The error leaned permissive, which is the direction that creates liability; it is corrected before anything reached a client.

**21 December 2026.** MASC was listed in section 4 as CC-BY-4.0, "Attribution", and therefore usable. Its Hugging Face licence field is `cc-by-nc-4.0` on `abdusah/masc` (https://huggingface.co/api/datasets/abdusah/masc), and `arbml/MASC` publishes no card and no licence field at all (https://huggingface.co/api/datasets/arbml/MASC). MASC is non-commercial and cannot flow into shipped weights. It is also 18.5 h of the training data behind Habibi's Egyptian checkpoint, which is a further reason that checkpoint's data chain does not clear for client work. No verdict in section 1 changed, because no model in this repository was marked shippable on the strength of MASC.

---

## 6. Voice cloning is a separate permission

A model licence never grants the right to clone a person's voice. Written consent from the speaker, disclosure that the audio is synthetic, and the client's local rules (EU AI Act transparency, US right-of-publicity and FTC impersonation rules) apply on top of whatever the model allows.
