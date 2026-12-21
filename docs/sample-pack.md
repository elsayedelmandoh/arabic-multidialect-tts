# The sample pack

Six dialects, the same six business beats each, one file each, 64 kbps mono 24 kHz, 19 to 30 seconds. The six beats are the same six moves in every file, in this order: greeting, offer, menu question, thanks, offer of help, handover.

What each file is matters as much as how it scores, so the provenance sits in the row rather than in a separate section. Read the last column before you play anything: it says whose voice you are hearing and what, if anything, has to be cleared before a client hears it.

| # | Dialect | File | Duration | Mean CER | Per line, six beats in order | Engine | Licence | What the voice is, and what has to be cleared |
|---|---|---|---|---|---|---|---|---|
| 1 | MSA | `msa_nabra.mp3` | 26.5 s | **.1044** | .1538 / .0816 / .1200 / .0312 / .2121 / .0278 | `oddadmix/Nabra-82M-v0.1` | Apache-2.0 | The model's own single speaker (`af_msa`), no reference clip. **This is the pack entry.** |
| 2 | Egyptian (Cairene) | `egyptian_kemetone6.mp3` | 29.6 s | **.1248** | .1731 / .1091 / .1167 / .1143 / .1136 / .1220 | `Rabe3/kemetone` | Apache-2.0 | The card states the voice is modelled on a real person and names no one; there is no consent statement in the artefact. No reference clip was used. |
| 3 | Saudi | `saudi_namaa.mp3` | 19.4 s | **.0893** | .0732 / .0851 / .2222 / .0909 / .0312 / .0333 | `NAMAA-Space/NAMAA-Saudi-TTS` | MIT | No speaker artefact is published: the timbre is base chatterbox's default voice and the prosody is NAMAA's. |
| 4 | Emirati | `emirati.mp3` | 25.8 s | **.2705** | .5122 / .2553 / .2727 / .2222 / .0938 / .2667 | `vadimbelsky/arabic-emirati-female-piper` | MIT | A single-speaker piper voice, not cloned at inference. The speaker is unnamed and no consent statement is published. No vowelling. |
| 5 | Levantine | `levantine.mp3` | 26.1 s | **.0657** | .0250 / .1364 / .0208 / .2121 / .0000 / .0000 | `oddadmix/tiny-voca-neural-levantine-code-switching` | Apache-2.0 | The model's own synthetic speaker, trained on synthetic speech. No real person is in the chain. |
| 6 | Sudanese | `sudanese6.mp3` | 21.6 s | **.1525** | .111 / .146 / .157 / .097 / .114 / .290 | `MuntasirElagami/sudanese-chatterbox` | MIT | A T3 fine-tune on stock chatterbox with no reference clip: the voice is base chatterbox's default speaker. |

Measured durations are `ffprobe`'s, not estimates: 26.525, 29.613, 19.42, 25.788, 26.145 and 21.62 seconds in that order. Every file was decoded end to end with ffmpeg before it was committed, with no decode error, and none was re-encoded on the way in.

The per-line column matters more than the mean on every row. Levantine has two lines at zero and one line carrying most of the mean; Emirati runs from .09 to .51; MSA's worst line is .2121, Saudi's is .2222 and Sudanese's is .290. A single mean on six lines is a summary, not a quality.

## The Saudi row: two files, not two scores

The pack file is `saudi_namaa.mp3` at **.0893**, per line .0732 / .0851 / .2222 / .0909 / .0312 / .0333. The number in the set records as `measured_cer`, **.0825** (per line .049 / .043 / .244 / .061 / .031 / .067), belongs to `saudi6.mp3`, the earlier generation that also loaded NAMAA's `s3gen` and `ve` weights, which the card never asks for. Same scorer, same method, same six beats, different audio, because the second run dropped those two weight sets. The pack quotes .0893 because that is the file that ships; `saudi6.mp3` stays in the folder as the intermediate, and each file has its own per-line scores in the set records.

## Two spreads that look alike and are not

KemeTone's three figures, 0.1398, 0.1428 and 0.1505, are the same audio scored three times: that is a **scorer** effect, and the twelve-line row quotes 0.14 to 0.15 with that reason. The Saudi pair, .0825 and .0893, is **two different audio files**: same scorer, same method. Applying the scorer explanation to the Saudi row, or the file explanation to the KemeTone row, gets both wrong.

## The provenance, summed up

Four of the six have nothing external to clear: MSA, Saudi, Levantine and Sudanese, and two of those (Saudi, Sudanese) are speaking in chatterbox's default speaker rather than in a voice of their own. Two are single-speaker models whose speaker is unnamed and unstated: Egyptian and Emirati. The reference-cloned voice is not in the pack at all.

## Two MSA numbers, and why the pack carries the worse one

The MSA entry is Nabra at **.1044** (per line .1538 / .0816 / .1200 / .0312 / .2121 / .0278). SILMA scored **.043** on the same six beats (per line .0426 / .0172 / .0317 / .0000 / .0476 / .1190), and it is not the pack entry: its voice is zero-shot cloned from `ar.ref.24k.wav`, published in the SILMA repository with no speaker, no dataset and no consent stated for that clip. Its file stays in the folder as `msa_silma6.mp3`, labelled as the higher-accuracy, reference-cloned comparison.

The swap cost 2.4 times in ASR accuracy. That is stated here next to the number rather than left out, because a reader who finds .043 later would otherwise be right to think it was missed. We chose the clean chain over the better score.

## Two Egyptian numbers that must not be confused

The pack's Egyptian file scores **.1248** on the six business beats. The twelve-line benchmark figure for the same engine is **.1505**. They are different sets and different runs; neither replaces the other, and a sentence that mixes them is wrong.

The Emirati diacritised file, `emirati_diacritised.mp3`, scores **.1649** on the same six beats and is **not** the pack entry: it is the controlled diacritisation test, kept in the folder with its licence note in [results/README.md](results/README.md).

## The duration spread, and the one exception

Durations run from 19.4 to 29.6 seconds. Saudi is the only file under 20 seconds, because NAMAA speaks those six beats faster than the other five engines do. Adding a seventh beat to lengthen it would break comparability across the six, so the pack keeps six beats and the shorter file, and this line records the reason.

## How the numbers were produced

One ASR for all six, `faster-whisper small` in Arabic, after the diacritic and punctuation normalisation in `src/ttsbench/metrics.py`. CER measures how intelligibly the audio comes back to a machine, not how good or how authentic it sounds; human listening round 1 has not started, and until it does, the numbers here are intelligibility and nothing more. Every number in the table is also in [results/README.md](results/README.md) with the set it came from.

The pack is for Elsayed to hear first. Nothing here has been sent to a client.
