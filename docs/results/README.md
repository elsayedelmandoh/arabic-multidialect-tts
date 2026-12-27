# Results

Every result this project holds, with the set it was measured on, the ASR that produced it, and the audio where audio exists. Nothing here is pooled across dialects, and a demo line is labelled a demo line rather than dressed up as a benchmark.

The six-dialect pack, with the provenance of each voice beside its row: [sample-pack.md](../sample-pack.md).

The two-file comparison on the same five sentences, Egyptian Cairene against MSA, both files from Apache-2.0 checkpoints with synthetic voices: [../comparison-egyptian-msa.md](../comparison-egyptian-msa.md).

ASR for every row: `faster-whisper small`, Arabic, after the diacritic and punctuation normalisation in `src/ttsbench/metrics.py`. The twelve-line rows and the business rows were scored `int8` on CPU; the Habibi four-line rows were scored `float16` on a GPU. That difference is small, and it is stated rather than hidden.

## Measured

| Dialect | Engine | Licence | Set | CER | WER | Audio | Notes |
|---|---|---|---|---|---|---|---|
| Egyptian | Habibi-EGY, base | Apache-2.0 declared (card); repo field CC-BY-NC-SA-4.0 | notebook 01's 4 lines | **5.6%** | - | - | Declared Apache-2.0 by the authors; written confirmation and the EGY data chain still to clear. |
| Egyptian | Habibi-EGY, fine-tuned on NileTTS | CC-BY-NC-SA-4.0 | the same 4 lines | **8.8%** | - | - | The fine-tune made it worse. That is the finding. |
| Egyptian | Microsoft Edge `ar-EG-ShakirNeural` | service terms, baseline only | fixed 12 lines | **6.4%** | 22.8% | - | Free baseline. Not a shippable product voice. |
| Egyptian | Microsoft Edge `ar-EG-SalmaNeural` | service terms, baseline only | fixed 12 lines | **8.3%** | 24.0% | - | Free baseline. |
| Egyptian | `oddadmix/tiny-voca-neural-egyptian-code-switching`, female | Apache-2.0 | fixed 12 lines | **11.7%** | 32.7% | - | 5.73M parameters, CPU, 0.03 real time. |
| Egyptian | the same, male | Apache-2.0 | fixed 12 lines | **11.9%** | 31.7% | - | The open CPU model does not beat the free baseline. |
| Egyptian | `AliAbdallah/egyptian-arabic-tts-chatterbox` | Apache-2.0 (weights) | Egyptian business set, `EGY-B01` to `EGY-B06` | **0.199** (0.1995 raw) | - | `egyptian_ali.mp3` | Per line .205 / .234 / .265 / .207 / .086 / .200, committed with the text in `data/testset_egyptian_business.jsonl`. Voice cloned from the reference clip in that repo, which states no consent for the voice, so voice rights are unresolved. Second Egyptian option, not a KemeTone replacement. |
| Egyptian | `Rabe3/kemetone` | Apache-2.0 | fixed 12 lines | **15.05%**, range 6.49%-28.57% | - | `egyptian_kemetone.mp3`, `kemetone_EGY-01.wav` | **Quote the 0.1505 Kaggle pass**, because it is the one anyone can re-run. Three passes on the same model and the same lines give 0.1398 (Colab, CPU int8), 0.1428 (a rescore of that same audio) and 0.1505 (Kaggle, cuda float16): the clips are identical, so the spread is the ASR pass, not the audio. 0.1505 is not more correct than 0.1398, only better documented. Per line .0833 / .2800 / .1277 / .1182 / .2830 / .0649 / .1068 / .2857 / .0808 / .1613 / .1395 / .0750; best EGY-06, worst EGY-08. Ran on its own kokoro pipeline with nothing grafted, so this row is comparable to the benchmark's other rows. **Licence, as the card states it:** Apache-2.0. The weights artefact's `license` field is `apache-2.0`, its specifications table reads "Licence | Apache 2.0", and its Licence and credits section reads "Released under Apache 2.0, inheriting the licence of the Kokoro architecture it builds on." No separate LICENSE file is published in the repository. Source: https://huggingface.co/Rabe3/kemetone **Voice, as the card states it:** its Responsible use section reads "This voice is modelled on a real person. Please treat it accordingly:" and then sets conditions on use, no impersonation or putting words in a real person's mouth, no fraud, harassment, political disinformation or defeating voice authentication, disclosure of synthetic speech where an audience might assume it is human, and downstream users responsible for personality-rights law. That is a condition on use set by the publisher, **not a consent from the person whose voice it is**, and the card names no one. **The diacritised pass at 0.1110 is still pending** and is likely the larger effect; do not read it as settled. |
| Egyptian | `Rabe3/kemetone` | Apache-2.0 | Egyptian business set, `EGY-B01` to `EGY-B06` | **0.1248** | - | `egyptian_kemetone6.mp3` | **The pack's Egyptian file**, and the like-for-like six-beat Cairene figure. **Not the twelve-line .1505 above:** different set, different run, and a sentence that mixes them is wrong. Per line **.1731 / .1091 / .1167 / .1143 / .1136 / .1220**, stored as `cer_kemetone` in the Egyptian set records beside the AliAbdallah run's values. Licence exactly as the card states it, Apache-2.0, with the exact strings and the source URL in the twelve-line row above. The card's Responsible use section sets conditions on use and names no one; it is not a consent from the person whose voice it is. No reference clip used. |
| Saudi | `oddadmix/tiny-voca-neural-saudi-code-switching`, female / male | Apache-2.0 | 1 demo line | **2.9%** / **4.3%** | - | `saudi_female_line1.wav` | Demo line, not a benchmark row. |
| Saudi | NAMAA-Saudi-TTS t3 on Chatterbox multilingual, with its `s3gen` and `ve` also loaded | MIT | Saudi business set, `SAU-B01` to `SAU-B06` | **0.082** (0.0825 raw) | - | `saudi6.mp3` | The earlier generation, kept as the intermediate and **not the pack file**: this run loaded NAMAA's t3 plus its `s3gen` and `ve`, which the card never asks for. Per line **.049 / .043 / .244 / .061 / .031 / .067**, and those are the per-line scores the set records carry. Line 3 at .244 is the weak one in every dialect because it is the longest sentence, so a mean flatters more than the lines do. |
| Saudi | the same model on its documented recipe, t3 only | MIT | Saudi business set, `SAU-B01` to `SAU-B06` | **0.0893** | - | `saudi_namaa.mp3` | **The pack file.** Same scorer, same method, same six beats as the row above; the numbers differ because the audio does, and the second run dropped the two weight sets the card never asks for. Per line **.0732 / .0851 / .2222 / .0909 / .0312 / .0333**, stored as `cer_pack` in the set records, and line 3 at .2222 is the weak one here too. **How it is loaded:** NAMAA's t3 weights go onto Chatterbox multilingual by the model's own documented recipe (`from_pretrained`, then the t3 weights, then `language_id="ar"`). NAMAA publishes no separate speaker artefact, and its `conds.pt` is a plain dict of the base model's conditionals rather than a named speaker, so the timbre is the base model's and the prosody is NAMAA's. It is not a Gulf speaker voice, and it is not a failed load: this is what the model is. |
| Levantine | `oddadmix/tiny-voca-neural-levantine-code-switching`, female | Apache-2.0 | 3 demo lines | **7.2%** mean | - | `levantine_female_line1.wav` | Per line 1.8% / 13.5% / 6.2%. A four-country mix, not a per-country voice. |
| Levantine | the same, male | Apache-2.0 | 3 demo lines | **5.4%** mean | - | `levantine_male_line1.wav`, `levantine_male_line3.wav` | Per line 0.0% / 11.5% / 4.6%. |
| Levantine | `oddadmix/tiny-voca-neural-levantine-code-switching`, female (`lv_female`) | Apache-2.0 | Levantine business set, `LEV-B01` to `LEV-B06` | **0.0657**, range 0.00%-21.21% | - | `levantine.mp3` | Per line .0250 / .1364 / .0208 / .2121 / .0000 / .0000, committed in `data/testset_levantine_business.jsonl`. **Two lines at zero, and one line at .2121 carries most of the mean**, so read the per-line column rather than the mean alone. **It diacritises its own input:** its front end vowels Levantine runs with CATT (`abjadai/catt`, Apache-2.0, ONNX) before applying Arabic pronunciation rules, and its card accepts text with or without vowel marks, so it is the only engine in this pack that never sees undiacritised Arabic. It scored 0.0657 against the Emirati piper's 0.2705 on the same six beats with the same harness, a four-fold gap between two small CPU models; that comparison is **not controlled** (different text, different voice, different architecture), so the diacritisation reading is a hypothesis and `docs/findings.md` carries it as one. A Levantine mix over Syrian, Lebanese, Jordanian and Palestinian forms together, never one country's accent. |
| Sudanese | `MuntasirElagami/sudanese-chatterbox` | MIT | `SUD-B01` to `SUD-B06` | **0.153** (0.1525 raw) | - | `sudanese6.mp3` | Per line .111 / .146 / .157 / .097 / .114 / .290. One line at 0.290 is close to unusable. No cloned reference voice. |
| MSA | `silma-ai/silma-tts` | Apache-2.0 | not scored | - | - | `msa_silma.mp3` | 23.4 s sample transcribes cleanly and fluently. No CER: the MSA lines of the fixed set have not been run. |
| MSA | `oddadmix/Nabra-82M-v0.1` | Apache-2.0 | MSA business set, `MSA-B01` to `MSA-B06` | **0.1044** | - | `msa_nabra.mp3` | **The pack's MSA entry.** The voice is the model's own single speaker (`af_msa`), no reference clip. Per line **.1538 / .0816 / .1200 / .0312 / .2121 / .0278**, committed in `data/testset_msa_business.jsonl`. |
| MSA | `silma-ai/silma-tts` | Apache-2.0 | MSA business set, `MSA-B01` to `MSA-B06` | **0.043** | - | `msa_silma6.mp3` | **Higher accuracy and not the pack entry.** Its voice is zero-shot cloned from `ar.ref.24k.wav`, published in the SILMA repository with no speaker, no dataset and no consent stated for that clip. The pack took Nabra at .1044 instead, a 2.4x cost in ASR accuracy, to keep the chain clean. Per line **.0426 / .0172 / .0317 / .0000 / .0476 / .1190**, stored as `cer_silma` in the same records. |
| Emirati | `vadimbelsky/arabic-emirati-female-piper` | MIT | Emirati business set, `EMI-B01` to `EMI-B06`, text as written | **27.05%**, range 9.38%-51.22% | - | `emirati.mp3` | **This is the pack entry:** piper voice, MIT, Emirati, CPU, no vowelling. Per line .5122 / .2553 / .2727 / .2222 / .0938 / .2667. **The range is the story: .09 to .51 is not one quality.** Cause, and it is not the model's fault: piper reads diacritised Arabic well and this build's tashkeel hook is empty, so the text went in undiacritised and line 1 came back as garbage. The undiacritised file is the entry partly so the pack carries no dependency on a voweller whose licence chain is not settled; the row below carries that note. |
| Emirati | the same voice, text vowelled first with `catt-tashkeel` 1.0.2 | MIT (voice), Apache-2.0 (voweller) | Emirati business set, `EMI-B01` to `EMI-B06`, diacritised | **16.49%** (0.16495 raw), range 3.12%-40.91% | - | `emirati_diacritised.mp3` | **The controlled test, not the pack entry.** Per line .2439 / .1277 / .4091 / .1111 / .0312 / .0667, against .5122 / .2553 / .2727 / .2222 / .0938 / .2667 for the same six beats, same voice, same model, with the only change being that the text was vowelled first. **A 39% cut, five of six lines better, line 1 halved, and line 3 worse after than before (.2727 to .4091).** The flaw is in the tool: catt-tashkeel is trained on MSA and classical Arabic (Tashkeela), so a Gulf file vowelled by it is a cross-dialect step, and it imposes MSA case endings a dialect speaker does not pronounce. Its own output shows them: عَرْضٌ خَاصٌّ for عرض خاص, بِوَاحِدٍ for بواحد, مَشْكُورٌ for مشكور. Part of the gain is given back, line 3 is where it shows, and a Gulf-specific voweller is the obvious next step. Two of the six vowelled lines are wrong before piper sees them (line 1 splits هلا والله, line 3 gives دوم a nominative ending), and the vowelled text of all six is stored in the set beside the plain text so the run re-runs from the repository. **Licence note:** the CATT repository says it moved from CC-BY-NC to Apache-2.0, so the licence depends on which artefact and version you take; the pip package 1.0.2 declares the Apache classifier, and its training-corpus terms (Tashkeela) are not verified here. That unsettled chain is the other reason this file is not the pack entry. |
| Iraqi, Moroccan | `oddadmix/lahgtna-chatterbox-v1` | MIT | not scored | - | - | - | Blocked on the chatterbox S3Gen version conflict before scoring. |
| Egyptian | `oddadmix/chatterbox-egyptian-v0` (`chatterbox_egy`) | MIT | fixed 12 lines | **20.90%**, range 3.90%-47.92% | - | `chatterbox_egy_EGY-01.wav` | A mean here hides the shape: respectable on short lines, falls apart on the long ones. Worst are EGY-01 (.4792) and EGY-02 (.4133), the two longest lines in the set; best is EGY-06 (.0390). Grafted onto stock `ResembleAI/chatterbox` because its own `from_local` fails against the installed S3Gen: one s3gen tensor fell back to the stock value and it speaks in the stock model's default voice, so this is the fine-tune's acoustic weights, not its packaged pipeline. |
| Egyptian | `oddadmix/lahgtna-chatterbox-v1` (`lahgtna_v1`) | MIT | fixed 12 lines | **29.52%**, range 9.09%-64.52% | - | `lahgtna_v1_EGY-01.wav` | Same shape and worse: good on short lines, broken on long ones. Worst is EGY-10 (.6452), then EGY-01 (.5312) and EGY-11 (.4419); best is EGY-09 (.0909). Same graft, same single s3gen fallback, same stock default voice. Worst of the three Egyptian options on these lines. |
| Saudi | `Messam174/tiny-voca-arabic-TTS-saudi`, voice `a000`, card's release settings | Apache-2.0 | round-2 fixed set, 26 lines, `SAU-26-01` to `SAU-26-26` | **5.17%** (numeric-aware 2.39%) | - | `round2_tv_saudi_a000.mp3` | **The best Saudi row in the round, and the cheapest configuration tested.** Per line 0.0000 / 0.0000 / 0.0000 / 0.0000 / 0.0000 / 0.0000 / 0.0000 / 0.0000 / 0.3333 / 0.2391 / 0.0000 / 0.0000 / 0.0000 / 0.0192 / 0.0000 / 0.0222 / 0.0000 / 0.0732 / 0.2727 / 0.0000 / 0.1818 / 0.0541 / 0.0526 / 0.0333 / 0.0500 / 0.0119. Range 0.00% to 33.33%, and the 33.33% is a scoring artefact on the price line, not a synthesis fault: see [round2-saudi-sudanese.md](../round2-saudi-sudanese.md). Voice: one Saudi speaker prepared from public YouTube narration; **no consent statement in the artefact**, so licence and voice provenance are two different answers here. |
| Saudi | the same, plus the card's denoise post-filter | Apache-2.0 | round-2 fixed set, 26 lines, `SAU-26-01` to `SAU-26-26` | **4.94%** (numeric-aware 2.87%) | - | `round2_tv_saudi_a000_dn.mp3` | Better on the strict reading, worse on the numeric one (2.87% against 2.39%), so not a claimed improvement. Per line 0.0000 / 0.0000 / 0.0000 / 0.0000 / 0.0000 / 0.0625 / 0.0000 / 0.0000 / 0.3333 / 0.2391 / 0.0000 / 0.0000 / 0.0000 / 0.0385 / 0.0000 / 0.0222 / 0.0000 / 0.1220 / 0.2727 / 0.0000 / 0.0000 / 0.0541 / 0.0789 / 0.0000 / 0.0500 / 0.0119. |
| Saudi | the same, speed 0.9 | Apache-2.0 | round-2 fixed set, 26 lines, `SAU-26-01` to `SAU-26-26` | **4.14%** (numeric-aware 3.02%) | - | `round2_tv_saudi_a000_slow.mp3` | The lowest strict mean of the five and a worse numeric mean, and it introduced a wrong word on line 04 ("حطني" for "عطني"), so the mean flatters it. Per line 0.0000 / 0.0000 / 0.0000 / 0.0357 / 0.0000 / 0.0625 / 0.0000 / 0.0000 / 0.3571 / 0.0000 / 0.0000 / 0.0000 / 0.0000 / 0.0577 / 0.0000 / 0.0222 / 0.0000 / 0.0732 / 0.3182 / 0.0000 / 0.0000 / 0.0000 / 0.1053 / 0.0333 / 0.0000 / 0.0119. |
| Saudi | `oddadmix/tiny-voca-neural-saudi-code-switching`, `sacs_female` | Apache-2.0 | round-2 fixed set, 26 lines, `SAU-26-01` to `SAU-26-26` | **6.09%** (numeric-aware 4.35%) | - | `round2_tv_saudi_sacs_female.mp3` | The other engine family, with an explicit Saudi front end (no case endings, ق as g, Saudi lexicon) and **synthetic voices trained from scratch on synthetic speech, so no real person is in the chain**. Per line 0.0000 / 0.0000 / 0.0000 / 0.2143 / 0.0323 / 0.0625 / 0.0278 / 0.0000 / 0.2857 / 0.2391 / 0.0000 / 0.0000 / 0.0000 / 0.0769 / 0.1042 / 0.0000 / 0.0263 / 0.0732 / 0.2727 / 0.0625 / 0.0227 / 0.0270 / 0.0000 / 0.0333 / 0.0000 / 0.0238. It loses to `a000` on this ASR partly *because* it is more Saudi: line 04's "رقم" came back as "رجم", which is what an MSA ASR does with a spoken g. |
| Saudi | `oddadmix/tiny-voca-neural-saudi-code-switching`, `sacs_male` | Apache-2.0 | round-2 fixed set, 26 lines, `SAU-26-01` to `SAU-26-26` | **9.39%** (numeric-aware 7.15%) | - | `round2_tv_saudi_sacs_male.mp3` | Worst of the five. Per line 0.1250 / 0.1000 / 0.0000 / 0.1429 / 0.1613 / 0.0312 / 0.0278 / 0.0333 / 0.3333 / 0.2391 / 0.0000 / 0.0857 / 0.0606 / 0.1154 / 0.1042 / 0.0000 / 0.0526 / 0.0244 / 0.2273 / 0.1250 / 0.2273 / 0.0541 / 0.0789 / 0.0333 / 0.0000 / 0.0595. |

