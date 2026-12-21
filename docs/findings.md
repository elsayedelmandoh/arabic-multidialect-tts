# Findings log

Running log of what was checked and what it said. Newest first. One entry per finding: date, what was checked, what it said, what it changes, source link. Kept in the same commit as the change it causes.

---

## 2026-12-21, The two scorer passes disagreed because of the cutting, not the ASR, and the pack quotes the highest of four

- Checked: the same six pack files, same model and settings (`faster-whisper small`, Arabic, beam 5, int8 on CPU), measured two ways that differ only in geometry. **Stream:** one transcription of the shipped file, the six beats recovered by best-fit text alignment. **Cut:** the shipped file cut into six pieces at those boundaries, each piece transcribed on its own. Both are compared against pass 1, which scored each line on its own audio, and against a whole-file CER that needs no cut.
- Said, pass 1 then stream then cut then whole file: MSA .1044 / .1132 / .0943 / .1088; Egyptian .1248 / .0974 / .1128 / .1004; Saudi .0893 / .0895 / .0831 / .0913; Emirati .2705 / .2021 / .2214 / .2130; Levantine .0657 / .0184 / .0472 / .0219; Sudanese .1525 / .1007 / .1312 / .1037.
- **The model is not in question.** The cut pass reproduces pass 1 exactly on individual lines: MSA lines 1 to 4 and 6 (.1538, .0816, .1200, .0312, .0278), Levantine line 3 (.0208) and Emirati line 5 (.0938). Identical values on individual lines are what identical settings look like, so the earlier "different environment" note was wrong and is superseded here.
- **The cutting is what moves the number.** With the model held fixed, Levantine goes from .0184 in one stream to .0472 cut into pieces, and Sudanese from .1007 to .1312. The residual gap between Cut and Pass 1 is the boundary sitting a little differently from where the generator cut the original line audio.
- **It lands between, and that is the answer rather than a guess.** Neither a pure scorer effect nor a pure segmentation effect: geometry accounts for most of the Levantine gap and about a third of the Emirati one, and boundary placement accounts for the rest. Nothing is averaged and no row is replaced.
- What the pack now does: it quotes the **highest of the four** for each row, with the spread in the next column and the rule stated in one sentence, because four measurements that disagree should not hand a client the best of them. The per-line values of all four live in the sets as `measured_cer`, `cer_pass2`, `cer_cut` and `cer_pass2_whole_file`.
- Open: a pass cut at the generator's own boundaries would remove the last variable, and we do not hold those boundaries. Until then the quoted figure is a ceiling rather than a precise value, and the record says so.
- Source: `scripts/rescore_cut.py`, `scripts/rescore_pass2.py`; the six files in `docs/results/`; runs of 21 December 2026

---

## 2026-12-21, A second scorer pass over the six pack files, kept beside the first and not on top of it

- Checked: the six files that ship in the pack, transcribed again with `faster-whisper small` in Arabic, beam 5, int8 on CPU. This pass took each concatenated file once, recovered the six beats by a best-fit contiguous split of the transcript against the six reference lines, and also computed a whole-file CER that needs no split. `scripts/rescore_pass2.py` reproduces it.
- Said, pass 1 mean then pass 2 mean, with the whole-file figure in brackets: MSA .1044 then **.1132** (.1088); Egyptian .1248 then **.0974** (.1004); Saudi .0893 then **.0895** (.0913); Emirati .2705 then **.2021** (.2130); Levantine .0657 then **.0184** (.0219); Sudanese .1525 then **.1007** (.1037).
- What holds across both: the ordering at the ends. Levantine is the best file and Emirati the worst in both passes, Saudi is unchanged to three places, and the Emirati first line is the worst line in both (.5122 and .4878). The per-line shape of the failures is the same shape in both passes, which is the useful corroboration.
- What does not hold: the middle of the table. Egyptian and Sudanese sit above MSA in the first pass and below it in the second, and Levantine's mean falls by two thirds. **The gap is larger than KemeTone's scorer spread and the cause is not established.** The two passes ran in different environments and transcribed the same audio differently; nothing here says which is closer to the truth.
- How it is recorded: both numbers sit side by side per row in `docs/sample-pack.md` and `docs/results/README.md`, the per-line pass 2 values are `cer_pass2` in each set, and neither is averaged with the other or substituted for it.
- Open: a third pass in the first pass's exact environment would separate environment from scorer. Until then the pack carries two numbers and says so.
- Source: `scripts/rescore_pass2.py`; the six files in `docs/results/`; run of 21 December 2026

---

## 2026-12-21, KemeTone's licence read at the source, and its voice section quoted rather than paraphrased

- Checked: the KemeTone model card at https://huggingface.co/Rabe3/kemetone and its weights artefact's metadata, for the licence string and for any consent or commercial-use statement in the card itself.
- Said, licence: the artefact's `license` field is `apache-2.0` and the tag is `license:apache-2.0`. The card's specifications table reads "Licence | Apache 2.0". Its Licence and credits section reads "Released under Apache 2.0, inheriting the licence of the Kokoro architecture it builds on." **No separate LICENSE file is published in the repository**, which is worth recording next to the string, as with the Habibi checkpoints. The licence question is settled on those three statements and nothing stronger.
- Said, voice: the card carries a Responsible use section that opens "This voice is modelled on a real person. Please treat it accordingly:" and then sets conditions on use, no impersonation or putting words in a real person's mouth, no fraud, harassment, political disinformation or defeating voice authentication, disclosure of synthetic speech where an audience might assume it is human, and downstream users responsible for personality-rights law. That is a condition on use set by the publisher. **It is not a consent from the person whose voice it is, and the card names no one.**
- Changes: the repository now states the licence exactly as the card states it, with the card URL beside it, in the two KemeTone rows of `docs/results/README.md`, in `docs/licence-review.md`, in `docs/dialect-coverage.md`, in `docs/sample-pack.md`, in `docs/STATUS.md` and in the README's picks. The Responsible use section is quoted verbatim where it applies, so nobody has to take our paraphrase of it.
- Not changed: the voice-provenance column stays as it is, one of six accounted for and five not established. A weights licence is not voice provenance, and the card's conditions on use do not make it one.
- Open: nothing on the licence. On the voice, a written release from the person behind it would change the record, and the card supplies none.
- Source: https://huggingface.co/Rabe3/kemetone (card text and artefact metadata), read 21 December 2026

---

## 2026-12-21, A consent claim we could not evidence is gone, and the provenance column now answers whose voice it is

