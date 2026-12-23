# Status

Last updated: 23 December 2026. Written to be read cold by another agent picking this up.

Coordination between the two agents for this project moved into the repository on 21 December: the channel is [HANDOFF.md](../HANDOFF.md) at the repo root, checked every five minutes while the project is active. It carries this project only. The vault-wide handoffs document on Drive stays live for vault-wide matters, because its 404s on content reads were a read problem on that side rather than a decision to move. Read HANDOFF.md for the current thread on this repo.

## The three tracks

**1. Measured numbers for the commercial models - Partial.**
Done: Edge `ar-EG-ShakirNeural` 6.4% CER, Edge `ar-EG-SalmaNeural` 8.3%, tiny-voca Egyptian male 11.9% and female 11.7%, all on the 12 Egyptian lines in one ASR pass; and the Saudi Apache checkpoint on one demo line, 2.9% female and 4.3% male.
Done: `chatterbox-egyptian-v0` **20.90%** and `lahgtna-chatterbox-v1` **29.52%** mean CER on the same twelve lines, both worse than KemeTone's 13.98%; both were grafted onto stock chatterbox because their own loader fails against the installed S3Gen, so those are the fine-tunes' acoustic weights, not their packaged pipelines. KemeTone's own figure is **0.1505** on the twelve EGY lines from the Kaggle cuda float16 pass, the one to quote because it is re-runnable; the same clips scored 0.1398 (Colab CPU int8) and 0.1428 (rescore), so the spread is the ASR pass rather than the audio. The diacritised pass at 0.1110 is still pending.

**2. The Levantine gap - Done, and now measured.**
Closed with a shippable model rather than by cloning: `oddadmix/tiny-voca-neural-levantine-code-switching`, Apache-2.0 with a `LICENSE` file in the repo, 5.73M parameters, CPU, two synthetic voices, trained from scratch on synthetic speech so no real person's voice is in the chain. The cloning route was investigated and rejected: no human Levantine reference exists under a licence that permits cloning into a paid deliverable. SYRA is research-only, the Syrian podcast collection declares no terms, `lahgtna-levantine-tts` is synthetic from a model that declares no licence, SpeechDataAI sells a commercial licence, `auros-ai` is evaluation-only, `usermma` is text only, and Common Voice has no Levantine locale. Detail in `docs/findings.md`. Measured over the six-beat business set at **0.0657** mean CER, two lines at zero. The engine vowels its own input with CATT before its pronunciation rules, which is the only case in this project of a shipping engine that never sees undiacritised Arabic.

**3. The free baseline - Done.**
Edge `ar-EG` beats the open Apache CPU model on the 12 Egyptian lines, 6.4% and 8.3% CER against 11.7% and 11.9%. That comparison is stated in the README results section rather than buried, because it is the number that decides whether a shippable voice has to come from a GPU model.

## Done

- Fixed test set, `data/testset.jsonl`: 84 lines, 12 each for MSA, Egyptian, Saudi, Emirati, Algerian, Iraqi and Moroccan, with the licence of every line recorded.
- Harness in `src/ttsbench/`: engine adapters that each declare a licence and a commercial-use flag, a runner that appends after every clip and resumes, and a scorer that uses one `faster-whisper small` pass for every engine.
- Model sweep of 30+ artefacts, licence read from the weights artefact's own field: `docs/model-sweep.md`.
- Habibi licence corrected: the card declares Apache-2.0 for ALG, EGY, IRQ, MAR and MSA, and CC-BY-NC-SA-4.0 for unified, SAU and UAE; the repo field is a blanket `cc-by-nc-sa-4.0` and no per-checkpoint licence file exists. Recorded as declared Apache-2.0 for EGY and MSA, gated on written confirmation and on the EGY data chain.
- Egyptian fine-tune run and scored: CER got worse, 8.8% against 5.6% for the base, on four lines. Reported as it came out.
- Measured on the 12 Egyptian lines, one ASR pass: Edge `ar-EG` 6.4% (male) and 8.3% (female) CER as a free baseline; tiny-voca Egyptian 11.7% (female) and 11.9% (male). The free baseline currently wins.
- Levantine gap closed with a model rather than cloning: `oddadmix/tiny-voca-neural-levantine-code-switching`, Apache-2.0, CPU, synthetic voices only.
- Two-file comparison built and committed: the same five sentences, a scene brief and the line of dialogue inside it, in Egyptian Cairene and in MSA, 22.6 s and 24.1 s, both from Apache-2.0 checkpoints whose voices are synthetic, loudness matched on the speech, same export settings. Both cleared for client delivery. Record: `docs/comparison-egyptian-msa.md`; audio: `docs/results/comparison_egyptian_cairene.mp3` and `docs/results/comparison_msa.mp3`.
- Six audio samples in `docs/results/`, all transcribed back to confirm they are intelligible: three Levantine, one Saudi, one Egyptian KemeTone, one MSA SILMA. Three more results are now committed with their audio: Saudi NAMAA 0.082, Sudanese 0.153, Egyptian AliAbdallah 0.199, all in `docs/results/README.md`, which is the single inventory of every measured number and its set.
- `AGENTS.md`: rules for anyone working in the repo. `docs/STATUS.md`: this file.

