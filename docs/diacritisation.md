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
