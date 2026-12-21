# Diacritisation for KemeTone: what is known, and what cannot be measured

KemeTone's weights were trained on phonemes produced by its own Egyptian G2P, and that G2P reads short vowels from diacritics. NileTTS transcripts are undiacritised. So a KemeTone fine-tune on NileTTS needs diacritised transcripts, which means running a diacritiser over 8,571 Egyptian sentences.

## Candidate tools, licence-checked

| Tool | Code licence | Notes |
|---|---|---|
| CAMeL Tools (`CAMeL-Lab/camel_tools`) | MIT | The MLE disambiguator (`disambig-mle-calima-msa-r13`) is what Nabra's card uses. MSA-trained. |
| CATT (`abjadai/catt`) | Apache-2.0 | Official CATT diacritisation models. MSA-trained. |
| Shakkelha (`AliOsm/shakkelha`) | MIT | Neural diacritisation, MSA-trained. |

All three are MSA models. None is Egyptian. That is the first honest limitation: an MSA diacritiser will place short vowels according to MSA morphology, and Egyptian verbs and pronouns do not always follow it.

The second limitation is the one that matters more for planning: **the model weights' licences are not the training corpora's licences.** These diacritisers are trained on corpora such as Tashkeela, whose own terms are not permissive in a way that has been verified here. Before any client delivery, the diacritiser's training data needs the same artefact-level check this project applies to TTS models. That check is not done.

## What cannot be measured, and what can

**Cannot be measured:** diacritisation accuracy on NileTTS. There are no gold diacritics for those transcripts, so there is nothing to score against. Any claim of "X% diacritisation accuracy on Egyptian" would be invented.

**Can be measured:** end-to-end. Synthesise the same Egyptian lines twice, once from raw text and once from diacritised text, and compare CER and a blind listen. That measures whether diacritisation helps this model on this data, which is the only question that matters for the product. It does not tell us the diacritiser is right, only that it helps.

## Practical plan

1. Diacritise the NileTTS training transcripts with CAMeL Tools (MIT code, the tool Nabra's card names).
2. Spot-check 50 sentences by hand: read the diacritised text aloud mentally against the audio. Anything obviously wrong is a data point about the diacritiser, not a fix.
3. Train on the diacritised set.
4. Evaluate against a run on raw text with the same settings; keep whichever scores better, and say which was used.

Step 4 is the only defensible comparison, and it costs one extra Colab run.

## What a diacritising front end looks like inside a shipping engine

One engine in the pack does not leave diacritisation to the caller. `oddadmix/tiny-voca-neural-levantine-code-switching` documents its front end: Levantine runs are vowelled by CATT (`abjadai/catt`, Apache-2.0, ONNX), then Arabic pronunciation rules with a Levantine layer on top, and its input section accepts Arabic "with or without vowel marks". It never sees undiacritised text, and it scored **0.0657** mean CER over the six Levantine business beats, against the Emirati piper's **0.2705** on the same six beats with the same harness, a build whose tashkeel hook is empty.

## The controlled test: same voice, same lines, only the vowelling changed

So the Emirati build was run again over the same six beats with the text vowelled first by `catt-tashkeel` 1.0.2 (Apache-2.0, ONNX Runtime, offline, no key, about 86 MB of models in the run environment). Same voice, same model, same harness, same ASR.

| Line | As written | Vowelled first | Better? |
|---|---|---|---|
| EMI-B01 | .5122 | .2439 | yes, halved |
| EMI-B02 | .2553 | .1277 | yes |
| EMI-B03 | .2727 | .4091 | **no** |
| EMI-B04 | .2222 | .1111 | yes |
| EMI-B05 | .0938 | .0312 | yes |
| EMI-B06 | .2667 | .0667 | yes |
| **Mean** | **.2705** | **.1649** | a 39% cut |

Five of six lines improved and the mean fell by 39%, so vowelling helps piper a great deal on this set.

The vowelled text of all six lines is stored beside the plain text in `data/testset_emirati_business.jsonl`, so the run re-runs from the repository rather than from a tool call nobody kept. Read the stored text and two of the six lines are already wrong: line 1's هلا والله comes back as هَلّا وَاَللّهِ, split into two words, and line 3's دوم comes back as دُومُ with a nominative ending. That is the line 3 regression visible in the input rather than inferred from the score.

**The flaw is in the tool, not in the idea.** `catt-tashkeel` is trained on MSA and classical Arabic (Tashkeela plus pseudo-labelled samples, per the CATT paper), so vowelling Gulf text with it is a cross-dialect step. It imposes MSA case endings, and its own output shows them: عَرْضٌ خَاصٌّ for عرض خاص, بِوَاحِدٍ for بواحد, مَشْكُورٌ for مشكور. A dialect speaker does not pronounce those endings, so part of the gain is being given back, and line 3 is where it shows: it is the longest sentence and the one where an inserted ending changes the reading most.

What the number therefore means: .1649 is a floor for this approach on Gulf text, not what a dialect-appropriate voweller would reach. **A Gulf-specific voweller is the obvious next step**, and the same before-and-after belongs on every other dialect set so the effect is measured where the voweller matches the dialect.

**Why the diacritised file is not a pack file.** The CATT repository says it moved from CC-BY-NC to Apache-2.0, so the licence depends on which artefact and version you take; the pip package 1.0.2 declares the Apache classifier, and its training-corpus terms (Tashkeela) are not verified here. A pack whose point is a clean commercial chain does not need that dependency, so the pack's Emirati entry is the undiacritised run and this one stays in the repository as the controlled test. The finding is what travels to a client, as a method result.

## What this says about the plan above

Step 4, synthesise the same lines twice and compare, is no longer a proposal: it produced the only controlled diacritisation number in this project. Keep it for every dialect. And the result sharpens the tool question, because the voweller has to match the dialect or the case endings it inserts are paid for in the score. The record is in `findings.md`.
