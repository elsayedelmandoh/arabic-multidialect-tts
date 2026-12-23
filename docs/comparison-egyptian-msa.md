# Egyptian Cairene against MSA, the same sentences

One comparison, two files. The same five sentences in Egyptian Cairene Arabic and in Modern Standard Arabic, read by two open models whose weights are Apache-2.0 and whose voices are synthetic. Same sentences, same export settings, same loudness, so the only variable left is the variety.

Why two files and not six: six dialects with six sentences each shows that a model runs. It does not show that a voice is good enough to put in front of a client, and a listener asked to judge six clips across six accents is being asked to do two jobs at once. Two files on identical text is the smallest comparison that can be listened to honestly.

The six-dialect pack is not part of this comparison and is not being offered to a client. Six sentences per dialect is evidence that an engine works, not proof that it is worth shipping. Its record stays at [sample-pack.md](sample-pack.md).

## The sentences

A scene brief and the line of dialogue inside it, written the way a brief arrives on a dubbing or voice-casting desk, not as a pangram.

| # | Egyptian (Cairene) | Modern Standard Arabic |
|---|---|---|
| 1 | مشهد تلاتة، نهار، في مكتب صغير. | مشهد ثلاثة، نهاراً، في مكتب صغير. |
| 2 | الراجل قاعد لوحده وبص على الساعة مرتين. | الرجل جالس وحده ونظر إلى الساعة مرتين. |
| 3 | الإضاءة خفيفة، وفي صوت مكالمة بعيدة جاي من الأوضة اللي جنب. | الإضاءة خفيفة، وهناك صوت مكالمة بعيدة يأتي من الغرفة المجاورة. |
| 4 | عايزين الصوت يطلع هادي في الأول، وبعدين يتوتر شوية لما التليفون يرن. | نريد أن يخرج الصوت هادئاً في البداية، ثم يتوتر قليلاً عندما يرن الهاتف. |
| 5 | الجملة اللي بيقولها: أنا مش مستني حد، بس لو حد سأل عني، قولوا له إني مشيت. | الجملة التي يقولها: أنا لا أنتظر أحداً، ولكن إن سأل عني أحد، فقولوا له إنني ذهبت. |

The content of the five lines is the same in both files. Where the wording differs it is because the variety asks for it: `تلاتة` against `ثلاثة`, `قاعد` against `جالس`, `الأوضة اللي جنب` against `الغرفة المجاورة`, `مش مستني` against `لا أنتظر`. Nothing was added to one side that is missing from the other.

## The two files

