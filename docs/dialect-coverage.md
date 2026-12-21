# Dialect coverage: what we can sell, and what we cannot

One question: of the Arabic dialects a client could ask for, which can we deliver today with a licence that permits commercial use?

**The rule.** Licence read from the weights artefact's own field (`cardData.license` at `https://huggingface.co/api/models/<id>`), never from card prose. A dialect is **Covered** only when a model exists for it *and* its licence permits commercial use. Where the only model is non-commercial, unlicensed, or built on a non-commercial base, the state is **Not covered** and the reason names the blocker. A row that says Not covered is worth more than a row that flatters us.

Checked 21 December 2026.

**The answer, in one line: six of the twenty-two dialects below can be sold today without qualification.** Six more are partial, and ten cannot be sold at all.

## The table

| Dialect | Region | Model that covers it | Licence | Commercial | State | Note |
|---|---|---|---|---|---|---|
| MSA | pan-Arab | `silma-ai/silma-tts`, `oddadmix/Nabra-82M-v0.1`, `openbmb/VoxCPM2`, `OpenMOSS-Team/MOSS-TTS-v1.5` | Apache-2.0 (all four) | Yes | **Covered** | Four independent options. |
| Egyptian (Cairene) | Egypt | `Rabe3/kemetone`, `oddadmix/tiny-voca-neural-egyptian-code-switching`, `oddadmix/chatterbox-egyptian-v0`, `AliAbdallah/egyptian-arabic-tts-chatterbox` | Apache-2.0, Apache-2.0, MIT, Apache-2.0 | Yes | **Covered** | Measured: tiny-voca 11.7% and 11.9% CER against the Edge baseline's 6.4% and 8.3% on the same twelve lines. AliAbdallah's Egyptian Chatterbox mean CER **0.199** (0.1995 raw) over the Egyptian business set `EGY-B01` to `EGY-B06` (.205 / .234 / .265 / .207 / .086 / .200); its voice is cloned from the reference clip published inside that repo, which states no consent for the voice, so voice rights are unresolved and it is a second option, not a replacement for KemeTone. KemeTone itself: **0.1505** on the twelve EGY lines from the Kaggle cuda float16 pass, the figure to quote because it is the one anyone can re-run. Three passes on the same model and the same clips give 0.1398 (Colab, CPU int8), 0.1428 (a rescore of that audio) and 0.1505 (Kaggle): the spread is the ASR pass, not the audio, and 0.1505 is better documented rather than more correct. It ran on its own kokoro pipeline with nothing grafted, so this row is comparable to the benchmark's other rows. The diacritised pass at 0.1110 is still pending and is likely the larger effect. **Two MIT Egyptian options exist and both are worse than KemeTone on the same twelve lines:** `chatterbox-egyptian-v0` mean 20.90%, range 3.90%-47.92%, worst on EGY-01 (.4792) and EGY-02 (.4133), the two longest lines; and `lahgtna-chatterbox-v1` mean 29.52%, range 9.09%-64.52%, worst on EGY-10 (.6452). Both are respectable on short lines and fall apart on long ones, so the mean never travels without its range. Method caveat: both were loaded by grafting their t3/s3gen/ve onto stock `ResembleAI/chatterbox` because their own `from_local` fails against the installed S3Gen, each had exactly one s3gen tensor fall back to the stock value, and each speaks in the stock model's default voice, so these are the fine-tunes' acoustic models rather than their packaged pipelines. **Comparison limitation:** KemeTone's 0.1398 came from its own kokoro pipeline with no chatterbox in it, so it is comparable to the benchmark's other rows but not strictly comparable to these two. |
| Saidi (Upper Egyptian) | Egypt | none | - | - | **Not covered** | No Saidi speech model exists: a Hugging Face model search for saidi, saeedi and sa'idi returns nothing relevant. Exactly one Saidi dataset exists, `MrEzzat/saidi-dialect-speech`: 5.06 h, 9 episodes of the series Selsal Al-Dam, 16 kHz mono, broadcast quality. Its card states the audio is used "with explicit permission from the copyright holders for academic and open-source research purposes", requires attribution, and lists "unauthorized commercial use without permission" as prohibited; the Hugging Face API returns no licence field for it. So it is research-licensed only and not commercially usable as it stands, but the rights holders granted permission once, which makes a commercial permission request a real route, and the card says a full version covering 20+ series is planned. https://huggingface.co/datasets/MrEzzat/saidi-dialect-speech The commercial route that exists today is a commissioned recording: Avenzoar sells Upper Egyptian (Sa'idi) recordings quote-based with explicit synthetic-voice consent (https://avenzoar.ai/en/datasets/speech/egyptian-arabic-tts-voice-data/). `mohammed-bahumaish/arabic-speech-200k-hours` carries a `sa'idi` region label, but its repository is no longer publicly readable and the API returns no licence, so it cannot be relied on. |
| Rural Egyptian (fallahi) | Egypt | none found | - | - | **Not covered** | Nothing exists. Dataset and model searches for fallahi, fellahi and rural-egypt return no relevant result, no corpus we can read carries a fallahi label, and no vendor names it. It has no ISO code of its own; it sits inside `arz`. |
| Saudi / Gulf | Gulf | `NAMAA-Space/NAMAA-Saudi-TTS`, `oddadmix/tiny-voca-neural-saudi-code-switching`, `oddadmix/Nabra-Saudi-82M`, `Wittify/Fasee7-Najdi-Small` | MIT, Apache-2.0, Apache-2.0, Apache-2.0 | Yes | **Covered** | Measured: **NAMAA-Saudi-TTS t3 weights on Chatterbox multilingual**, mean CER **0.082** (0.0825 raw) over the Saudi business set `SAU-B01` to `SAU-B06` (per line .049 / .043 / .244 / .061 / .031 / .067, and the per-line column matters more than the mean: line 3 at .244 is the longest sentence and the weak one in every dialect). How it is loaded, and why it is not a defect: NAMAA's t3 weights go onto Chatterbox multilingual by the model's own documented recipe, NAMAA publishes no separate speaker artefact, and its `conds.pt` is a plain dict of the base model's conditionals rather than a named speaker, so the timbre is the base model's and the prosody is NAMAA's. It is **not a Gulf speaker voice**, and it is not a failed load. Najdi is a Saudi sub-dialect, so it counts here rather than as its own row. |
| Emirati | Gulf | `vadimbelsky/arabic-emirati-female-piper`, `vadimbelsky/qwen3.5-TTS-Emirati`, `OpenVoiceOS-Model-Exports/vits-ar_ae-emirati_female-espeak` | MIT, Apache-2.0, MIT | Yes | **Covered** | Measured twice on the Emirati business set `EMI-B01` to `EMI-B06`. As written, and this is the pack entry (piper voice, MIT, Emirati, CPU, no vowelling): mean **27.05%**, range 9.38%-51.22% (per line .5122 / .2553 / .2727 / .2222 / .0938 / .2667), because piper reads diacritised Arabic well and this build's tashkeel hook is empty. With the text vowelled first by `catt-tashkeel` 1.0.2, same voice and same six beats, as a controlled test and not a pack file: mean **16.49%** (0.16495 raw), range 3.12%-40.91% (per line .2439 / .1277 / .4091 / .1111 / .0312 / .0667). **A 39% cut, five of six lines better, and line 3 worse after than before** (.2727 to .4091). The flaw is in the tool: the voweller is MSA and classical Arabic trained, so a Gulf file vowelled by it is a cross-dialect step, and it imposes MSA case endings a dialect speaker does not pronounce. Part of the gain is given back, .1649 is a floor rather than a ceiling, and a Gulf-specific voweller is the next step. The pack entry is the undiacritised file partly because the voweller's licence chain is not settled: the CATT repository moved from CC-BY-NC to Apache-2.0, so it depends which artefact and version you take, and its training-corpus terms are not verified here. The piper voice is the most downloaded Emirati artefact in the sweep (about 7k) and runs on a CPU. |
| Levantine (as a mix) | Levant | `oddadmix/tiny-voca-neural-levantine-code-switching` | Apache-2.0 | Yes | **Covered** | One model covering Syrian, Lebanese, Jordanian and Palestinian forms together. Measured 0.0% to 13.5% CER on three demo lines, and mean **0.0657** over the six-beat business set `LEV-B01` to `LEV-B06` (per line .0250 / .1364 / .0208 / .2121 / .0000 / .0000, two lines at zero, one line carrying most of the mean). **It diacritises its own input:** the front end vowels Levantine runs with CATT (Apache-2.0, ONNX) before the pronunciation rules, so it is the only engine here that never sees undiacritised Arabic. It scored 0.0657 against the Emirati piper's 0.2705 on the same six beats; that comparison is not controlled, and `docs/findings.md` records the diacritisation reading as a hypothesis with its evidence. A mix, not a per-country voice. |
| Syrian | Levant | the Levantine mix; `tokenaii/Replica-Harf-SY` | Apache-2.0; custom non-commercial | Mix yes, Replica no | **Partial** | No Syrian-only checkpoint with a permissive licence. Replica-Harf-SY is explicitly non-commercial. |
| Lebanese | Levant | the Levantine mix; `abdullahaml/VoxCPM2-lebanese-chef-lora-step2000` | Apache-2.0; Apache-2.0 | Yes | **Partial** | The LoRA is a single speaker with no usage record and no quality evidence; the mix is the safer option. |
| Jordanian | Levant | the Levantine mix | Apache-2.0 | Yes | **Partial** | Mix only. |
| Palestinian | Levant | the Levantine mix | Apache-2.0 | Yes | **Partial** | Mix only. |
| Iraqi | Mesopotamia | `oddadmix/lahgtna-chatterbox-v1` | MIT | Yes | **Partial** | A cloning model that lists Iraqi among its dialects. Needs a reference clip whose own rights are separate, and it is not yet scored. |
| Moroccan (Darija) | Maghreb | `oddadmix/lahgtna-chatterbox-v1` | MIT | Yes | **Partial** | Same cloning caveat. No Moroccan-only checkpoint is public. |
| Sudanese | Sudan | `MuntasirElagami/sudanese-chatterbox` | MIT | Yes | **Covered** | Measured: mean CER **0.153** (0.1525 raw) over the six-line Sudanese **business** set (SUD-B01 to SUD-B06, written for the sample pack), per line .111 / .146 / .157 / .097 / .114 / .290, every file decoded end to end. The conversational four in `data/sentences/sudanese.txt` are a different set and remain unscored. The weakest of the covered dialects on CER, one line at 0.290, a single T3 checkpoint on stock chatterbox with no cloned reference voice. The author's own figure on 50 held-out sentences is 0.264, against 0.126 for real Sudanese speech. |
| Algerian | Maghreb | Habibi `Specialized/ALG` | Card declares Apache-2.0; repo field `cc-by-nc-sa-4.0`; no per-checkpoint licence file | Declared yes, confirmation needed | **Not covered until confirmed** | The only Algerian checkpoint is Habibi `Specialized/ALG`, which the authors declare Apache-2.0 while the repository metadata field is a blanket `cc-by-nc-sa-4.0`. The blocker is the missing per-checkpoint licence file, not the grant. |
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
- **KemeTone** (`Rabe3/kemetone`): Apache-2.0, Egyptian, and the licence is stated exactly as the card states it: `license` field `apache-2.0`, specifications table "Licence | Apache 2.0", and "Released under Apache 2.0, inheriting the licence of the Kokoro architecture it builds on", with no separate LICENSE file published ([card](https://huggingface.co/Rabe3/kemetone)). The weights are usable on that licence. The voice is a separate question: the card's Responsible use section says "This voice is modelled on a real person. Please treat it accordingly:" and sets conditions on use, but it names no one and is not a consent from the person whose voice it is, so the commercial position on **that voice** is not established by anything we hold.
- **Chatterbox fine-tunes** (`oddadmix/chatterbox-egyptian-v0`, `oddadmix/lahgtna-chatterbox-v1`, `AliAbdallah/egyptian-arabic-tts-chatterbox`): MIT or Apache-2.0 weights, cloning from a reference clip, so the reference voice needs its own licence.
- **Piper and VITS exports** (`vadimbelsky/*`, `OpenVoiceOS-Model-Exports/*`): MIT, Emirati, CPU-friendly.
- **SILMA and VoxCPM2**: Apache-2.0, MSA, GPU. The strongest MSA options.

## What would change the answer

1. A permissive Iraqi, Algerian, Tunisian, Libyan, Yemeni, Qatari, Kuwaiti or Bahraini checkpoint. None exists today; this is a data and training gap, not a licensing puzzle.
2. Written confirmation from the Habibi authors. The card declares Apache-2.0 for ALG, EGY, IRQ, MAR and MSA and CC-BY-NC-SA-4.0 for unified, SAU and UAE, but there is no licence file inside the checkpoint folders and the repository field is a blanket `cc-by-nc-sa-4.0`. A written confirmation moves Algerian, Iraqi and Moroccan to Covered and firms up Egyptian and MSA. The EGY data chain (MASC-EGY `cc-by-nc-4.0`, MGB-3 YouTube rights unstated) is a separate question that confirmation does not answer.
3. A licence declaration on `amenIKh/Tunisian_TTS`. One line in that card would move Tunisian from Not covered to Partial, and it is worth asking for.

## Sudanese: tested, and it passed

Sudanese was the weakest row in the first version of this document: one MIT fine-tune, no usage record. It has now been tested, and it is the row that moved on evidence rather than on a card claim.

**The result belongs to the business set, not to the conversational four.** The six lines scored are the Sudanese business set written for the sample pack, `SUD-B01` to `SUD-B06`. They are not the four conversational Khartoum lines in `data/sentences/sudanese.txt`, which are a separate set and remain unscored. Mean CER **0.153**, every generated file decoded end to end, scored with the same `faster-whisper small` pass as every other row:

| Line | B01 | B02 | B03 | B04 | B05 | B06 | Mean |
|---|---|---|---|---|---|---|---|
| CER | 0.111 | 0.146 | 0.157 | 0.097 | 0.114 | 0.290 | **0.153** |

**What it is.** `MuntasirElagami/sudanese-chatterbox`, MIT from the weights artefact, a fine-tune of `lahgtna-chatterbox-v1` on 4.7 h of openly licensed Sudanese speech. The repo ships only `t3_mtl23ls_v2.safetensors`, and the card's own usage loads stock `ChatterboxMultilingualTTS.from_pretrained` and replaces `model.t3`, so it does not inherit the S3Gen version conflict that blocks `chatterbox-egyptian-v0` and `lahgtna-chatterbox-v1`.

**What it is not.** It is the weakest of the six covered dialects on CER, and one line at 0.290 is close to unusable. It is a single T3 checkpoint on stock chatterbox with no cloned reference voice, so the voice is the base model's own. And it is six lines written for a sample pack, not a fixed benchmark set: one unusual line moves a mean like this by several points, so 0.153 is evidence that the model works, not a ranking.

**Reproduction.** The run scored `data/testset_sudanese_business.jsonl`, records `SUD-B01` to `SUD-B06`, each carrying the line "written for this evaluation, no corpus text":

```bash
PYTHONPATH=src python -m ttsbench.run --engine sudanese_chatterbox \
  --testset data/testset_sudanese_business.jsonl --out runs/sudanese_chatterbox
PYTHONPATH=src python -m ttsbench.report --runs runs --out results --asr small
```

That file is in the repo with the exact six lines the run scored, and the same six are in `data/sentences/sudanese_business.txt` for reading. Each record also carries the `measured_cer` it produced, so the table above can be checked against the run line by line. Pointing the command at the conversational four would produce a different number, which is why it does not.