**Round 2, the 26-line sets.** The six-line business rows above cannot rank two working engines, so a second, larger fixed set was built for the two candidate alternatives and run: 26 parallel beats per dialect, `data/testset_saudi_26.jsonl` and `data/testset_sudanese_26.jsonl`. The full record, including what each configuration did and what is not established, is [round2-saudi-sudanese.md](../round2-saudi-sudanese.md). **No Sudanese row appears below**, and that is deliberate: the only permissively licensed Sudanese engine needs a GPU this project's CPU box does not have, and the only Sudanese model that fits on CPU is CC-BY-NC-4.0. [Notebook 09](../notebooks/09_round2_saudi_sudanese_colab.ipynb) runs it. Every Saudi row here also carries a **numeric-aware** second reading beside the strict one, because the strict scorer deletes ASR digits and so scored a correctly spoken price as a total loss; the strict figure is the one quoted.

**Line 19, spelled as names.** The same voice on the same line, with the letters written as their spoken names by `ttsbench.letters` instead of as isolated letters: **0.0833** against **0.2727**, a 69.5% cut, scored against the text that was sent. Audio: `round2_letternames_SAU-26-19.mp3`. Both rows are in `round2_scores.json` (`tv_saudi_a000` and `tv_saudi_a000_letternames`), and the rule changes no other line.

