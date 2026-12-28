# The sample pack

**Internal measurement, not a deliverable.** This pack is the record of what six engines did on the same six business beats. It does not go to a buyer: six sentences per dialect shows that an engine runs, not that the voice is good enough to ship. The two-file comparison that a client hears is [comparison-egyptian-msa.md](comparison-egyptian-msa.md).

Six dialects, the same six business beats each, one file each, 64 kbps mono 24 kHz. The target length was 20 to 30 seconds: five files land inside it and Saudi is 19.4 s, because NAMAA speaks those six beats faster than the other five engines do. The exception is explained under Durations below, and the six beats are kept so the files stay comparable. The six beats are the same six moves in every file, in this order: greeting, offer, menu question, thanks, offer of help, handover.

What each file is matters as much as how it scores, so the provenance sits in the row rather than in a separate section. The last column answers whose voice you are hearing, which is a different question from which licence applies, and for most of these files it is the question that has no clean answer yet.

| # | Dialect | File | Duration | CER to quote (a ceiling) | All four measurements | Per line, six beats in order (pass 1) | Set measured on, and the file scored | Engine | Licence | Whose voice it is, and what is not established |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Egyptian (Cairene) | `egyptian_kemetone6.mp3` | 29.6 s | **.1248** | all four: .1248 / .0974 / .1128 / .1004 | .1731 / .1091 / .1167 / .1143 / .1136 / .1220 | `data/testset_egyptian_business.jsonl`, scored on `egyptian_kemetone6.mp3` | `Rabe3/kemetone` | Apache-2.0 | The card's Responsible use section reads "This voice is modelled on a real person. Please treat it accordingly:" and sets conditions on use: no impersonation or putting words in a real person's mouth, no fraud or disinformation, disclose synthetic speech where an audience might assume it is human, downstream users responsible for personality-rights law. **That is a condition set by the publisher, not a consent from the person whose voice it is, and the card names no one.** Licence as the card states it: Apache 2.0 ([card](https://huggingface.co/Rabe3/kemetone)). No reference clip was used. |
| 2 | MSA | `msa_nabra.mp3` | 26.5 s | **.1132** | all four: .1044 / .1132 / .0943 / .1088 | .1538 / .0816 / .1200 / .0312 / .2121 / .0278 | `data/testset_msa_business.jsonl`, scored on `msa_nabra.mp3` | `oddadmix/Nabra-82M-v0.1` | Apache-2.0 | The model's own single speaker (`af_msa`), shipped as a voicepack, no reference clip at inference. **The card does not say whether `af_msa` is a recording of a real person or a synthetic voice, and nothing in the artefact states its origin.** **This is the pack entry.** |
| 3 | Saudi | `saudi_namaa.mp3` | 19.4 s | **.0913** | all four: .0893 / .0895 / .0831 / .0913 | .0732 / .0851 / .2222 / .0909 / .0312 / .0333 | `data/testset_saudi_business.jsonl`, scored on `saudi_namaa.mp3` | `NAMAA-Space/NAMAA-Saudi-TTS` | MIT | No speaker artefact is published: the timbre is chatterbox's default speaker and the prosody is NAMAA's. **That speaker's identity and consent are not stated by the model we load, and what trained the dialect fine-tune is not established by the artefact either.** |
| 4 | Levantine | `levantine.mp3` | 26.1 s | **.0657** | all four: .0657 / .0184 / .0472 / .0219 | .0250 / .1364 / .0208 / .2121 / .0000 / .0000 | `data/testset_levantine_business.jsonl`, scored on `levantine.mp3` | `oddadmix/tiny-voca-neural-levantine-code-switching` | Apache-2.0 | The model's own synthetic speaker: trained from scratch on 73 hours of synthetic speech in two synthetic voices, so **no real person is in the chain.** **One file for four countries, not four voices:** it is a Levantine mix over Syrian, Lebanese, Jordanian and Palestinian forms together, and those four are Partial individually in [dialect-coverage.md](dialect-coverage.md) because no per-country voice with a permissive licence exists. What this file represents is Levantine as a family; what it does not represent is any one country's accent. |
| 5 | Emirati | `emirati.mp3` | 25.8 s | **.2705** | all four: .2705 / .2021 / .2214 / .2130 | .5122 / .2553 / .2727 / .2222 / .0938 / .2667 | `data/testset_emirati_business.jsonl`, scored on `emirati.mp3` | `vadimbelsky/arabic-emirati-female-piper` | MIT | A piper voice, not cloned at inference. **The training voice's provenance is unknown to us:** the speaker is unnamed, no consent statement is published, and nothing in the artefact says where the voice came from. No vowelling. |
| 6 | Sudanese | `sudanese6.mp3` | 21.6 s | **.1525** | all four: .1525 / .1007 / .1312 / .1037 | .111 / .146 / .157 / .097 / .114 / .290 | `data/testset_sudanese_business.jsonl`, scored on `sudanese6.mp3` | `MuntasirElagami/sudanese-chatterbox` | MIT | A T3 fine-tune on stock chatterbox with no reference clip, so it speaks in chatterbox's default speaker. **That speaker's identity and consent are not stated by the model we load, and what trained the fine-tune is not established by the artefact either.** |

