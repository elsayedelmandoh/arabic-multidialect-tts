# Licence review: what can be shipped to a paying client

This is an engineering review of the licences attached to Arabic TTS models and datasets, written so a client project can be scoped without legal surprises. It is not legal advice; for a contract above a few thousand dollars, a lawyer reads the primary texts linked here.

Checked 20 December 2026.

---

## 1. The short version

| Question | Answer |
|---|---|
| Can we ship a voice product built on **XTTS-v2**? | **No.** The Coqui Public Model License 1.0.0 restricts the model *and its outputs* to non-commercial use. Code licence (MPL-2.0) does not remove the weights restriction. |
| On **Habibi**? | **Yes for the EGY, ALG, IRQ, MAR and MSA checkpoints** (Apache-2.0). **No for the Unified, SAU and UAE checkpoints** (CC-BY-NC-SA-4.0, because of SADA and Mixat data). |
| On **Chatterbox Multilingual V3**? | **Yes** (MIT), with attribution. |
| On **SILMA TTS v1**? | **Yes** (weights Apache-2.0, code MIT). |
| On **VoxCPM2 base**? | **Yes** (Apache-2.0). **No** for the VoxCPM2 Arabic dialect adapters (non-commercial, permission required). |
| On **KaniTTS Arabic**? | **Yes** (Apache-2.0). |
| On **MOSS-TTS v1.5**? | **Yes** (Apache-2.0). |
| On **Audar-TTS-V1-Flash**? | **Yes**, under the AudarAI Open License v1.0, which the publisher describes as free for commercial use, redistribution and modification. Read the terms before shipping. |
| On **MMS-TTS-ara**, **Fish Speech S1**, **Arabic-F5-TTS-v2**, **Lahgtna**? | **No.** CC-BY-NC-4.0, CC-BY-NC-SA-4.0, an explicit non-commercial licence, and no licence declared, respectively. |
| Can we ship **our own fine-tune** of Habibi-EGY trained on NileTTS? | **Yes.** Base checkpoint Apache-2.0, training data Apache-2.0, our weights released Apache-2.0. |

---

## 2. Model licences in detail

### Apache-2.0 (commercial use allowed)
Applies to: Habibi EGY / ALG / IRQ / MAR / MSA checkpoints; SILMA TTS v1 weights; VoxCPM2 base; KaniTTS Arabic; MOSS-TTS v1.5; our fine-tuned weights.

Obligations that matter in a client delivery:
- keep the copyright and licence notice, and ship the NOTICE file if the model provides one;
- state what you changed (a fine-tune is a modified work);
- the patent grant is one-way: if the client sues over patents in the model, the grant ends.

### MIT (commercial use allowed)
Applies to: Chatterbox Multilingual V3 weights; Habibi's training and inference code; SILMA's code.

Obligation: include the copyright notice and permission text. Chatterbox embeds a PerTh watermark in generated audio; it is part of the model's behaviour and should be disclosed to a client rather than removed.

### Coqui Public Model License 1.0.0 (non-commercial)
Applies to: XTTS-v2 weights. "This license allows only non-commercial use of a machine learning model and its outputs" ([licence text](https://huggingface.co/coqui/XTTS-v2/raw/main/LICENSE.txt)). Client work, paid demos, or a product that earns money are out. Research, internal evaluation and non-commercial portfolio samples are in.

### CC-BY-NC-SA-4.0 (non-commercial, share-alike)
Applies to: Habibi Unified / SAU / UAE checkpoints; VoxCPM2 Arabic dialect adapters and their training set; Fish Speech S1-mini.

Two traps: **SA** means a derivative model must carry the same licence, so a fine-tune of the SAU checkpoint cannot be relicensed Apache-2.0; **NC** covers the model and, conservatively, its outputs. Anything a client pays for is out.

### CC-BY-NC-4.0
Applies to: MMS-TTS-ara, several Egyptian datasets. Non-commercial only; no share-alike.

### No licence declared
Applies to: Lahgtna (model and v2 dataset), Dahab dataset, Rabeh's 334h Egyptian corpus as a whole. No licence means all rights reserved by default. These cannot be used in anything shipped, and should not be used to train weights we then publish as open.

---

## 3. Dataset licences that flow into the weights

A model fine-tuned on a dataset inherits the dataset's restrictions in practice, even when the base checkpoint is permissive.

| Dataset | Licence | Effect on a fine-tuned model |
|---|---|---|
| NileTTS (38.1h Egyptian) | Apache-2.0 | Fine-tuned weights can be released Apache-2.0 and used commercially. |
| Common Voice Arabic | CC0 | No restrictions; attribution is polite, not required. |
| MASC | CC-BY-4.0 | Attribution required; commercial use allowed. |
| SADA | CC-BY-NC-SA-4.0 | Anything trained on it is non-commercial and share-alike. This is why Habibi's SAU model is NC. |
| Lahgtna v2, Dahab, masri 100h (NC), Rabe3 mixed | none / NC | Cannot be used for shipped or openly relicensed weights. |

**Our project's chain:** Habibi-EGY (Apache-2.0) + NileTTS (Apache-2.0) → fine-tuned weights released **Apache-2.0**, code **MIT**. That is the cleanest chain available today for Egyptian Arabic and it is the one documented in `docs/finetune.md`.

---

## 4. Voice cloning: separate from the model licence

A permissive model licence says nothing about the voice you clone.

- **Consent:** only clone a voice with written permission from the speaker, or use a voice that is explicitly licensed for synthesis. This repository uses a speaker from the Habibi benchmark corpus (Apache-2.0) for the cloning test, never a private recording.
- **Disclosure:** state that the audio is synthetic wherever it is published or delivered. Chatterbox's PerTh watermark and similar provenance tools should stay in place.
- **Local rules:** Egypt has no dedicated voice-cloning statute yet, but personality rights and the general anti-fraud provisions apply. For EU clients, the AI Act requires disclosure of synthetic audio. For US clients, state-level right-of-publicity laws and the FTC's impersonation rule are the relevant ones.
- **Client contracts:** put the voice licence, the disclosure duty and the model's own licence into the statement of work. A client who asks for an unlicensed celebrity voice is asking for a lawsuit, not a feature.

---

## 5. Checklist before any paid delivery

1. Which checkpoint exactly? Name the file and the licence attached to *that* checkpoint, not the repository's headline licence.
2. Which data trained it? If the answer is "not disclosed", treat the model as non-commercial until proven otherwise.
3. Does the output need to be commercially usable? If yes, XTTS-v2, MMS, Fish S1, Arabic-F5-TTS-v2, VoxCPM2 Arabic adapters and Lahgtna are out.
4. Who owns the cloned voice, and where is the written permission?
5. Are notices and attributions in the delivered package (Apache NOTICE, MIT text, dataset citations)?
6. Is the synthetic-audio disclosure in the product UI or the delivered files?

---

## 6. What we will not claim

- That any open model here covers 21 Arabic dialects. The honest count is 12 dialect IDs (Habibi), 17 in a non-commercial adapter set, MSA everywhere else.
- That we trained a TTS model from scratch. This project fine-tunes an existing Apache-2.0 checkpoint on Apache-2.0 Egyptian data, and every document says so.
- That a non-commercial checkpoint can be used for client work, even if the demo sounds better.