## Per-line CER, the three Egyptian engines

A single mean on these rows is misleading, so the per-line numbers are here. The two MIT fine-tunes are respectable on the short lines and fall apart on the long ones; KemeTone's spread is narrower and it is the best of the three on these lines.

| Line | KemeTone | chatterbox-egyptian-v0 | lahgtna-chatterbox-v1 |
|---|---|---|---|
| EGY-01 | 0.0833 | 0.4792 | 0.5312 |
| EGY-02 | 0.2800 | 0.4133 | 0.3600 |
| EGY-03 | 0.1277 | 0.2447 | 0.1702 |
| EGY-04 | 0.1182 | 0.1000 | 0.1182 |
| EGY-05 | 0.2830 | 0.1321 | 0.2830 |
| EGY-06 | 0.0649 | 0.0390 | 0.2078 |
| EGY-07 | 0.1068 | 0.0874 | 0.1942 |
| EGY-08 | 0.2857 | 0.2619 | 0.2500 |
| EGY-09 | 0.0808 | 0.1212 | 0.0909 |
| EGY-10 | 0.1613 | 0.1452 | 0.6452 |
| EGY-11 | 0.1395 | 0.3721 | 0.4419 |
| EGY-12 | 0.0750 | 0.1125 | 0.2500 |
| **Mean** | **0.1505** | **0.2090** | **0.2952** |