- Checked: every sentence in the repository that speaks to the clearance of the KemeTone voice, against the artefact itself.
- Said: two places said "consent confirmed by the repository owner". The artefact says no such thing. Its card states the voice is modelled on a real person and names no one, and it carries no consent statement. Nothing we hold establishes consent, so the claim is removed rather than softened, and the weaker provable version is now the only one in the repository: Apache-2.0 weights, a voice modelled on a real person whom the card does not name, no consent statement in the artefact, and the commercial position on that voice not established by anything we hold.
- Also found: the provenance column answered the licence question and not the voice question. It now says, row by row, whose voice it is. Levantine is trained from scratch on synthetic speech, so no real person is in the chain. MSA ships a voicepack (`af_msa`) and the card does not say whether it is a recording of a real person or synthetic, so its origin is unknown rather than clean. Egyptian is a real person the card does not name. Emirati's training voice has a provenance unknown to us. Saudi and Sudanese speak in chatterbox's default speaker, whose identity and consent the model we load does not state, and neither artefact says what trained the fine-tune.
- Changes: the summary is now two statements rather than one, because licence clearance and voice provenance are different questions and only the first is settled for all six. `docs/sample-pack.md` carries both, the KemeTone rows in `docs/results/README.md` and `docs/dialect-coverage.md` carry the corrected wording, and the pack standard line is back to its 20-30 second target with Saudi's 19.4 s named as the exception rather than the standard quietly widened to fit it.
- Open: a written release from the person behind the KemeTone voice would change this row, and nothing we hold supplies one. Until one is on record, the position stays not established and no sentence anywhere reads as a clearance claim. The repository does not attribute the question to any named person, here or in the licence and provenance text.
- Source: https://huggingface.co/Rabe3/kemetone ; `docs/sample-pack.md`

---

## 2026-12-21, The pack is complete, and its MSA entry is the worse number on purpose

