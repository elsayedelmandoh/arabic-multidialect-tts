# Licence review: what can be shipped to a paying client

Written for scoping client work, not as legal advice. Every verdict starts from the licence field the artefact declares on Hugging Face (`/api/models/<repo>` → `cardData.license`) and is read together with the card's own statements, the code licence and the training data. Where field and card disagree, section 3 says which one governs and why.

Checked 21 December 2026. Revised twice, both recorded in section 5. The second revision follows the authors' explicit per-checkpoint statement on the Habibi card instead of the repository's blanket licence field, and moves NileTTS out of the usable list.

---

## 1. Verdict table

| Model | Licence field | Can a paying client use it? |
|---|---|---|
| **Habibi-TTS**, per checkpoint | Unified, SAU, UAE: `cc-by-nc-sa-4.0`. ALG, EGY, IRQ, MAR, MSA: **Apache-2.0 declared by the authors** | **Declared yes for EGY and MSA, with written confirmation and a data-chain check before delivery.** The card states that the unified, SAU and UAE checkpoints are CC-BY-NC-SA-4.0 and that ALG, EGY, IRQ, MAR and MSA are released under Apache 2.0; the code is MIT; and the author confirms in discussion #1 that the specialised checkpoints permit commercial use. The repository metadata field is a blanket `cc-by-nc-sa-4.0` and does not override the card's explicit per-checkpoint grant. What is missing is a licence file inside each checkpoint folder, which a client legal review will ask for in writing, and the EGY training data chain, which section 2 sets out. |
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

The Egyptian fine-tune starts from `SWivid/Habibi-TTS` `Specialized/EGY`, which the authors declare Apache-2.0 on the card. Data is NileTTS, which is synthetic audio carrying an uploader-set `apache-2.0` tag (see section 4). The grant is not the blocker. Three things around it are:

- **No licence file inside the checkpoint folder.** The per-checkpoint statement lives in the card's prose, and the repository metadata field is a blanket `cc-by-nc-sa-4.0`, so a client legal review will want the authors' confirmation in writing before it signs off.
- **The EGY training data chain.** That checkpoint was trained on MASC-EGY (18.5 h, field `cc-by-nc-4.0`), MGB-3 (8.3 h of YouTube audio, rights unstated), SADA-EGY (2.1 h, CC-BY-NC-SA-4.0), FLEURS (8.2 h, CC-BY-4.0) and Omnilingual (25.1 h, CC-BY-4.0). Two of those five are not clean for a paid deliverable.
- **The base checkpoint.** Habibi is fine-tuned from `SWivid/F5-TTS`, whose weights are `cc-by-nc-4.0` ([field](https://huggingface.co/api/models/SWivid/F5-TTS)), which a reviewer may raise about weight lineage even where the authors grant Apache-2.0 on their own checkpoint.

So the fine-tuned weights may be released as Apache-2.0 on the strength of the authors' declaration, but this repository keeps one gate before any paid delivery: written confirmation of the per-checkpoint grant, and the client's position on the MASC-EGY and MGB-3 part of the training data. The fine-tune's own data does not clear that gate either, because NileTTS is synthetic: the run stands as a measurement, not as a deliverable.

Two routes to a commercially shippable Egyptian voice, both honest:

1. **Ask the Habibi authors** to confirm the per-checkpoint Apache-2.0 grant in writing and to attach a licence file to `Specialized/EGY`. That closes the evidentiary gap; the MASC-EGY and MGB-3 question in the data chain stays open either way.
2. **Fine-tune a base whose artefact licence is permissive**, SILMA v1 (Apache-2.0), VoxCPM2 base (Apache-2.0), MOSS-TTS v1.5 (Apache-2.0), Chatterbox (MIT), on Egyptian data that is licensed or CC0 (Common Voice, or licensed recordings bought or commissioned). None of these ships an Egyptian checkpoint, so the fine-tune would be doing more work (MSA to Egyptian adaptation), but the licence chain would be clean from end to end.

---

## 3. When the field beats the prose, and when it does not

Three of the models above have a licence field that contradicts a friendlier claim somewhere else in the same repository:

- Habibi: field `cc-by-nc-sa-4.0`, while the card names five checkpoints as Apache-2.0 and the author confirms it in discussion #1. Here the specific per-checkpoint statement is the grant and the blanket field is a default, so the grant governs, subject to written confirmation and to the data chain in section 2.
- KaniTTS Arabic: field `other`, card body says "License: Apache 2.0".
- VoxCPM2 Arabic adapters: field `apache-2.0`, wrapper repo says non-commercial and the training set is CC-BY-NC-SA.

A client contract will be read against the licence attached to the artefact that was delivered, and a permissive field on a derivative trained on NC data does not launder the data's terms. Where the publisher has made a specific statement about a named checkpoint, that statement is the grant and a blanket default field does not erase it; where the publisher has said nothing specific, the field is all there is. Either way, get it in writing before a paid delivery, and read the training data, not only the licence.

---

## 4. Dataset licences that flow into the weights

| Dataset | Licence | Effect |
|---|---|---|
| NileTTS (38.1h Egyptian) | `apache-2.0` tag set by the uploader; the audio is synthetic (Gemini and Claude content, NotebookLM voices, Whisper transcripts, ECAPA-TDNN diarisation) | Not usable: the tag is not a grant from the rights holder of the generated audio, so it cannot be the basis of delivered weights |
| Common Voice Arabic | CC0 | Clean |
| MASC (`abdusah/masc`, `arbml/MASC`) | `cc-by-nc-4.0` on `abdusah/masc`; `arbml/MASC` publishes no card or licence field | Non-commercial: cannot flow into shipped weights |
| SADA | CC-BY-NC-SA-4.0 | Non-commercial, share-alike |
| Lahgtna v2, Dahab, Rabe3 (mixed) | none / NC | Cannot be used for shipped or openly relicensed weights |

---

## 5. Correction record

**20 December 2026.** The first version of this document, and of `survey.md`, listed Habibi EGY/ALG/IRQ/MAR/MSA as Apache-2.0 and therefore commercially usable. That came from the repository README. The Hugging Face licence field for `SWivid/Habibi-TTS` is `cc-by-nc-sa-4.0`, and there is no per-checkpoint licence file. All Habibi verdicts are corrected to non-commercial, and the fine-tune's own licence with them. The error leaned permissive, which is the direction that creates liability; it is corrected before anything reached a client.

**21 December 2026.** MASC was listed in section 4 as CC-BY-4.0, "Attribution", and therefore usable. Its Hugging Face licence field is `cc-by-nc-4.0` on `abdusah/masc` (https://huggingface.co/api/datasets/abdusah/masc), and `arbml/MASC` publishes no card and no licence field at all (https://huggingface.co/api/datasets/arbml/MASC). MASC is non-commercial and cannot flow into shipped weights. It is also 18.5 h of the training data behind Habibi's Egyptian checkpoint, which is a further reason that checkpoint's data chain does not clear for client work. No verdict in section 1 changed, because no model in this repository was marked shippable on the strength of MASC.

**21 December 2026, Habibi read per checkpoint.** This document previously said every Habibi checkpoint is non-commercial because of its licence. That read the repository's blanket `cc-by-nc-sa-4.0` metadata field as the licence. The card states explicitly that the unified, SAU and UAE checkpoints are CC-BY-NC-SA-4.0 and that ALG, EGY, IRQ, MAR and MSA are released under Apache 2.0, the code is MIT, and the author confirms in discussion #1 that the specialised checkpoints permit commercial use. The record now follows the per-checkpoint grant: EGY and MSA are declared Apache-2.0 by the authors, and what remains is written confirmation plus the EGY data chain (MASC-EGY, MGB-3) and the F5-TTS base, as section 2 sets out. Sources: https://huggingface.co/api/models/SWivid/Habibi-TTS , https://huggingface.co/SWivid/Habibi-TTS/raw/main/README.md , https://huggingface.co/SWivid/Habibi-TTS/discussions/1 , https://huggingface.co/api/models/SWivid/F5-TTS .

**21 December 2026, NileTTS moved out of the usable list.** Section 4 listed NileTTS as "Apache-2.0 / Clean". Its card's Data Collection Pipeline section says the content was generated by Gemini and Claude, the audio synthesised with NotebookLM, the transcripts produced with Whisper Large and the speakers separated with ECAPA-TDNN, and it describes the audio as generated synthetically rather than recorded from human speakers. An uploader's Apache-2.0 tag over audio generated by a Google product is not a grant from the rights holder of that audio, so NileTTS cannot be the basis of client deliverable weights. What that leaves for Egyptian Cairene is set out in `survey.md` section 4: a clean Apache chain through KemeTone, plus licensed recordings bought or commissioned. Source: https://huggingface.co/datasets/KickItLikeShika/NileTTS-dataset/raw/main/README.md .

---

## 6. Voice cloning is a separate permission

A model licence never grants the right to clone a person's voice. Written consent from the speaker, disclosure that the audio is synthetic, and the client's local rules (EU AI Act transparency, US right-of-publicity and FTC impersonation rules) apply on top of whatever the model allows.