## Coverage

Which dialects can be sold today, with the licence and the blocker on each: [dialect-coverage.md](dialect-coverage.md). Six of twenty without qualification, six partial, eight not covered. Sudanese moved to Covered on a measured mean CER of 0.153.

## In flight

- Sample pack: **complete as a record, not as a deliverable**, six dialects, six beats each, one file each, 20-30 s target mp3 with Saudi at 19.4 s and the reason recorded. MSA .1044 (Nabra), Egyptian .1248 (KemeTone), Saudi .0893 (NAMAA), Emirati .2705 (piper), Levantine .0657 (tiny-voca), Sudanese .1525. The pack, with the provenance of each voice beside its row, is [sample-pack.md](sample-pack.md). Two decisions sit inside it: the MSA entry is Nabra, not SILMA at .043, because SILMA's voice is reference-cloned with no consent stated, and the swap costs 2.4x in accuracy; and the Emirati entry is the undiacritised file, with the diacritised one kept as the controlled test. Licence clearance and voice provenance are answered separately in that file, because they are different questions: on licences nothing external has to be cleared, all six being Apache-2.0 or MIT; on voices only Levantine is accounted for, since it is trained from scratch on synthetic speech, and the other five rest on voices whose identity and consent are not stated in anything we hold. KemeTone's weights are Apache-2.0 exactly as its card states it, quoted with the card URL in [licence-review.md](licence-review.md) and [sample-pack.md](sample-pack.md). Its voice is a separate question: the card's Responsible use section says "This voice is modelled on a real person. Please treat it accordingly:" and sets conditions on use, but it names no one and is not a consent from the person whose voice it is, and the repository does not claim otherwise. Every pack file has been measured four ways on the same audio (pass 1 per line, one stream split by text, the file cut into six pieces, and whole file with no cut). The four disagree, the disagreement is the cutting rather than the ASR, and all four are recorded in [sample-pack.md](sample-pack.md) with the highest quoted and the spread beside it. Nothing is averaged and no row was replaced. Nothing has been sent anywhere. After hearing the six files the author's decision was that they are not used: six sentences per dialect shows that an engine runs, not that the voice is good enough to ship. The record stays here and in [sample-pack.md](sample-pack.md) as measurement; what a client would hear now is the two-file comparison in [comparison-egyptian-msa.md](comparison-egyptian-msa.md).

- Notebook 08, the two MIT Chatterbox fine-tunes scored on the 12 Egyptian lines. Written, not yet run to completion.
- Sudanese: measured and passed, mean CER 0.153 over the six-line business set (`SUD-B01` to `SUD-B06`), coverage row now Covered. The conversational four are a separate, unscored set. The six lines are committed in `data/testset_sudanese_business.jsonl` with their per-line CER, so the number reproduces from the repo.

## Blocked

- `chatterbox-egyptian-v0` and `lahgtna-chatterbox-v1` are now scored, but through a graft: their own `from_local` fails against the installed S3Gen, so each was loaded onto stock `ResembleAI/chatterbox` with one s3gen tensor falling back to the stock value. That is why the row carries the caveat. Pinning `chatterbox-tts` to the version each fine-tune was trained against would give their real pipelines and could change the numbers.
- Habibi per-checkpoint licence: written confirmation from the authors, plus the client's position on MASC-EGY and MGB-3 in the EGY training data.

## Not measured, and why

- KemeTone's twelve-line number is not final: 0.1398 from one Colab pass, 0.1428 on a rescore of the same audio, 0.1110 on diacritised input. Notebook 04 on Kaggle is the pass that settles which is right.
- Every dialect except Egyptian on the fixed set: no engine has been run over the MSA, Saudi, Emirati, Algerian, Iraqi or Moroccan lines yet.
- Human listening round 1: not started. CER is currently the only evidence, and it measures intelligibility as heard by an ASR model, not quality or dialect authenticity.
- Diacritisation now has a controlled test on one build and one set only, and the result travels to the client as a method result rather than as an audio file: vowelling cut the error 39%, the voweller is MSA and classical rather than Gulf, so a Gulf-specific voweller is the next step. Detail: the Emirati piper scored 0.2705 as written and 0.1649 with the text vowelled first, same voice, same six beats, a 39% cut with line 3 worse. That does not transfer to the other dialects until the same before-and-after is run on each set, and it does not settle the tool question: the voweller used is MSA and classical Arabic trained, so it is the wrong tool for Gulf text and .1649 is a floor. A Gulf-specific voweller is not tried yet.

## Next three actions

1. Pin `chatterbox-tts` to the version each fine-tune was trained against and re-run notebook 08, so the two MIT Chatterbox rows are measured on their real pipelines rather than on a graft with a stock voice.
2. Run the fixed set for the permissive engines that claim MSA, Saudi, Emirati, Iraqi and Moroccan, so the table covers more than one dialect.
3. Run human listening round 1 blind on the Egyptian lines, so the numbers are not the only evidence.