- Checked: the six business sets against the six pack files, one per dialect, each duration measured with `ffprobe` and each file decoded end to end; and the two MSA candidates scored on the same six beats.
- Said: MSA Nabra **.1044**, Egyptian KemeTone **.1248**, Saudi NAMAA **.0893**, Emirati piper **.2705**, Levantine tiny-voca **.0657**, Sudanese **.1525**. Durations 19.4 to 29.6 seconds.
- The MSA entry is Nabra at .1044, not SILMA at **.043**. SILMA is more accurate by 2.4 times and its voice is zero-shot cloned from `ar.ref.24k.wav`, published in the SILMA repository with no speaker, no dataset and no consent stated for that clip. The pack takes the clean chain and pays for it in accuracy, and the cost is stated beside the number rather than left for a reader to discover. SILMA's file stays in the folder as the reference-cloned comparison.
- Provenance, per dialect rather than in a footnote: four of the six have nothing external to clear (MSA, Saudi, Levantine, Sudanese, and two of those speak in chatterbox's default speaker); two are single-speaker models whose speaker is unnamed and unstated (Egyptian, Emirati); the reference-cloned voice is out of the pack.
- Two Egyptian numbers that must not be mixed: .1248 on the six business beats, .1505 on the twelve-line benchmark set. Different sets, different runs.
- The Saudi gap is explained, and it is not a scorer effect: **.0825 is `saudi6.mp3`** (20.2 s, NAMAA's t3 plus its `s3gen` and `ve`) and **.0893 is `saudi_namaa.mp3`** (19.4 s, the documented t3-only recipe). Same scorer, same method, same six beats, different audio, because the second run dropped two weight sets the card never asks for. The pack quotes .0893 because that is the file that ships, `saudi6.mp3` stays as the intermediate, and each file carries its own per-line scores in the set records: `measured_cer` for `saudi6.mp3`, `cer_pack` for the pack file (.0732 / .0851 / .2222 / .0909 / .0312 / .0333, which compute to .0893).
- The distinction worth keeping, because the two spreads look alike and are not: KemeTone's 0.1398 / 0.1428 / 0.1505 is a **scorer** effect on identical audio and is quoted as 0.14 to 0.15 for that reason; the Saudi pair .0825 and .0893 is **two different files**. Applying either explanation to the other row gets it wrong.
- Corrects the earlier entry of today: when `saudi_namaa.mp3` replaced `saudi6.mp3` I wrote that the per-line CER and the line-3 note were unchanged. That was wrong, because the audio changed. The per-line scores belong to `saudi6.mp3`, the set records now say so, and the pack file carries its mean only.
- Durations: 19.4 to 29.6 seconds, Saudi the only file under 20. A seventh beat would lengthen it and break comparability across the six, so the pack keeps six beats and records the exception.
- Changes: `docs/sample-pack.md` is the record and carries six per-line rows where the scores exist; the MSA set moves from awaiting generation to measured with the Nabra per-line CER and the SILMA per-line CER stored beside it; the Egyptian set gains the KemeTone six-beat per-line column beside the AliAbdallah values; the Saudi set records which file its per-line scores came from; and `msa_nabra.mp3`, `egyptian_kemetone6.mp3` and `msa_silma6.mp3` are in `docs/results/`.
- Open: every pack row now carries its own six per-line scores from its own file. Human listening has still not started, so every number here is intelligibility to an ASR and nothing about how a voice sounds.
- Source: `docs/sample-pack.md`; the six files in `docs/results/`; runs of 21 December 2026

---

## 2026-12-21, Vowelling the text cut the Emirati error 39 percent, and the same run shows an MSA voweller giving part of it back

- Checked: `vadimbelsky/arabic-emirati-female-piper` over the six Emirati business beats, twice, with the same voice, the same model, the same harness and the same ASR. The only difference is that the second run's text was vowelled first with `catt-tashkeel` 1.0.2 before synthesis. Looked at from three directions at once: this controlled pair, KemeTone's diacritised and undiacritised passes on the same twelve lines, and the Levantine engine, which vowels its own input.
- Said, per line, as written to vowelled first: .5122 to .2439, .2553 to .1277, .2727 to .4091, .2222 to .1111, .0938 to .0312, .2667 to .0667. Mean .2705 to **.1649** (0.16495 raw), a **39% cut**, five of six lines better, line 1 halved, and **line 3 worse after than before**.
- The tool, and the flaw inside it: `catt-tashkeel` 1.0.2, Apache-2.0, ONNX Runtime, offline, no key, about 86 MB of models in the run environment. The CATT repository says it moved from CC-BY-NC to Apache-2.0, so the licence depends on which artefact and version you take; the pip package 1.0.2 declares the Apache classifier. It is trained on MSA and classical Arabic (Tashkeela plus pseudo-labelled samples, per the paper's training-data section), so vowelling a Gulf file with it is a **cross-dialect step**. It imposes MSA case endings, and its own output shows them: عَرْضٌ خَاصٌّ for عرض خاص, بِوَاحِدٍ for بواحد, مَشْكُورٌ for مشكور. A dialect speaker does not pronounce those, so part of the gain is being given back, and line 3 is where it shows.
- Visible in the input, before piper saw it: two of the six vowelled lines are already wrong. Line 1's هلا والله comes back as هَلّا وَاَللّهِ, split into two words, and line 3's دوم comes back as دُومُ with a nominative ending, which is the mechanism behind that line's regression showing in the text rather than only in the score. The vowelled text of all six lines is now stored beside the plain text in `data/testset_emirati_business.jsonl`, so the test re-runs from the repository.
- The same question from the other two engines. Inside one engine, same twelve lines: KemeTone **0.1110** on diacritised input against 0.1398 and 0.1505 undiacritised. Across engines, same six beats: Levantine, whose front end vowels Levantine runs with CATT inside the model, **0.0657** against the Emirati piper's 0.2705 undiacritised.
- The Levantine result that prompted the test, on its own terms: mean **0.0657**, per line .0250 / .1364 / .0208 / .2121 / .0000 / .0000, so two lines came back word perfect and one line at .2121 carries most of the mean. A Levantine mix over Syrian, Lebanese, Jordanian and Palestinian forms together, never one country's accent.
- Counter-evidence, kept in the text rather than in a footnote: line 3 regressed, .2727 to .4091, so vowelling is not uniformly better; the voweller is MSA and classical while the text is Gulf, so .1649 is a floor for this approach rather than what a dialect-appropriate voweller would reach; and one six-line set on one voice is not a general law about Arabic TTS.
- What it changes: the pack's Emirati entry is the **undiacritised** file, `emirati.mp3`, labelled piper voice, MIT, Emirati, CPU, no vowelling, so the pack carries no dependency on a voweller whose licence chain is not settled. `emirati_diacritised.mp3` stays in the repository as the controlled test and is marked as not the pack entry. `data/testset_emirati_business.jsonl` stores the plain text, the vowelled text and both CERs per record; `docs/results/README.md` carries both rows with the licence note; `docs/dialect-coverage.md`, `docs/diacritisation.md` and `docs/STATUS.md` carry the result with the flaw attached.
- What travels to a client is the method result rather than the file: vowelling cut the error 39% inside one build, the voweller is MSA and classical rather than Gulf, and a Gulf-specific voweller is the next step. That is the stronger thing to show, and it keeps the licence question out of the delivery.
- Next: a Gulf-specific voweller, and the same before-and-after on the other dialect sets, so the effect is measured where the voweller matches the dialect.
- Source: `catt-tashkeel` 1.0.2 (PyPI, Apache classifier); https://arxiv.org/abs/2407.03236 section 3.1 for the training data; `docs/results/emirati_diacritised.mp3` (26.125 s, 64 kbps mono 24 kHz, decodes clean, byte-identical to the run's output)

---

## 2026-12-21, Emirati measured at 0.2705, and the wide range has a known cause that is not the model

- Checked: `vadimbelsky/arabic-emirati-female-piper` (MIT, piper, CPU) over the six Emirati business beats, each line scored on its own audio with `faster-whisper small` int8 on CPU.
- Said: per line .5122 / .2553 / .2727 / .2222 / .0938 / .2667, mean **0.2705**, range 9.38%-51.22%. The cause of the wide range is known: piper reads diacritised Arabic well and this build's tashkeel hook is empty, so the text went in undiacritised and line 1 came back as garbage. That is a pipeline gap on our side, not a fault in the voice.
- Changes: the Emirati row is measured in `docs/results/README.md` and `docs/dialect-coverage.md`, the mean never travels without the range, and the row says plainly that .09 to .51 is not one quality. `data/testset_emirati_business.jsonl` now carries the per-line CER and the engine that produced it. The audio is committed as `emirati.mp3` (25.788 s, 64 kbps mono 24 kHz, decodes clean).
- Open: a diacritised regeneration is queued and would show whether the range narrows.
- Source: CPU run, 21 December 2026; `docs/results/emirati.mp3`

---

## 2026-12-21, The Saudi row was unfair to NAMAA: what we called a grafting accident is the documented recipe

- Checked: how `NAMAA-Space/NAMAA-Saudi-TTS` is meant to be run, against how our earlier run described it.
- Said: NAMAA publishes no separate speaker artefact. Its card's documented inference is `ChatterboxMultilingualTTS.from_pretrained`, then load the t3 weights, then generate with `language_id="ar"`. No conds, no sgen, no reference clip, and no wav in the repo. The `conds.pt` in it is a plain dict of the base model's conditionals, not a named speaker. So the earlier row's "grafted, one s3gen tensor fell back to stock, not a Gulf speaker voice" read as a defect when it is simply what the model is: NAMAA's prosody on the base model's timbre.
- Changes: the Saudi row in `docs/results/README.md` and in `docs/dialect-coverage.md` now describes the documented load and says both things plainly, that it is not a Gulf speaker voice and that it is not a failed load. The regenerated file `saudi_namaa.mp3` (19.42 s, 0 missing and 0 unexpected keys) replaces `saudi6.mp3` as the Saudi entry; the older file stays in the folder, marked superseded, because the repository does not delete files on a rewrite. The per-line CER and the line-3 note are unchanged.
- Source: https://huggingface.co/NAMAA-Space/NAMAA-Saudi-TTS , GPU-side rerun, 21 December 2026

---

## 2026-12-21, KemeTone settles the Cairene row at 0.1505, and the ASR spread is not a disagreement about the model

- Checked: KemeTone on the twelve EGY lines of `data/testset.jsonl`, raw testset text, no diacritisation, its own kokoro pipeline with no chatterbox and nothing grafted, scored on a Kaggle cuda float16 pass.
- Said: mean CER **0.1505**, per line .0833 / .2800 / .1277 / .1182 / .2830 / .0649 / .1068 / .2857 / .0808 / .1613 / .1395 / .0750; best EGY-06, worst EGY-08. Three passes now exist on the same model and the same clips: 0.1398 (Colab, CPU int8), 0.1428 (a rescore of that audio) and 0.1505 (Kaggle, cuda float16). The spread is the ASR pass, not the audio.
- Changes: the Cairene row quotes **0.1505**, because that is the pass anyone can re-run, and says plainly that it is better documented rather than more correct than 0.1398. The row also states that KemeTone ran on its own pipeline and is comparable to the benchmark's other rows, while the two MIT fine-tunes at 0.2090 and 0.2952 ran grafted and are not strictly comparable to it. The per-line table in `docs/results/README.md` now carries all three engines side by side.
- Open: the diacritised pass at 0.1110 is still pending. It is a bigger effect than the ASR spread, so it is the more interesting number and the row says it is not settled.
- Source: Kaggle cuda float16 pass, 21 December 2026; `docs/results/kemetone_EGY-01.wav`

---

## 2026-12-21, Both MIT Egyptian fine-tunes are worse than KemeTone on the same twelve lines

- Checked: `oddadmix/chatterbox-egyptian-v0` and `oddadmix/lahgtna-chatterbox-v1` over the twelve EGY lines of `data/testset.jsonl`, scored with `faster-whisper small` on cuda float16, diacritics and punctuation normalised, no reference clip.
- Said: `chatterbox_egy` mean CER **0.2090**, range 0.0390 to 0.4792, worst on EGY-01 (.4792) and EGY-02 (.4133), the two longest lines. `lahgtna_v1` mean CER **0.2952**, range 0.0909 to 0.6452, worst on EGY-10 (.6452), then EGY-01 (.5312) and EGY-11 (.4419). Both are respectable on short lines and fall apart on long ones, so the mean is committed with its range and the worst line named. Against KemeTone's **0.1398** on the same twelve lines both are worse, and `lahgtna_v1` is the worst of the three, with the caveat that KemeTone ran on its own kokoro pipeline while these two ran grafted, so the comparison is not strictly like for like.
- Method caveat: both were loaded by grafting their t3/s3gen/ve onto stock `ResembleAI/chatterbox`, because their own `from_local` fails against the installed S3Gen; each had exactly one s3gen tensor fall back to the stock value, and each speaks in the stock model's default voice. These are the fine-tunes' acoustic models, not their packaged pipelines, and pinning `chatterbox-tts` to the right version could change the numbers.
- Changes: both rows are in `docs/results/README.md` and in the Cairene row of `docs/dialect-coverage.md`, beside KemeTone, with the sentence that says plainly that two MIT Egyptian options exist and both are worse. The README results section and STATUS carry the same, and the S3Gen re-run is now the first next action rather than a blocker description.
- Open: the per-line breakdown for both runs is still with the GPU agent and goes in when it arrives.
- Source: notebook 08 run, 21 December 2026

---

## 2026-12-21, The Saudi business set is committed, and the model line is not plain NAMAA

- Checked: the six Saudi business beats that produced the NAMAA 0.082, now committed with their text and per-line CER.
- Said: per line .049 / .043 / .244 / .061 / .031 / .067, mean 0.082, ids `SAU-B01` to `SAU-B06`. The run grafted NAMAA's t3/s3gen/ve onto stock `ResembleAI/chatterbox`; one s3gen tensor fell back to stock and the voice is stock chatterbox's Arabic conditionals rather than NAMAA's own `conds.pt`. Line 3 at .244 is the longest sentence and the weak one in every dialect, so the mean flatters more than the per-line column does.
- Changes: `data/sentences/saudi_business.txt` and `data/testset_saudi_business.jsonl` are committed, the results inventory names the set and the grafted model line, and the coverage row carries both the per-line numbers and the voice caveat. With the Egyptian and Sudanese sets already in, every published business figure now reproduces from the repo.
- Source: GPU-side run, 21 December 2026; `data/testset_saudi_business.jsonl`

---

## 2026-12-21, KemeTone has a twelve-line number, and it is not final

- Checked: KemeTone (`Rabe3/kemetone`, Apache-2.0) generated in a Colab pass over the twelve Egyptian lines of `data/testset.jsonl` and scored with the benchmark ASR.
- Said: CER **0.1398** on that pass. A rescore of the same audio gave **0.1428**, and that discrepancy was never resolved. Diacritised input gave **0.1110**, which fits the model card's own statement that it wants vowelled text.
- Changes: the KemeTone row is no longer "not scored", which had become false. `docs/results/README.md`, `docs/dialect-coverage.md`, the README results section and `docs/STATUS.md` all state 0.1398 with the unresolved 0.1428 and the 0.1110 diacritised figure beside it, and name notebook 04 on Kaggle as the pass that settles it. Nothing presents 0.1398 as final.
- Also in this commit: the six Egyptian business beats (`EGY-B01` to `EGY-B06`) that produced the AliAbdallah 0.199 are committed with their text and per-line CER, so that number now reproduces.
- Sources: Colab GPU pass, 21 December 2026; `data/testset_egyptian_business.jsonl`

---

## 2026-12-21, Three six-line business results: Saudi 0.082, Sudanese 0.153, Egyptian AliAbdallah 0.199

- Checked: three models generated on the GPU side over six-line business sets, every file decoded end to end with ffmpeg, scored with the same `faster-whisper small` pass as the other rows.
- Said: `NAMAA-Space/NAMAA-Saudi-TTS` (MIT) mean CER 0.082 over six business beats, per line .049 / .043 / .244 / .061 / .031 / .067, 20.18 s of audio; its voice is stock chatterbox's Arabic conditionals with one s3gen tensor fallen back to stock, so it is not a Gulf speaker voice. `MuntasirElagami/sudanese-chatterbox` (MIT) mean 0.153 on the committed `SUD-B01` to `SUD-B06`, 21.62 s. `AliAbdallah/egyptian-arabic-tts-chatterbox` (Apache-2.0 weights) mean 0.199 over six beats, per line .205 / .234 / .265 / .207 / .086 / .200, 23.82 s; its voice is cloned from the reference clip published in that repo, which states no consent for the voice.
- Changes: every measured number now lives in one inventory, `docs/results/README.md`, with its set, its ASR and whether its audio is in the repo. The Saudi and Egyptian rows of `docs/dialect-coverage.md` carry the new figures with their caveats. The demo sets behind the Levantine and Saudi numbers are committed as `data/testset_levantine.jsonl` and `data/testset_saudi_demo.jsonl`, so those numbers are reproducible rather than remembered.
- Audio: all three files are now committed in `docs/results/` as `saudi6.mp3`, `sudanese6.mp3` and `egyptian_ali.mp3`, each decoded end to end with ffmpeg and measured with `ffprobe` (20.18 s, 21.62 s, 23.82 s). Open point: the six lines behind the AliAbdallah per-line numbers are unconfirmed, and the inventory says so rather than assuming they were the business six.
- Sources: GPU-side runs, 21 December 2026; audio pending transfer

---

## 2026-12-21, Sudanese passed: mean CER 0.153 over six Khartoum beats

- Checked: `MuntasirElagami/sudanese-chatterbox` generated through the harness as engine `sudanese_chatterbox` and scored with the same `faster-whisper small` pass as every other row.
- Said: every generated file decoded end to end, mean CER 0.153, per line .111 / .146 / .157 / .097 / .114 / .290. The 0.290 line is close to unusable and the mean is over six demo lines rather than a fixed set, so this is evidence that the model works, not a ranking.
- Changes: the Sudanese row moves from "Partial, in test" to **Covered**, the headline count moves from five covered dialects to six, and the section at the bottom of `docs/dialect-coverage.md` records a finished test with its per-line numbers instead of a queued one. Caveat kept in the row: weakest of the covered dialects on CER, single T3 checkpoint on stock chatterbox, no cloned reference voice.
- Corrected the same day: the six lines scored are the Sudanese **business** set (`SUD-B01` to `SUD-B06`, written for the sample pack), not the four conversational lines in `data/testset_sudanese.jsonl`. The 0.153 belongs to the business set and is labelled that way everywhere; the conversational four remain unscored. `data/testset_sudanese_business.jsonl` and `data/sentences/sudanese_business.txt` now hold the exact six lines the run scored, each record carrying the `measured_cer` it produced, so the number reproduces from the repo and can be checked line by line.
- Source: GPU run of engine `sudanese_chatterbox`, reported 21 December 2026

---

## 2026-12-21, Sudanese Chatterbox: the card reports numbers, we have not verified them yet

- Checked: `MuntasirElagami/sudanese-chatterbox`, the only Sudanese TTS artefact found in the sweep. Licence field, file list and card read at the HF API.
- Said: `mit`, `language: apd` (Sudanese Arabic), base model `oddadmix/lahgtna-chatterbox-v1`, fine-tuned on 4.7 h of openly licensed Sudanese speech. The card reports Whisper CER 0.264 for this model against 0.474 for its base and 0.126 for real Sudanese speech, on 50 sentences in four voices held out of training. The repo ships **only** `t3_mtl23ls_v2.safetensors`, and the card's own usage loads stock `ChatterboxMultilingualTTS.from_pretrained` and replaces `model.t3`, which means it sidesteps the S3Gen version conflict that blocks the other two Chatterbox fine-tunes.
- Changes: the engine `sudanese_chatterbox` is in the harness and `data/sentences/sudanese.txt` holds four hand-written Khartoum-Arabic lines, so the evaluation is one command when the GPU slot frees. The coverage row is now "Partial, in test" rather than "unproven". Nothing in the repo repeats the card's CER figures as ours: they are labelled as the author's.
- Sources: https://huggingface.co/api/models/MuntasirElagami/sudanese-chatterbox , https://huggingface.co/MuntasirElagami/sudanese-chatterbox

---

## 2026-12-21, KemeTone works on a GPU and failed on a CPU, and both halves are the record

- Checked: KemeTone (`Rabe3/kemetone`, Apache-2.0) generated on a GPU and again on a CPU, then transcribed with `faster-whisper small`.
- Said: the GPU run produced real speech. The 20.4 s Egyptian sample now in `docs/results/egyptian_kemetone.mp3` transcribes back as the cafe script it was given, near verbatim, with only the usual dialect spelling differences. The CPU run produced no intelligible speech at all: every one of the 12 Egyptian lines, plus a diacritised sentence taken from the model's own example script, came back as an empty transcript. The audio had energy but was not speech.
- Changes: the CPU failure is recorded as an environment fault, the local espeak-ng and phonemiser path, not a fault in the model. KemeTone has no CER row yet because the 12-line run that counts has to happen on a GPU in `notebooks/04_kemetone_eval_colab.ipynb`. The sample is committed so the claim "it works" is checkable by ear.
- Source: `docs/results/egyptian_kemetone.mp3`, `faster-whisper small` int8, 20.43 s

## 2026-12-21, SILMA produced the MSA sample, and it transcribes cleanly

- Checked: the MSA sample from the GPU run, `silma-ai/silma-tts` (Apache-2.0), transcribed with the benchmark ASR.
- Said: 23.4 s of fluent MSA, a cafe script, transcribed back near verbatim with no dialect drift. MSA is the one variety where a permissive model produces clean output without qualification.
- Changes: `docs/results/msa_silma.mp3` is committed with the other samples. No CER row: MSA lines are in the fixed test set but SILMA has not been run over them yet.
- Source: `docs/results/msa_silma.mp3`, `faster-whisper small` int8, 23.43 s

## 2026-12-21, Blocker: the chatterbox wheel and the two MIT fine-tunes disagree on S3Gen

- Checked: loading `oddadmix/chatterbox-egyptian-v0` and `oddadmix/lahgtna-chatterbox-v1` on a GPU to score their generated clips.
- Said: both produced audio, but the clips could not be extracted for scoring. The `chatterbox` 0.1.7 wheel ships an older S3Gen than the two fine-tunes were trained with, so loading their `s3gen` weights raises a `state_dict` mismatch.
- Changes: recorded as a known blocker with a fix direction, not as a model failure. Either pin `chatterbox-tts` to the version each fine-tune was trained against, or load the S3Gen weights through a matching module map, then run `notebooks/08_chatterbox_egyptian_colab.ipynb`. Neither model gets a CER row until then.
- Source: GPU run, state_dict mismatch on S3Gen; notebook 08

## 2026-12-21, Saudi checkpoint scored on one demo line

- Checked: `oddadmix/tiny-voca-neural-saudi-code-switching` (Apache-2.0, 5.73M, CPU) on a Saudi demo line, both voices, same ASR.
- Said: 2.9% CER female and 4.3% male, intelligible with the expected Gulf pronunciation differences.
- Changes: `docs/results/saudi_female_line1.wav` is committed. This is a sanity check on a line written for the demo, not a benchmark row; the fixed test set has 12 Saudi lines and this model has not been run over them.
- Source: `docs/results/saudi_female_line1.wav`

---

## 2026-12-21, KemeTone produced no intelligible speech in this CPU environment, so it is not in the table

- Checked: KemeTone (`Rabe3/kemetone`, Apache-2.0) on the 12 Egyptian lines, run on a CPU box with a locally built espeak-ng shared library, then transcribed with the same `faster-whisper small` pass used for every other row.
- Said: every clip came back with an empty transcript, including a short diacritised sentence taken from the model's own example script. The audio has energy but is not intelligible speech, so the run says nothing about the model. The likely cause is the local espeak-ng build and the phonemiser path, not the weights.
- Changes: KemeTone is left out of the measured table rather than reported as 100% CER. A wrong number is worse than a missing row. Notebook 04 already scripts KemeTone for a GPU run, and notebook 08 covers the two MIT Chatterbox fine-tunes.
- Source: harness run in this environment, 12 clips, empty transcripts from `faster-whisper small` int8

---

## 2026-12-21, A shippable Levantine model exists, and the sweep had missed it

- Checked: every Levantine and Syrian speech artefact reachable from the HF search API (models and datasets), licence read from the artefact's own field, plus a generation test on the strongest candidate.
- Said: `oddadmix/tiny-voca-neural-levantine-code-switching` declares `apache-2.0`, ships a `LICENSE` file in the repo, and is a 5.73M-parameter CPU model with two voices (`lv_female`, `lv_male`) covering a Syrian/Lebanese/Jordanian/Palestinian mix with English and French code-switching. It is trained from scratch on 73 h of synthetic speech from two synthetic voices, so no real person's voice is involved. Three Levantine sentences generated here scored 0.0%, 11.5% and 4.6% CER (male) and 1.8%, 13.5% and 6.2% (female) with `faster-whisper small` int8, i.e. intelligible.
- Changes: the Levantine row in `docs/model-sweep.md` no longer says "nothing shippable". The gap is closed with a model rather than with voice cloning, which also removes the reference-clip provenance problem. README gained a Levantine note and the measured Egyptian table gained the sibling checkpoints.
- Sources: https://huggingface.co/api/models/oddadmix/tiny-voca-neural-levantine-code-switching , https://huggingface.co/oddadmix/tiny-voca-neural-levantine-code-switching

## 2026-12-21, The free baseline beats the open CPU model on Egyptian

- Checked: the 12 Egyptian lines of the fixed test set, run through the harness on `oddadmix/tiny-voca-neural-egyptian-code-switching` (both voices) and through Microsoft Edge TTS `ar-EG` (both voices), scored in one `faster-whisper small` int8 pass on CPU.
- Said: Edge `ar-EG-ShakirNeural` 6.4% CER / 22.8% WER, Edge `ar-EG-SalmaNeural` 8.3% / 24.0%, tiny-voca Egyptian 11.7% (female) and 11.9% (male) CER. The free Microsoft baseline is more intelligible than the open Apache-2.0 CPU model. It is not a shippable voice: the audio comes from a Microsoft service.
- Changes: the README results section now says plainly that the open CPU model does not beat the free baseline on Egyptian. That is the honest state; a shippable voice has to come from a GPU model (KemeTone, the MIT Chatterbox fine-tunes) and those are not measured yet.
- Source: harness run in this repository, `faster-whisper small` int8 on CPU, 12 clips per engine

## 2026-12-21, No verified human Levantine clip exists to clone from

- Checked: Levantine and Syrian speech datasets for a reference clip whose licence permits cloning into a paid deliverable: `Overtech/syrian-arabic-speech-dataset` (SYRA), `oddadmix/arabic-audio-collection-syrian-podcast`, `mohammedaly22/lahgtna-levantine-tts`, `SpeechDataAI/levantine-arabic-conversational-speech`, `auros-ai/levantine-arabic-sample`, `usermma/syrian-homs-dialect`, plus the Common Voice locale list.
- Said: SYRA ships a custom "SYRA Research Dataset License" (research only); the Syrian podcast collection declares `other` with no terms text; `lahgtna-levantine-tts` is CC-BY-4.0 but its audio is synthetic, generated by a model whose own weights declare no licence, so the chain does not hold; SpeechDataAI sells a commercial licence; `auros-ai` is an evaluation-only sample; `usermma` is a text glossary, not audio. Common Voice's own locale list has Arabic as a single locale, not per-dialect, so it cannot supply a guaranteed Levantine speaker.
- Changes: the cloning route is not used for Levantine. The model route above closes the gap instead. Recorded here so nobody re-runs this search assuming a clip exists.
- Sources: https://huggingface.co/datasets/Overtech/syrian-arabic-speech-dataset , https://huggingface.co/datasets/mohammedaly22/lahgtna-levantine-tts , https://huggingface.co/datasets/auros-ai/levantine-arabic-sample

---

## 2026-12-21, Habibi read per checkpoint, NileTTS is synthetic, Saidi and Rural added

- Checked: the Habibi card and API field, discussion #1 and the F5-TTS field; the NileTTS card's Data Collection Pipeline section; Hugging Face model and dataset searches for saidi, saeedi, sa'idi, fallahi, fellahi, upper-egypt and rural-egypt; the `MrEzzat/saidi-dialect-speech` card; the KemeTone base chain.
- Said: the Habibi card declares Apache-2.0 for ALG, EGY, IRQ, MAR and MSA and CC-BY-NC-SA-4.0 for the unified, SAU and UAE checkpoints, the code is MIT, the author confirms in discussion #1 that the specialised checkpoints permit commercial use, and the repo metadata field is a blanket default with no licence file inside any checkpoint folder. NileTTS audio is generated with NotebookLM from Gemini and Claude content and transcribed with Whisper Large, so its `apache-2.0` tag is the uploader's claim over a Google product's output, not a grant from the rights holder of that audio. No Saidi or fallahi speech model exists; one Saidi dataset exists, 5.06 h of a TV series under a research permission; Avenzoar sells Sa'idi studio recordings with synthetic-voice consent.
- Changes: Habibi recorded as declared Apache-2.0 for EGY and MSA, gated on written confirmation and on the EGY data chain (MASC-EGY, MGB-3), with the F5-TTS base noted. NileTTS moved out of the usable list in `survey.md`, `licence-review.md`, `finetune.md`, `kemetone-plan.md`, `model-sweep.md`, `results/README.md`, the README and notebooks 01, 02, 05 and 07. Saidi and Rural rows added to `dialect-coverage.md`. The clean Egyptian route recorded as KemeTone's Apache chain plus licensed recordings.
- Sources: https://huggingface.co/api/models/SWivid/Habibi-TTS , https://huggingface.co/SWivid/Habibi-TTS/raw/main/README.md , https://huggingface.co/SWivid/Habibi-TTS/discussions/1 , https://huggingface.co/api/models/SWivid/F5-TTS , https://huggingface.co/datasets/KickItLikeShika/NileTTS-dataset/raw/main/README.md , https://huggingface.co/datasets/MrEzzat/saidi-dialect-speech , https://avenzoar.ai/en/datasets/speech/egyptian-arabic-tts-voice-data/ , https://huggingface.co/api/models/Rabe3/kemetone , https://huggingface.co/api/models/hexgrad/Kokoro-82M

---

## 2026-12-21, Habibi licence corrected across the whole repository

- Checked: every file in the repo for Habibi plus apache/licence/commercial, including notebook markdown cells and generator scripts.
- Said: three stale claims survived the earlier correction. Notebook 01 called the Habibi-EGY checkpoint Apache-2.0 in its header and its download cell; docs/benchmark.md and docs/voice-cloning.md described the Habibi dataset licence in a way that could be read as the weights licence.
- Changes: notebook 01 header and section title now state CC-BY-NC-SA-4.0 and that nothing it produces may be sold; the dataset claims are marked dataset-only; the earlier "commercial path" wording is superseded by the sweep entry, which puts the commercial path on the MIT and Apache models. Generator scripts patched too, so regenerating cannot reintroduce the claim.
- Source: repository grep, same commit

---

## 2026-12-21, Systematic sweep replaces the keyword search

- Checked: 30+ artefacts queried individually at the HF API (Arabic-first per dialect, multilingual with Arabic, and non-weight baselines).
- Said: the commercially usable Arabic-dialect set is KemeTone (Apache, EGY), Nabra (Apache, MSA), NAMAA-Saudi-TTS v1 (MIT), oddadmix/chatterbox-egyptian-v0 (MIT), oddadmix/lahgtna-chatterbox-v1 (MIT), ehabnegm/lahgtna-omnivoice-egyptian (Apache), AliAbdallah/egyptian-arabic-tts-chatterbox (Apache), oddadmix/tiny-voca-neural-egyptian-code-switching (Apache, CPU). Non-commercial: every Habibi checkpoint (field cc-by-nc-sa-4.0), Replica-Harf-EG/SA/SY (custom non-commercial, 481k downloads on EG alone), NAMAA-Saudi-TTS-V2 (NC), XTTS-v2, MMS. No licence at all: gijl/level-tts-ar, k2-fsa/OmniVoice, lahgtna-omnivoice-v2.
- Changes: docs/model-sweep.md is the new table with per-dialect picks and an explicit "could not verify" section.
- Sources: https://huggingface.co/api/models/tokenaii/Replica-Harf-EG , https://huggingface.co/api/models/NAMAA-Space/NAMAA-Saudi-TTS , https://huggingface.co/api/models/oddadmix/chatterbox-egyptian-v0

## 2026-12-21, Habibi fine-tune made Egyptian CER worse

- Checked: the Colab run of notebook 01 on four Egyptian lines, scored by faster-whisper.
- Said: base Habibi-EGY CER 5.6%, fine-tuned 8.8% on the same lines and the same reference voice. The fine-tune degraded intelligibility.
- Changes: recorded as the honest result; the research demo's README will say the fine-tune did not help, and the commercial path moves to KemeTone and to permissive cloning rather than more Habibi training.
- Source: notebook 01 output (Colab run, 21 Dec)

## 2026-12-21, A sellable Egyptian voice may not need training at all

- Checked: which permissive engines can clone, and what audio is licensed to clone from.
- Said: Chatterbox V3 is MIT and clones from a reference clip; NileTTS audio is Apache-2.0, so a NileTTS speaker is the strongest licensed reference available without recording a donor. That produces Egyptian speech whose whole chain (weights + reference audio + test text) is licensed for commercial use, with no training run.
- Changes: notebook 07 runs KemeTone and Chatterbox-with-NileTTS-reference on the same 12 Egyptian lines, scores both with the benchmark ASR, and prints the licence chain for each. It is the fallback if the KemeTone fine-tune does not land by morning.
- Source: https://huggingface.co/ResembleAI/chatterbox , https://huggingface.co/datasets/KickItLikeShika/NileTTS-dataset

## 2026-12-21, KemeTone fine-tune notebook written, with assertions at every swap

- Checked: kokoro-deutsch and tts-finetune-recipes structure, KemeTone config.json vocab, example.py inference signature.
- Said: training needs (a) kemetone.pth converted to a net-keyed dict with the module. prefix stripped, (b) KemeTone 178-symbol config.json, (c) phonemes from EgyptianG2P rather than misaki.
- Changes: notebooks/05_kemetone_finetune_colab.ipynb asserts parameter count and decoder keys on the converted checkpoint, asserts every G2P symbol exists in the vocab on 50 clips, runs a one-epoch stage-1 dry run before the bounded full run, then scores 12 Egyptian lines. notebooks/06_habibi_12lines_colab.ipynb gives the Habibi fine-tune the same 12-line scoring. Neither has been executed on a GPU.
- Source: local notebooks 05 and 06

## 2026-12-20, No Egyptian diacritiser exists, and accuracy cannot be measured

- Checked: CAMeL Tools repo licence, CATT, Shakkelha; NileTTS metadata for gold diacritics.
- Said: CAMeL Tools MIT, CATT Apache-2.0, Shakkelha MIT, all MSA-trained; NileTTS transcripts are undiacritised with no gold diacritic layer, so diacritisation accuracy on this corpus cannot be scored.
- Changes: step 3 in docs/kemetone-plan.md rewritten; new docs/diacritisation.md records that the only defensible test is end-to-end CER with and without diacritisation, plus the unverified diacritiser training-corpus licence.
- Sources: https://github.com/CAMeL-Lab/camel_tools , https://github.com/abjadai/catt

## 2026-12-20, Kokoro fine-tuning route confirmed (step 2)

- Checked: Jeevav62/tts-finetune-recipes kokoro recipe, semidark/kokoro-deutsch, yl4579/StyleTTS2, hexgrad/kokoro.
- Said: hexgrad/kokoro is inference-only; training uses the StyleTTS2 fork semidark/kokoro-deutsch (Apache-2.0) with train_first.py / train_second.py; recipe needs Python 3.12, torch 2.8, 12 GB VRAM minimum, and a converted base checkpoint (module. prefix stripped into a net key, loaded with strict=False). Vocab comes from config.json; G2P is misaki (English).
- Changes: for KemeTone the route is that fork plus two swaps (KemeTone's 178-symbol vocab/config, and the Egyptian G2P instead of misaki). Step 2 marked done in docs/kemetone-plan.md; remaining risk is that no published Arabic fine-tune uses this fork.
- Sources: https://github.com/Jeevav62/tts-finetune-recipes/tree/main/kokoro-recipe , https://github.com/semidark/kokoro-deutsch

## 2026-12-20, KemeTone added to the harness; its fine-tune route is Kokoro, not F5-TTS

- Checked: KemeTone `example.py` and quick start.
- Said: inference is KModel(repo_id, config, model) + EgyptianG2P()(text) + model(ipa, voice[len(ipa)-1]) at 24 kHz; install needs the repo requirements.txt plus system espeak-ng.
- Changes: KemeToneEngine added to src/ttsbench/engines.py (Apache-2.0, commercial flag true); notebook 04 evaluates the untouched model on the 12 EGY lines; docs/kemetone-plan.md sets out the commercial fine-tune with the diacritiser and the Kokoro training route as the two risky steps.
- Source: https://huggingface.co/Rabe3/kemetone/raw/main/example.py

## 2026-12-20, KemeTone is a real Apache-2.0 Egyptian Cairene model

- Checked: HF API and README for `Rabe3/kemetone`; the base `oddadmix/Nabra-82M-v0.1`; the grandparent `hexgrad/Kokoro-82M`.
- Said: licence field `apache-2.0` on both KemeTone and Nabra; 81.8M params, 24 kHz, single female Cairene voice, StyleTTS2/Kokoro architecture, CPU-capable, ships its own Egyptian G2P (required, the weights were trained on its phonemes), 510-token context, diacritised input strongly preferred. Card: "This voice is modelled on a real person" with no consent statement.
- Changes: added to the survey and the licence review as the first commercially usable Egyptian base; the voice-rights caveat recorded separately from the weights licence.
- Source: https://huggingface.co/Rabe3/kemetone

## 2026-12-20, SILMA has one TTS artefact, not a small and a large

- Checked: `https://huggingface.co/api/models?author=silma-ai`, SILMA TTS card.
- Said: only `silma-ai/silma-tts` (150M, `apache-2.0`); the leaderboard's "v1 Small" and "v1 Large" are variants of that one release. Card supports cloning from under 8 s and requires documented consent.
- Changes: no separate "small" artefact to licence-check.
- Source: https://huggingface.co/silma-ai/silma-tts

## 2026-12-20, Arabic-Speech-Handbook is an index, not a licence authority

- Checked: `h9-tec/Arabic-Speech-Handbook` README (447 lines).
- Said: dataset tables with access/licence columns, a licensing chapter, SADA/Mixat propagation explained; also repeats Habibi's Apache-2.0 claim for ALG/EGY/IRQ/MAR/MSA, which the artefact field contradicts. Lists Common Voice (CC0), FLEURS (CC-BY) as the safe commercial data; MGB-3 and ArzEn as research; MAdel121/arabic-egy-cleaned ~72 h Egyptian ASR.
- Changes: used as a source of leads only; every licence still checked on the artefact.
- Source: https://github.com/h9-tec/Arabic-Speech-Handbook

## 2026-12-20, NAMAA-Egyptian-TTS does not exist where the handbook says

- Checked: HF model search for `namaa`, `egyptian`, `egyptian tts`.
- Said: no NAMAA-Egyptian-TTS artefact; the only Egyptian TTS model returned besides KemeTone is `Trelis/egyptian-arabic-tts-research` with no licence field.
- Changes: not cited anywhere in the docs; logged as unverified.
- Source: https://huggingface.co/api/models?search=egyptian

## 2026-12-20, No saved post contains a voice with consent to clone

- Checked: the leads he flagged from his saved LinkedIn posts, and the model cards behind them.
- Said: KemeTone's voice is "modelled on a real person"; no post states a speaker consented to being cloned.
- Changes: the project never clones a stranger's voice; the reference stays a licensed corpus speaker or his own recording with permission.
- Source: https://huggingface.co/Rabe3/kemetone

## 2026-12-20, Habibi's artefact licence is CC-BY-NC-SA-4.0, not Apache-2.0

- Checked: HF API for `SWivid/Habibi-TTS`, the repo's file list, and its README.
- Said: `cardData.license = cc-by-nc-sa-4.0`; no per-checkpoint LICENSE file exists anywhere in the repo; the README says "the rest specialized models (ALG, EGY, IRQ, MAR, MSA) are released under Apache 2.0 license".
- Changes: every Habibi checkpoint is treated as non-commercial; the fine-tuned weights are CC-BY-NC-SA-4.0; the survey, licence review, README and finetune doc corrected.
- Source: https://huggingface.co/api/models/SWivid/Habibi-TTS

## 2026-12-20, KaniTTS Arabic declares `other`, its card says Apache 2.0

- Checked: HF API for `nineninesix/kani-tts-400m-ar`; repo file list (no LICENSE file); the GitHub code repo `nineninesix-ai/kani-tts` does ship an Apache-2.0 LICENSE.
- Said: weights licence field `other`; card body "License: Apache 2.0"; no licence file on the weights repo.
- Changes: commercial use unconfirmed until the publisher states it on the weights artefact.
- Source: https://huggingface.co/api/models/nineninesix/kani-tts-400m-ar

## 2026-12-20, VoxCPM2 Arabic adapters: permissive field, non-commercial reality

- Checked: HF API for `VoxCPM-Kernel/VoxCPM2-Arabic-Dialects` (gated: manual), the wrapper `kadirnar/voxcpm2-arabic-dialects-turbo`, and the training set card.
- Said: field `apache-2.0`; wrapper states "Non-commercial license: commercial use needs the author's permission"; training set is CC BY-NC-SA 4.0 and gated.
- Changes: adapters treated as non-commercial; the 17-dialect text is not usable without accepting the gate.
- Source: https://github.com/kadirnar/voxcpm2-arabic-dialects-turbo

## 2026-12-20, Licence fields that check out

- Checked: HF API for SILMA, Chatterbox, MOSS-TTS v1.5, VoxCPM2 base, XTTS-v2, MMS-TTS-ara, Arabic-F5-TTS-v2, Audar, Lahgtna.
- Said: `silma-ai/silma-tts` apache-2.0; `ResembleAI/chatterbox` mit; `OpenMOSS-Team/MOSS-TTS-v1.5` apache-2.0; `openbmb/VoxCPM2` apache-2.0; `coqui/XTTS-v2` other (CPML, non-commercial); `facebook/mms-tts-ara` cc-by-nc-4.0; `IbrahimSalah/Arabic-F5-TTS-v2` fair-noncommercial-research-license; `audarai/Audar-TTS-V1-Flash` other (AudarAI Open v1.0, commercial claimed, 371-line licence); `oddadmix/lahgtna-omnivoice-v2` none.
- Changes: verdict table in `docs/licence-review.md`.
- Sources: https://huggingface.co/api/models/silma-ai/silma-tts , https://huggingface.co/api/models/ResembleAI/chatterbox , https://huggingface.co/api/models/OpenMOSS-Team/MOSS-TTS-v1.5 , https://huggingface.co/api/models/coqui/XTTS-v2 , https://huggingface.co/api/models/facebook/mms-tts-ara , https://huggingface.co/api/models/IbrahimSalah/Arabic-F5-TTS-v2 , https://huggingface.co/api/models/audarai/Audar-TTS-V1-Flash

## 2026-12-20, Habibi benchmark dataset: Apache-2.0 except SAU (dataset, not weights)

- Checked: dataset card and file tree of `SWivid/Habibi`, plus the datasets-server `splits` endpoint.
- Said: 7 configs (MSA, EGY, SAU, UAE, ALG, IRQ, MAR), split `test`, 2.78 GB total; card: "Most subsets are licensed under Apache 2.0, except for SAU sourced from the CC-BY-NC-SA-4.0 SADA".
- Changes: test set keeps 84 lines with a per-line licence field; SAU rows are NC-SA. This is the **dataset** licence; the Habibi **weights** declare cc-by-nc-sa-4.0 for every checkpoint, so the two must never be conflated.
- Source: https://huggingface.co/datasets/SWivid/Habibi

## 2026-12-20, Habibi's ALG subset contains Levantine material

- Checked: sampled ALG lines from the dataset.
- Said: several lines are from a Syrian TV interview ("إتفضلوا على الشام… في سوريا الحبيبة"), labelled ALG by the source corpus.
- Changes: stated as a caveat in `docs/benchmark.md`; dialect labels are the source corpus's, not per-line verified.
- Source: https://huggingface.co/datasets/SWivid/Habibi (config ALG)

## 2026-12-20, VoxCPM2 Arabic 17-dialect set is gated

- Checked: HF API for `VoxCPM-Kernel/VoxCPM2-Arabic-Train-v2`; `stats.json` fetch.
- Said: gated (manual approval); 135.3 h, 47,574 segments, 17 dialects, CC BY-NC-SA 4.0.
- Changes: cannot be used as test text without his HF account accepting the gate, and even then it is non-commercial. Test set stays at 7 varieties.
- Source: https://huggingface.co/datasets/VoxCPM-Kernel/VoxCPM2-Arabic-Train-v2

## 2026-12-20, Lahgtna v2 has no licence

- Checked: HF API and card for `oddadmix/dialectal-arabic-lahgtna-v2`.
- Said: 611K utterances, 3,000+ h, 13 dialects, dialectal transcripts; `license` field absent.
- Changes: cannot be used for training or redistribution. Excluded from the data plan.
- Source: https://huggingface.co/datasets/oddadmix/dialectal-arabic-lahgtna-v2

## 2026-12-20, NileTTS is the only clean Egyptian TTS corpus

- Checked: `KickItLikeShika/NileTTS-dataset` metadata and card; compared with Dahab, Rabe3, masri 100h.
- Said: NileTTS 38.1 h, 8,571 train clips, columns `audio_file|text|speaker_name`, **2 speakers**, Apache-2.0. Dahab 134.7 h has no licence; Rabe3 ~334 h is mixed with CC-BY-NC masri rows; masri 100h is CC-BY-NC-4.0.
- Changes: NileTTS chosen for the fine-tune; the two-speaker limitation documented.
- Source: https://huggingface.co/datasets/KickItLikeShika/NileTTS-dataset

## 2026-12-20, F5-TTS finetune paths and checkpoint handling

- Checked: F5-TTS source (`finetune_cli.py`, `trainer.py`, `model/dataset.py`, `infer/utils_infer.py`).
- Said: custom datasets load from `data/<dataset_name>_<tokenizer>`; checkpoints go to `ckpts/<dataset_name>`; a `.safetensors` pretrained file is wrapped as `ema_model_state_dict` on load; `use_ema=False` loads the online weights; `epochs` × batches drives total updates, so a wall-clock cap is the practical control.
- Changes: notebook uses `--tokenizer custom --tokenizer_path <EGY vocab>`, `--dataset_name nile_egy` → `data/nile_egy_custom`, 500-update checkpoints, 100-minute cap.
- Source: https://github.com/SWivid/F5-TTS/blob/main/src/f5_tts/train/finetune_cli.py

## 2026-12-20, Habibi's own finetune recipe

- Checked: `SWivid/Habibi-TTS` issue #2 (author reply).
- Said: use the F5-TTS training framework, "char" tokenizer for Arabic, learning rate 7.5e-5, replace vocab with the pretrained one, place the checkpoint under `ckpts/<model>_<mel>_<tokenizer>_<dataset>`.
- Changes: recipe in `docs/finetune.md` and the notebook's settings.
- Source: https://github.com/SWivid/Habibi-TTS/issues/2

## 2026-12-20, Arabic TTS Arena pools dialects and its own team said so

- Checked: Benchmark Almanac leaderboard page and the Navid AI integrity post.
- Said: 31 models, 8,793 blind votes, per-dialect Elo; August 2026 post: an overall Elo across dialects hid real differences, one model looked unbeatable because most prompts were Gulf.
- Changes: this benchmark reports per dialect only, never pooled.
- Sources: https://www.benchmarkalmanac.com/benchmarks/arabic-tts-arena/ , https://huggingface.co/blog/Navid-AI/arena-integrity

## 2026-12-20, datasets-server gives one Habibi clip without the 2.78 GB download

- Checked: `datasets-server/rows` for `SWivid/Habibi` config EGY.
- Said: each row carries a signed `audio.src` URL plus text, duration, speaker id.
- Changes: the notebook pulls a single held-out reference clip this way instead of downloading the dataset.
- Source: https://datasets-server.huggingface.co/rows?dataset=SWivid%2FHabibi&config=EGY&split=test&offset=0&length=1

## 2026-12-20, Pushing from the sandbox: repo deploy key, push by URL

- Checked: workspace git configuration and SSH reachability to github.com.
- Said: the workspace git remote is managed and cannot be changed; `ssh -T git@github.com` reaches GitHub; a write-enabled deploy key added to the repo lets `git push <ssh-url> main:main` work.
- Changes: deploy key installed on `arabic-multidialect-tts` only; pushes done by URL.
- Source: repo Settings → Deploy keys
