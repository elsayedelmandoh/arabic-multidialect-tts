# Dialect coverage: what we can sell, and what we cannot

One question: of the Arabic dialects a client could ask for, which can we deliver today with a licence that permits commercial use?

**The rule.** Licence read from the weights artefact's own field (`cardData.license` at `https://huggingface.co/api/models/<id>`), never from card prose. A dialect is **Covered** only when a model exists for it *and* its licence permits commercial use. Where the only model is non-commercial, unlicensed, or built on a non-commercial base, the state is **Not covered** and the reason names the blocker. A row that says Not covered is worth more than a row that flatters us.

Checked 21 December 2026.

**The answer, in one line: five of the twenty dialects below can be sold today without qualification.** Seven more are partial, and eight cannot be sold at all.

## The table

| Dialect | Region | Model that covers it | Licence | Commercial | State | Note |
|---|---|---|---|---|---|---|
| MSA | pan-Arab | `silma-ai/silma-tts`, `oddadmix/Nabra-82M-v0.1`, `openbmb/VoxCPM2`, `OpenMOSS-Team/MOSS-TTS-v1.5` | Apache-2.0 (all four) | Yes | **Covered** | Four independent options. |
| Egyptian (Cairene) | Egypt | `Rabe3/kemetone`, `oddadmix/tiny-voca-neural-egyptian-code-switching`, `oddadmix/chatterbox-egyptian-v0`, `AliAbdallah/egyptian-arabic-tts-chatterbox` | Apache-2.0, Apache-2.0, MIT, Apache-2.0 | Yes | **Covered** | Measured: tiny-voca 11.7% and 11.9% CER against the Edge baseline's 6.4% and 8.3% on the same twelve lines. KemeTone's number is pending a GPU run. |
| Saudi / Gulf | Gulf | `NAMAA-Space/NAMAA-Saudi-TTS`, `oddadmix/tiny-voca-neural-saudi-code-switching`, `oddadmix/Nabra-Saudi-82M`, `Wittify/Fasee7-Najdi-Small` | MIT, Apache-2.0, Apache-2.0, Apache-2.0 | Yes | **Covered** | Najdi is a Saudi sub-dialect, so it counts here rather than as its own row. |
| Emirati | Gulf | `vadimbelsky/arabic-emirati-female-piper`, `vadimbelsky/qwen3.5-TTS-Emirati`, `OpenVoiceOS-Model-Exports/vits-ar_ae-emirati_female-espeak` | MIT, Apache-2.0, MIT | Yes | **Covered** | The piper voice is the most downloaded Emirati artefact in the sweep (about 7k) and piper runs on a CPU. |
| Levantine (as a mix) | Levant | `oddadmix/tiny-voca-neural-levantine-code-switching` | Apache-2.0 | Yes | **Covered** | One model covering Syrian, Lebanese, Jordanian and Palestinian forms together. Measured 0.0% to 13.5% CER on three demo lines. A mix, not a per-country voice. |
| Syrian | Levant | the Levantine mix; `tokenaii/Replica-Harf-SY` | Apache-2.0; custom non-commercial | Mix yes, Replica no | **Partial** | No Syrian-only checkpoint with a permissive licence. Replica-Harf-SY is explicitly non-commercial. |
| Lebanese | Levant | the Levantine mix; `abdullahaml/VoxCPM2-lebanese-chef-lora-step2000` | Apache-2.0; Apache-2.0 | Yes | **Partial** | The LoRA is a single speaker with no usage record and no quality evidence; the mix is the safer option. |
| Jordanian | Levant | the Levantine mix | Apache-2.0 | Yes | **Partial** | Mix only. |
| Palestinian | Levant | the Levantine mix | Apache-2.0 | Yes | **Partial** | Mix only. |
| Iraqi | Mesopotamia | `oddadmix/lahgtna-chatterbox-v1` | MIT | Yes | **Partial** | A cloning model that lists Iraqi among its dialects. Needs a reference clip whose own rights are separate, and it is not yet scored. |
| Moroccan (Darija) | Maghreb | `oddadmix/lahgtna-chatterbox-v1` | MIT | Yes | **Partial** | Same cloning caveat. No Moroccan-only checkpoint is public. |
| Sudanese | Sudan | `MuntasirElagami/sudanese-chatterbox` | MIT | Yes | **Partial, in test** | MIT fine-tune of `lahgtna-chatterbox-v1` on 4.7 h of openly licensed Sudanese speech. The author reports Whisper CER 0.264 against 0.474 for its base and 0.126 for real Sudanese speech; those are the author's numbers, not ours. We are testing it now: four hand-written Sudanese sentences in `data/sentences/sudanese.txt`, engine `sudanese_chatterbox` in the harness, one command on the GPU slot. |
| Algerian | Maghreb | none | - | - | **Not covered** | The only Algerian checkpoint is Habibi `Specialized/ALG`, and its weights artefact is `cc-by-nc-sa-4.0`. |
| Tunisian | Maghreb | `amenIKh/Tunisian_TTS` | **no licence field** | No | **Not covered** | A model with no declared licence cannot be sold, whatever it does. |
| Libyan | Maghreb | none found | - | - | **Not covered** | No TTS artefact for Libyan Arabic was found in the sweep. |
| Yemeni | Arabian peninsula | none found | - | - | **Not covered** | None found. Habibi has no Yemeni checkpoint. |
| Omani | Arabian peninsula | `AhmedHamedElheity/xtts-omani-qlora-merged` | field says `mit`, base is CPML | No | **Not covered** | The field claims MIT, but it is a LoRA on `coqui/XTTS-v2`, whose CPML forbids commercial use of outputs. A fine-tuner cannot relicense the base. |
| Qatari | Gulf | none found | - | - | **Not covered** | None found. The Gulf models above are Saudi and Emirati, not Qatari. |
| Kuwaiti | Gulf | none found | - | - | **Not covered** | None found. |
| Bahraini | Gulf | none found | - | - | **Not covered** | None found. |

