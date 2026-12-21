# Voice cloning: what is being tested

Zero-shot voice cloning means the model copies a voice from a short reference clip without training on it. Every zero-shot engine in this repository claims it. This test checks three things on the same reference:

1. **Does the voice come through?** Speaker-embedding cosine similarity between the reference clip and each generated clip (Resemblyzer, CPU).
2. **Is the speech still intelligible?** CER against the test line, same scorer as the benchmark.
3. **Does the accent survive?** A listener check: does the cloned voice still sound Egyptian, or does the model drag it toward MSA?

## Reference voice

**Default (shipped):** a speaker from the Habibi benchmark dataset (Apache-2.0 for the Egyptian subset; the dataset is separate from the Habibi model weights, which the authors declare Apache-2.0 for EGY and CC-BY-NC-SA-4.0 for unified, SAU and UAE). Used so the repository is reproducible without anyone's personal recording.

**Personal recording:** supported by design. `src/ttsbench/cloning.py` takes `--ref-audio` and an optional `--ref-text`; if the transcript is missing, the recording is transcribed with Whisper and the transcript is written next to the audio for a human to check. Swapping the reference is one argument, and the samples regenerate from it.

Rules that apply to any personal recording:
- written permission from the speaker before the clip is used;
- the speaker is told the samples will be published;
- published samples carry a synthetic-voice label;
- if the speaker withdraws permission, the samples and the reference are removed from the repository.

## Why the reference voice is never a stranger

KemeTone, the best Egyptian open model found so far, ships one voice that its own card says is "modelled on a real person", with no consent statement attached. A public LinkedIn post is not a licence to copy a voice. Nothing in this project clones a voice whose speaker has not said yes in writing: the shipped reference is a corpus speaker under a stated licence, and a personal recording is used only with its owner's permission.

## What cloning does not prove

- A high similarity score does not mean the clone is usable: artefacts, wrong prosody and mispronounced dialect words all survive a cosine score.
- Similarity is measured with a model trained mostly on English speech; Arabic scores are comparable *within* this test, not across papers.
- Cloning a voice is a consent question, not a model question. The model licence never grants the right to copy a person's voice.

## Running it

```bash
python -m ttsbench.cloning --ref-audio refs/ref.wav --ref-text refs/ref.txt \
  --engines habibi_egy,chatterbox_v3,silma_v1 --limit 4 --out runs/cloning
```

or `notebooks/03_voice_cloning_colab.ipynb` on a Colab T4: upload the clip, run all, download the zip.