**Comparison limitation, and it matters.** Both of these ran grafted: their t3/s3gen/ve on stock `ResembleAI/chatterbox`, with one s3gen tensor falling back to the stock value, and speaking in the stock model's default voice. KemeTone's 0.1398 came from its own kokoro pipeline with no chatterbox anywhere in it. So KemeTone's number is comparable to the benchmark's other rows, but **not strictly comparable to these two**, and the three numbers should not be read as measured the same way. KemeTone also has three ASR passes (0.1398, 0.1428, 0.1505); the table uses the Kaggle 0.1505 because it is the re-runnable one.

**Sample-pack standard:** six dialects, the same six beats each, one file each, 20-30 s target, mp3, same sample rate, with Saudi at 19.4 s and the reason recorded in [sample-pack.md](../sample-pack.md). All six are in and measured, and that file carries the per-dialect provenance: licence clearance and voice provenance are answered there as two separate questions, because only the first is settled for all six. **None of the six is a fixed-set benchmark row.** Each number is a six-line business-set run over the file that ships, against the reference text in the set file the pack row names. The fixed set, `data/testset.jsonl`, has 84 lines and no Levantine lines at all, and no engine has been run over its MSA, Saudi, Emirati, Algerian, Iraqi or Moroccan lines.

### The six pack files, four ways to measure the same audio