**The CER column is a ceiling, not a single measurement.** Each figure there is the highest of four measurements of the same audio, and the four disagree; the spread is in the next column and the four methods are set out below. It is the figure to quote because it will not flatter the model, and the spread is what the measurement honestly looks like. Read the set column as well: these are six-line business sets, not fixed-set benchmark rows. These are six-line business-set measurements over the files in this folder, not fixed-set benchmark rows: the fixed set is 84 lines and has no Levantine lines, and no engine has been run over its MSA, Saudi, Emirati, Algerian, Iraqi or Moroccan lines. The section below sets out exactly what that means.

Measured durations are `ffprobe`'s, not estimates: 29.613, 26.525, 19.42, 26.145, 25.788 and 21.62 seconds in that order. Every file was decoded end to end with ffmpeg before it was committed, with no decode error, and none was re-encoded on the way in.

The per-line column matters more than the mean on every row. Levantine has two lines at zero and one line carrying most of the mean; Emirati runs from .09 to .51; MSA's worst line is .2121, Saudi's is .2222 and Sudanese's is .290. A single mean on six lines is a summary, not a quality.

## The same audio, four ways to measure it

The number a client gets should not depend on how the audio was cut, and on these files it does. So the same six files were measured four ways, all with `faster-whisper small` in Arabic, beam 5, int8 on CPU, and all four are on the record.

- **Pass 1, per line.** Each line scored on its own audio as the engine produced it. This is the original measurement.
- **Stream.** One transcription of the shipped file, the six beats recovered by a best-fit contiguous split of the transcript against the six reference lines.
- **Cut.** The shipped file cut into six pieces at the boundaries that split implies, each piece transcribed on its own. Same model, same file, only the cutting differs from Stream.
- **Whole file.** One transcription, one CER against the six reference lines concatenated. No cut, no boundary inference.

| Row | Pass 1 | Stream | Cut | Whole file | Quoted |
|---|---|---|---|---|---|
| MSA | .1044 | .1132 | .0943 | .1088 | **.1132** |
| Egyptian | .1248 | .0974 | .1128 | .1004 | **.1248** |
| Saudi | .0893 | .0895 | .0831 | .0913 | **.0913** |
| Emirati | .2705 | .2021 | .2214 | .2130 | **.2705** |
| Levantine | .0657 | .0184 | .0472 | .0219 | **.0657** |
| Sudanese | .1525 | .1007 | .1312 | .1037 | **.1525** |

**What the comparison shows.** Cutting alone moves the number: with the same model on the same file, Levantine goes from .0184 in one stream to .0472 cut into pieces, and Sudanese from .1007 to .1312. The model is not in question: the cut pass reproduces pass 1 exactly on several individual lines, MSA lines 1 to 4 and 6, Levantine line 3 and Emirati line 5, which is what identical settings look like. So the disagreement is **where the audio is cut and whether the transcript is one stream**, not two different ASRs, and the remaining gap between Cut and Pass 1 is the boundary sitting a little differently from where the generator cut the original line audio.

**Which number is quoted, and why.** The highest of the four, because they disagree and a client should not be handed the best of them; the spread travels in the next column so nobody has to trust a single figure. `scripts/rescore_pass2.py` and `scripts/rescore_cut.py` reproduce the second, third and fourth measurements, and every per-line value is stored in the sets as `cer_pass2`, `cer_cut` and `cer_pass2_whole_file`.

## What these numbers are, and what they are not

**They are runs over the file that ships.** For all six rows the audio that was scored and the audio in `docs/results/` are the same file: `msa_nabra.mp3`, `egyptian_kemetone6.mp3`, `saudi_namaa.mp3`, `emirati.mp3`, `levantine.mp3`, `sudanese6.mp3`. Each was scored against the reference text stored in the set file named in the row, which is the same six sentences the engine was given, so the comparison is text to transcript and nothing is reconstructed from memory.

**They are not fixed-set benchmark rows.** The fixed benchmark, `data/testset.jsonl`, is 84 lines, 12 each for MSA, Egyptian, Saudi, Emirati, Algerian, Iraqi and Moroccan, and it has **no Levantine lines at all**. No engine has been run over its MSA, Saudi, Emirati, Algerian, Iraqi or Moroccan lines. So no number here is that measurement, and none of these rows should be quoted as a benchmark result.

**What they are:** six beats written by hand for this pack, in each dialect's own phrasing, scored line by line with one ASR. Six lines is enough to catch a model that is broken and not enough to rank two models a point apart: one unusual line moves a mean by several points, which is why every row carries its per-line column beside its mean.