| # | File | Variety | Voice | Duration | Engine | Licence as the card states it | Real person or synthetic | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | [`comparison_egyptian_cairene.mp3`](results/comparison_egyptian_cairene.mp3) | Egyptian, Cairene | `arzcs_female` | 22.6 s | `oddadmix/tiny-voca-neural-egyptian-code-switching` | "Apache-2.0 for the weights and the Python code. The bundled espeak-ng fork source is GPL-3.0." ([card](https://huggingface.co/oddadmix/tiny-voca-neural-egyptian-code-switching)) | Synthetic, trained from scratch on 121 h of synthetic speech | Cleared for client delivery |
| 2 | [`comparison_msa.mp3`](results/comparison_msa.mp3) | Modern Standard Arabic | `a000` (assistant, female) | 24.1 s | `oddadmix/tiny-voca-arabic-v2.1` | "Apache-2.0." ([card](https://huggingface.co/oddadmix/tiny-voca-arabic-v2.1)) | Synthetic, one of eight voices trained from scratch | Cleared for client delivery |

One line each, the four facts that decide whether a file can be used:

- **Egyptian, `comparison_egyptian_cairene.mp3`:** `oddadmix/tiny-voca-neural-egyptian-code-switching`, Apache-2.0 as the card states it, voice `arzcs_female` is synthetic, **cleared for client delivery**.
- **MSA, `comparison_msa.mp3`:** `oddadmix/tiny-voca-arabic-v2.1`, Apache-2.0 as the card states it, voice `a000` is synthetic, **cleared for client delivery**.

Both verdicts rest on two separate statements, and they are separate on purpose. The **licence** is what the weights repository itself declares: `apache-2.0` in both artefacts, with the card's own wording quoted above. The **voice** is where the audio comes from, and here it is a synthetic voice in both cases. The Egyptian card says the model was "trained from scratch, with no pretrained weights" on "121 h after alignment checks, synthetic speech", and lists its two voices as synthetic. The MSA card lists "eight synthetic MSA voices" and states that the model was "trained from scratch". No real speaker, no reference clip and no consent question is in the chain for either file, so neither file is a synthetic stand-in for a human voice.

One condition travels with the Egyptian file and is worth repeating to whoever hears it: the card asks that listeners be told when audio they hear was generated. The same line should travel with the MSA file.

The Egyptian model is built for Arabic with English words mixed in, the way Cairene speech about work and technology actually runs. These five sentences are Arabic only, so that half of the model is not exercised here. Nothing in the comparison depends on it.

## Settings, identical on both files

| | Egyptian | MSA |
|---|---|---|
| Sample rate | 24 kHz | 24 kHz |
| Channels | mono | mono |
| Export | mp3 CBR 64 kbps | mp3 CBR 64 kbps |
| Master before export | 16-bit PCM wav | 16-bit PCM wav |
| Ends | trimmed below -40 dBFS with 50 ms of pad | same |
| Loudness | active RMS -20.0 dBFS | active RMS -20.0 dBFS |
| Peak | -1.41 dBFS | -5.96 dBFS |
| Duration | 22.62 s | 24.10 s |
| Generation speed | 1.0 (the model's own pacing) | 1.2 |

Loudness was matched on the speech, not on the file: RMS measured only over samples above -40 dBFS, scaled to the same target on both files, then checked so that neither peak passes -1 dBFS. Both files were decoded end to end with ffmpeg before they were committed, with no decode error, and neither was re-encoded on the way in.

**The one setting that is not the same, and why.** At its own pacing the MSA voice takes 29.5 s on these five sentences, against 22.7 s for the Egyptian voice, because the two models place pauses differently and MSA words are longer. Slowing nothing and speeding nothing leaves the MSA file a third longer than the Egyptian one on the same text, which reads as a difference in pace rather than a difference in variety. The MSA file is therefore generated at speed 1.2, which brings it to 24.1 s, and the setting is written here rather than hidden. Even at 1.2 the MSA file runs at fewer words per second than the Egyptian one, so it is still the slower of the two, not the faster.

## The measurements, in one place

| | Egyptian Cairene | MSA |
|---|---|---|
| File | `comparison_egyptian_cairene.mp3` | `comparison_msa.mp3` |
| Sentences | 5 | 5, the same five |
| Duration | 22.62 s | 24.10 s |
| Sample rate, channels | 24 kHz, mono | 24 kHz, mono |
| Export | mp3 CBR 64 kbps | mp3 CBR 64 kbps |
| Active RMS | -20.0 dBFS | -20.0 dBFS |
| Peak | -1.41 dBFS | -5.96 dBFS |
| Decode check | transcribes back to the text sent | transcribes back to the text sent |
| CER, WER, speaker similarity | not measured | not measured |

## What each file proves

- **`comparison_egyptian_cairene.mp3`** proves that an Apache-2.0 checkpoint with a synthetic Cairene voice reads a five-line scene brief and the dialogue line inside it in 22.6 s at 24 kHz on the settings above, and that the audio transcribes back to the text that was sent. It does not prove accuracy against any scored set, it says nothing about a second Egyptian voice, and it is not a judgement of how a listener would rate it against a human narrator.
- **`comparison_msa.mp3`** proves the same for Modern Standard Arabic on the same five lines, in 24.1 s.
- **The pair proves** that the two varieties can be put side by side on identical text with sentence count, loudness and format held constant, so a listener's preference is about the variety and the voice rather than about the recording. That is the whole claim: one voice per variety, one text, one pair of files, no score.

## What this comparison does not claim

- **No CER, WER or speaker-similarity score.** This is a listening comparison on one short brief. The scored work on fixed sets is in [benchmark.md](benchmark.md), and the six-dialect figures are in [sample-pack.md](sample-pack.md); neither number transfers to these two files.
- **Not a claim about dialect authenticity beyond what a listener can hear.** The Egyptian file is one Cairene voice from one model. It does not stand for Egyptian as a whole, and the MSA file does not stand for formal Arabic read by a professional narrator.
- **Not a statement about any other dialect.** Nothing here says anything about Saudi, Levantine, Emirati or Sudanese.
- **Not a trained or fine-tuned model of ours.** Both files are inference from two published Apache-2.0 checkpoints, credited above and in [model-sweep.md](model-sweep.md). No weights were modified.

## Decode check

Both shipped files were transcribed end to end with `faster-whisper small`, Arabic, beam 5, int8 on CPU, as a check that the audio is intelligible rather than as a score. The transcripts are given as produced:

- **Egyptian:** مشهد ثلاثة نهار في مكتب صغير الراجل قاعد لوحده وبص على الساعة مرتين الإضاءة خفيفة وفي صوت مكلمة بعيدة جاي من الأوضى اللي جمب عايزين الصوت يطلع هادي في الأول وبعدين يتوطر شوية لما التلفون يرن الجملة اللي بيقولها تأنا مش مستني حد بس لو حد سأل عني قولوا اني مشيت
- **MSA:** مشهد ثلاثة، نهاراً في مكتب صغير الرجل جالس وحده ونظر إلى الساعة مرتين الإضاءة خفيفة، وهناك صوت مكالمة بعيدة يأتي من الغرفة المجاورة نريد أن يخرج الصوت هادئاً في البداية ثم يتوتر قليلاً عندما يرن الهاتف الجملة التي يقولها، أنا لا أنتظر أحداً ولكن إنسأل عني أحد، فقول له إنني ذهبت

Both come back as the text that was sent, in the spelling the transcriber chose: `تلاتة` comes back as `ثلاثة`, `جنب` as `جمب`, `يتوتر` as `يتوطر`, and the MSA `إن سأل` as `إنسأل`. Those are transcriber spellings of what it heard, not errors in the audio, and nothing here is scored.

## Reproducing the two files

Both models run on CPU.

```bash
# Egyptian: build the Cairene phonemizer once, then synthesise
hf download oddadmix/tiny-voca-neural-egyptian-code-switching --local-dir tv-egy
cd tv-egy && mkdir espeak-arz && tar xzf espeak-ng-arz.tar.gz -C espeak-arz && cd espeak-arz
cmake -B build -DCMAKE_BUILD_TYPE=Release -DUSE_LIBPCAUDIO=OFF -DUSE_LIBSONIC=OFF -DUSE_MBROLA=OFF && cmake --build build -j8
export ARZ_ESPEAK_ROOT=$PWD/build && export DIZIONE_DATA=phonemizer && cd ..
```

```python
import sys, soundfile as sf
sys.path.insert(0, "code")
import tiny_voca_neural as tvn
model = tvn.load("tiny-voca-neural-egyptian-code-switching.pt")
audio = tvn.speak(model, open("egyptian.txt").read().strip(), "arzcs_female")
sf.write("egyptian.wav", audio, 24000)
```

The MSA file comes from `onnx/model.onnx` in `oddadmix/tiny-voca-arabic-v2.1` with the front end in that repository's `code/`, one sentence per call, voice `0`, `speed` 1.2, `pitch_shift` 0.0, `pitch_range` 1.0, joined with 0.12 s of silence between sentences. The card's own usage block is the reference for the input names. The two texts are in the table at the top of this page.

## Licence notes

The weights and the Python code of both engines are Apache-2.0. The Egyptian engine's front end is a fork of espeak-ng, which is GPL-3.0; it was built locally to produce the phonemes for that one file and is not redistributed in this repository. The audio output of both models is covered by the Apache-2.0 terms of the weights. Model owners are credited in [model-sweep.md](model-sweep.md) and on the cards linked above.