All four use `faster-whisper small` in Arabic, beam 5, int8 on CPU. Pass 1 scored each line on its own audio as the engine produced it. Stream is one transcription of the shipped file, split into the six beats by best-fit text alignment. Cut is the shipped file cut at those boundaries and transcribed piece by piece. Whole file is one transcription and one CER against the six lines concatenated, with no cut at all.

| Row | Pass 1 | Stream | Cut | Whole file | Quoted |
|---|---|---|---|---|---|
| MSA, `msa_nabra.mp3` | .1044 | .1132 | .0943 | .1088 | **.1132** |
| Egyptian, `egyptian_kemetone6.mp3` | .1248 | .0974 | .1128 | .1004 | **.1248** |
| Saudi, `saudi_namaa.mp3` | .0893 | .0895 | .0831 | .0913 | **.0913** |
| Emirati, `emirati.mp3` | .2705 | .2021 | .2214 | .2130 | **.2705** |
| Levantine, `levantine.mp3` | .0657 | .0184 | .0472 | .0219 | **.0657** |
| Sudanese, `sudanese6.mp3` | .1525 | .1007 | .1312 | .1037 | **.1525** |

The model is not in question: the cut pass reproduces pass 1 exactly on individual lines (MSA lines 1 to 4 and 6, Levantine line 3, Emirati line 5), which is what identical settings look like. Cutting alone moves the number, Levantine from .0184 to .0472 and Sudanese from .1007 to .1312, so the disagreement is where the audio is cut and whether the transcript is one stream. The quoted figure is a **ceiling, not a single measurement**: it is the highest of the four, because they disagree and a client should not be handed the best of them, and the spread is what the measurement honestly looks like. `scripts/rescore_pass2.py` and `scripts/rescore_cut.py` reproduce the measurements, and every per-line value is in the sets as `cer_pass2`, `cer_cut` and `cer_pass2_whole_file`.