The earlier, separate Levantine evidence is in `data/testset_levantine.jsonl`, three demo sentences scored male and female (0.0 / 11.5 / 4.6 and 1.8 / 13.5 / 6.2). Those are demo lines, not the pack, and the pack number comes from the six-beat set.

## Licence clearance and voice provenance are two different questions

They get separate answers here, because the pack answers the first completely and the second only partly.

**On licences, nothing external has to be cleared.** Three files are Apache-2.0 (MSA, Egyptian, Levantine) and three are MIT (Saudi, Emirati, Sudanese). The one reference-cloned voice in the folder, SILMA, is not in the pack, and the reason is under the MSA heading below.

**On voices, only one of the six is accounted for.** Levantine is trained from scratch on synthetic speech, so no real person is in the chain. MSA ships a voicepack whose origin the card does not state, so it is unknown rather than clean. The other four rest on voices whose identity and consent are not stated in anything we hold: Egyptian is a real person the card does not name, Emirati's training voice has a provenance unknown to us, and Saudi and Sudanese both speak in chatterbox's default speaker, whose identity and consent the model we load does not state.

So a client asking "can I use this?" gets a yes on the weights for all six, and a "not established" on the voice for five of them. That is the honest position today, and the pack record is written so nobody has to discover it after signing.

## The Saudi row: two files, not two scores

The pack file is `saudi_namaa.mp3`, quoted at **.0913** and no lower. The .0893 you will see beside it in the table and in the set records is its pass-1 per-line mean, per line .0732 / .0851 / .2222 / .0909 / .0312 / .0333, and the quoted .0913 is the whole-file measurement of the same audio, the highest of the four. The number in the set records as `measured_cer`, **.0825** (per line .049 / .043 / .244 / .061 / .031 / .067), belongs to `saudi6.mp3`, the earlier generation that also loaded NAMAA's `s3gen` and `ve` weights, which the card never asks for. Same scorer, same method, same six beats, different audio, because the second run dropped those two weight sets. The pack quotes .0913 because that is the file that ships and .0913 is the highest measurement of it; .0893 is its pass-1 mean and sits underneath, not in place of it; `saudi6.mp3` stays in the folder as the intermediate, and each file has its own per-line scores in the set records.

## Two spreads that look alike and are not

KemeTone's three figures, 0.1398, 0.1428 and 0.1505, are the same audio scored three times: that is a **scorer** effect, and the twelve-line row quotes 0.14 to 0.15 with that reason. The Saudi pair, .0825 and .0893, is **two different audio files**: same scorer, same method. Both are pass-1 figures, one per file, which is why neither is the .0913 quoted above; that is the highest measurement of the pack file alone. Applying the scorer explanation to the Saudi row, or the file explanation to the KemeTone row, gets both wrong.

## Two MSA numbers, and why the pack carries the worse one

The MSA entry is Nabra, quoted at **.1132**; its pass-1 per-line mean is .1044 (per line .1538 / .0816 / .1200 / .0312 / .2121 / .0278), and .1132 is the one-stream measurement of the same audio. SILMA's pass-1 per-line mean is **.043** on the same six beats (per line .0426 / .0172 / .0317 / .0000 / .0476 / .1190), and it is not the pack entry: its voice is zero-shot cloned from `ar.ref.24k.wav`, published in the SILMA repository with no speaker, no dataset and no consent stated for that clip. Its file stays in the folder as `msa_silma6.mp3`, labelled as the higher-accuracy, reference-cloned comparison.

The swap cost 2.4 times in ASR accuracy, comparing pass-1 means like for like (.1044 against .043). That is stated here next to the number rather than left out, because a reader who finds .043 later would otherwise be right to think it was missed. We chose the clean chain over the better score.

## Two Egyptian numbers that must not be confused

The pack's Egyptian file scores **.1248** on the six business beats. The twelve-line benchmark figure for the same engine is **.1505**. They are different sets and different runs; neither replaces the other, and a sentence that mixes them is wrong.

The Emirati diacritised file, `emirati_diacritised.mp3`, scores **.1649** on the same six beats and is **not** the pack entry: it is the controlled diacritisation test, kept in the folder with its licence note in [results/README.md](results/README.md).

## The duration spread, and the one exception

The target was 20 to 30 seconds. Five files are inside it, from 21.6 s (Sudanese) to 29.6 s (Egyptian). Saudi is the exception at 19.4 s, because NAMAA speaks those six beats faster than the other five engines do. Adding a seventh beat to lengthen it would break comparability across the six, so the pack keeps six beats and the shorter file, and this line records the reason.

## How the numbers were produced

One ASR for all six, `faster-whisper small` in Arabic, after the diacritic and punctuation normalisation in `src/ttsbench/metrics.py`. CER measures how intelligibly the audio comes back to a machine, not how good or how authentic it sounds; human listening round 1 has not started, and until it does, the numbers here are intelligibility and nothing more. Every number in the table is also in [results/README.md](results/README.md) with the set it came from.

The pack is for the author to hear first. Nothing here has been sent to a client.