## The tiny-voca family, enumerated

The family we already had a foothold in. Every Arabic checkpoint in it declares `apache-2.0`, and the neural ones run on a CPU at roughly 0.03 real time.

| Checkpoint | Dialect | Size | Licence |
|---|---|---|---|
| `oddadmix/tiny-voca-neural-egyptian-code-switching` | Egyptian + English code-switching | 5.73M | Apache-2.0 |
| `oddadmix/tiny-voca-neural-levantine-code-switching` | Levantine mix + English/French | 5.73M | Apache-2.0 |
| `oddadmix/tiny-voca-neural-saudi-code-switching` | Saudi + English code-switching | 5.73M | Apache-2.0 |
| `oddadmix/tiny-voca-saudi-code-switching` | Saudi, earlier non-neural vocoder | 4.5M | Apache-2.0 |
| `oddadmix/tiny-voca-arabic`, `-v2.1`, `-code-switching` | Arabic, no dialect stated on the card | 4.5M | Apache-2.0 |
| `oddadmix/atto-voca-arabic`, `femto-`, `pico-`, `nano-`, `micro-` | Arabic, size ladder | 0.14M-2.3M | Apache-2.0 |

**There is no one-per-dialect family.** Three neural dialect checkpoints exist (Egyptian, Levantine, Saudi), not eighteen. The Levantine card links a Moroccan sibling, `oddadmix/tiny-voca-neural-moroccan-code-switching`, and that repository does not resolve: the API answers "Invalid username or password", which is what a private or deleted repo returns. So the linked Moroccan checkpoint is not publicly available, and Moroccan stays Partial on the Lahgtna cloning model.

## Other permissive families

- **Nabra** (`oddadmix/Nabra-82M-v0.1`, `Nabra-Saudi-82M`, `Nabra-7M-Distill`): Apache-2.0, MSA and Saudi, small enough for a CPU.
- **NAMAA** (`NAMAA-Space/NAMAA-Saudi-TTS`): MIT, Saudi. V2 is `cc-by-nc-sa-4.0` and must not be used.
- **KemeTone** (`Rabe3/kemetone`): Apache-2.0, Egyptian. Voice modelled on a real person; consent confirmed by the repository owner, but voice rights are separate from the weights licence.
- **Chatterbox fine-tunes** (`oddadmix/chatterbox-egyptian-v0`, `oddadmix/lahgtna-chatterbox-v1`, `AliAbdallah/egyptian-arabic-tts-chatterbox`): MIT or Apache-2.0 weights, cloning from a reference clip, so the reference voice needs its own licence.
- **Piper and VITS exports** (`vadimbelsky/*`, `OpenVoiceOS-Model-Exports/*`): MIT, Emirati, CPU-friendly.
- **SILMA and VoxCPM2**: Apache-2.0, MSA, GPU. The strongest MSA options.

## What would change the answer

1. A permissive Iraqi, Algerian, Tunisian, Libyan, Yemeni, Qatari, Kuwaiti or Bahraini checkpoint. None exists today; this is a data and training gap, not a licensing puzzle.
2. Written clarification from the Habibi authors. Their weights artefact is `cc-by-nc-sa-4.0` on every checkpoint including `Specialized/ALG`, and no per-checkpoint licence file exists, so the card's Apache prose does not unlock Algerian coverage.
3. A licence declaration on `amenIKh/Tunisian_TTS`. One line in that card would move Tunisian from Not covered to Partial, and it is worth asking for.

## Sudanese: the test now queued

Sudanese was the weakest row in the first version of this document: one MIT fine-tune, no usage record. It is now being tested rather than merely unproven.

- Sentences: `data/sentences/sudanese.txt`, four beats in Khartoum Arabic, written by hand, not MSA.
- Engine: `sudanese_chatterbox` in `src/ttsbench/engines.py`. The repo ships only the T3 weights and loads on top of stock `ResembleAI/chatterbox`, so it does **not** inherit the S3Gen version conflict that blocks `chatterbox-egyptian-v0` and `lahgtna-chatterbox-v1`.
- No reference clip is committed. The adapter runs with the base model's own voice, because the demo voices in the model repo carry no stated consent for reuse and a cloned voice would need its own licensed reference.
- One command when the GPU slot frees:

```bash
PYTHONPATH=src python -m ttsbench.run --engine sudanese_chatterbox \
  --testset data/testset_sudanese.jsonl --out runs/sudanese_chatterbox
PYTHONPATH=src python -m ttsbench.report --runs runs --out results --asr small
```

The four lines also live as `data/testset_sudanese.jsonl`, in the same record shape as the main test set, so the harness reads them without a special case.

The state stays Partial until the audio exists and the CER comes back. If the audio is unintelligible, the row goes to Not covered and this document says we tested it and it failed, which is a better record than "no evidence".