**The six business sets are not a league table.** Each set is the same six moves written in that variety's own phrasing, and each was run on a different engine, so a business-set mean compares an engine-and-text pair, not a dialect. Levantine at 0.0657 and Emirati at 0.2705 undiacritised do not say Levantine Arabic is four times easier; they say those two engines, on their own text, produced those numbers. Like-for-like comparisons exist in two places only: the twelve Egyptian lines, where several engines ran the same text, and the two Emirati rows above, where one build ran the same six lines twice with only the vowelling changed.

## Audio in this folder

| File | Dialect | Model | Duration |
|---|---|---|---|
| `levantine_male_line1.wav` | Levantine, male | tiny-voca Levantine, Apache-2.0 | 5.79 s |
| `levantine_female_line1.wav` | Levantine, female | tiny-voca Levantine, Apache-2.0 | 5.69 s |
| `levantine_male_line3.wav` | Levantine, male | tiny-voca Levantine, Apache-2.0 | 6.25 s |
| `saudi_female_line1.wav` | Saudi, female | tiny-voca Saudi, Apache-2.0 | 6.91 s |
| `egyptian_kemetone.mp3` | Egyptian | KemeTone, Apache-2.0, GPU run | 20.43 s |
| `msa_silma.mp3` | MSA | SILMA, Apache-2.0, GPU run | 23.43 s |
| `saudi_namaa.mp3` | Saudi | NAMAA Saudi t3 on Chatterbox multilingual, MIT | 19.42 s |
| `saudi6.mp3` | Saudi | same recipe, earlier run, superseded by `saudi_namaa.mp3` | 20.18 s |
| `sudanese6.mp3` | Sudanese | sudanese-chatterbox, MIT | 21.62 s |
| `egyptian_ali.mp3` | Egyptian | AliAbdallah Chatterbox, Apache-2.0 | 23.82 s |
| `chatterbox_egy_EGY-01.wav` | Egyptian | chatterbox-egyptian-v0, MIT, grafted | 6.96 s |
| `lahgtna_v1_EGY-01.wav` | Egyptian | lahgtna-chatterbox-v1, MIT, grafted | 7.50 s |
| `kemetone_EGY-01.wav` | Egyptian | KemeTone, Apache-2.0, own kokoro pipeline | 7.50 s |
| `emirati.mp3` | Emirati | vadimbelsky arabic-emirati-female-piper, MIT, CPU, no vowelling. The pack entry | 25.79 s |
| `emirati_diacritised.mp3` | Emirati | same voice, text vowelled with catt-tashkeel 1.0.2. The controlled test, not the pack entry | 26.12 s |
| `levantine.mp3` | Levantine, female | tiny-voca Levantine, Apache-2.0, CPU | 26.15 s |
| `msa_nabra.mp3` | MSA | Nabra-82M-v0.1, Apache-2.0 | 26.53 s |
| `egyptian_kemetone6.mp3` | Egyptian | KemeTone, Apache-2.0 | 29.61 s |
| `msa_silma6.mp3` | MSA | SILMA, Apache-2.0, reference-cloned voice, not the pack entry | 32.89 s |
| `round2_tv_saudi_a000.mp3` | Saudi | tiny-voca-arabic-TTS-saudi, `a000`, Apache-2.0, CPU | 106.9 s, 26 lines |
| `round2_tv_saudi_a000_dn.mp3` | Saudi | the same voice with the card's denoise post-filter | 106.9 s, 26 lines |
| `round2_tv_saudi_a000_slow.mp3` | Saudi | the same voice at speed 0.9 | 118.3 s, 26 lines |
| `round2_tv_saudi_sacs_female.mp3` | Saudi | tiny-voca-neural-saudi, `sacs_female`, Apache-2.0, CPU | 113.4 s, 26 lines |
| `round2_tv_saudi_sacs_male.mp3` | Saudi | tiny-voca-neural-saudi, `sacs_male`, Apache-2.0, CPU | 119.1 s, 26 lines |

The two `EGY-01` files are the worst-scoring line of each of those runs (CER .4792 and .5312), kept so the failure can be listened to rather than only read. All nineteen files are in the repository. Each was decoded end to end with ffmpeg before it was committed, with no decode error, and the durations above are the measured ones from `ffprobe`, not estimates. None of them was re-encoded on the way in. The six earlier files were also transcribed back with the same ASR to confirm they are intelligible speech.

## The sets

| Set | File | Lines | What it is |
|---|---|---|---|
| Fixed benchmark | `data/testset.jsonl` | 84 | 12 per variety for MSA, Egyptian, Saudi, Emirati, Algerian, Iraqi and Moroccan, with the licence of every line. |
| Sudanese business | `data/testset_sudanese_business.jsonl` | 6 | `SUD-B01` to `SUD-B06`, written for the sample pack, each record carrying the CER it produced. |
| Sudanese conversational | `data/testset_sudanese.jsonl` | 4 | Four Khartoum beats, committed, **unscored**. |
| Levantine demo | `data/testset_levantine.jsonl` | 3 | The three Levantine lines above, with the per-line CER for both voices. |
| Saudi demo | `data/testset_saudi_demo.jsonl` | 1 | The one Saudi line above, with the per-line CER for both voices. |
| Egyptian business | `data/testset_egyptian_business.jsonl` | 6 | `EGY-B01` to `EGY-B06`, the same six business beats in Egyptian phrasing: each record carries the AliAbdallah per-line CER and the KemeTone six-beat per-line CER beside it. |
| Saudi business | `data/testset_saudi_business.jsonl` | 6 | `SAU-B01` to `SAU-B06`, the same six beats in Saudi phrasing: each record carries the per-line CER of the earlier `saudi6.mp3` pass as `measured_cer` and the pack file's per-line CER as `cer_pack`, with the audio each belongs to named. |
| MSA business | `data/testset_msa_business.jsonl` | 6 | `MSA-B01` to `MSA-B06`, the same six beats in MSA: each record carries the Nabra per-line CER, the SILMA per-line CER beside it, and the audio each came from. |
| Levantine business | `data/testset_levantine_business.jsonl` | 6 | `LEV-B01` to `LEV-B06`, the same six beats in Levantine phrasing, now measured: per-line CER and the voice filled in. |
| Emirati business | `data/testset_emirati_business.jsonl` | 6 | `EMI-B01` to `EMI-B06`, the same six beats in Emirati phrasing, measured twice: each record stores the plain text, the vowelled text, the plain CER and the diacritised CER. The pack entry is the plain run. |
| Saudi round 2 | `data/testset_saudi_26.jsonl` | 26 | `SAU-26-01` to `SAU-26-26`, 26 parallel beats in Najdi Saudi phrasing, each record carrying its beat, its purpose and its text licence. Written for this evaluation. Measured by five configurations; the per-line scores are in `round2_scores.json`. |
| Sudanese round 2 | `data/testset_sudanese_26.jsonl` | 26 | `SUD-26-01` to `SUD-26-26`, the same 26 beats in Sudanese phrasing. Written for this evaluation. **Unscored**: no permissively licensed Sudanese engine runs on the CPU box. |

Raw means are given next to the rounded figures because Python's `round()` uses banker's rounding: `round(0.1525, 3)` returns 0.152, while the figure published from the run is 0.153. The raw number is the one to recompute against.

The six moves are the same in every set, in this order: greeting, offer, menu question, thanks, offer of help, handover. The three new sets are deliberately dialect-marked rather than MSA under a different label: MSA uses نحن / لدينا / هل ترغب, Levantine uses نحنا / عنّا / تنين / بتحب / بدّك, Emirati uses ويانا / تبا / اليديد / دوم / مشكور. The Emirati and Levantine sets are measured; the MSA set still has empty CER fields until its audio exists.

The business, demo and conversational sets are written by hand for these evaluations, so there is no corpus licence question about the text. Their numbers are evidence that a model works, not a ranking: one unusual line moves a mean over six lines by several points.

## Charts

- `cer_finetune_vs_base.png` - Egyptian CER before and after the Habibi fine-tune, four lines.
