#!/usr/bin/env python3
"""Generate notebooks 02 (benchmark) and 03 (voice cloning)."""
import json
import pathlib


def nb(cells, gpu="T4"):
    return {
        "nbformat": 4,
        "nbformat_minor": 5,
        "metadata": {
            "colab": {"provenance": [], "gpuType": gpu},
            "kernelspec": {"name": "python3", "display_name": "Python 3"},
            "language_info": {"name": "python"},
            "accelerator": "GPU",
        },
        "cells": cells,
    }


def md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": text.splitlines(keepends=True)}


def code(text):
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": text.splitlines(keepends=True),
    }


REPO_URL = "https://github.com/elsayedelmandoh/arabic-multidialect-tts"

# --------------------------------------------------------------------------- #
bench = [
    md(
        """# Multi-dialect Arabic TTS benchmark

Runs every engine over the fixed test set (84 lines, 7 varieties: MSA, EGY, SAU, UAE, ALG, IRQ, MAR) with one shared reference voice, then scores each clip with an ASR model and writes the results table.

**Before you run:** `Runtime > Change runtime type > T4 GPU`, then `Runtime > Run all`. Expect 60-120 minutes depending on how many engines finish. Results are appended after every clip, so a disconnect does not lose completed work.

Engines: Habibi EGY and MSA (Apache-2.0 declared by the authors; repo field CC-BY-NC-SA-4.0), Chatterbox V3 (MIT), SILMA v1 (Apache-2.0), XTTS-v2 (non-commercial, included for comparison only), MMS-TTS Arabic (non-commercial)."""
    ),
    md("## 1. Setup"),
    code(
        f'''!git clone --depth 1 {REPO_URL}.git /content/bench
%cd /content/bench
!pip -q install -e "git+https://github.com/SWivid/F5-TTS.git@main#egg=f5-tts" 2>&1 | tail -2
!pip -q install faster-whisper soundfile 2>&1 | tail -2
import torch; print(torch.__version__, torch.cuda.get_device_name(0) if torch.cuda.is_available() else "no GPU")'''
    ),
    md("## 2. Reference voice (held-out Egyptian speaker from the Habibi benchmark dataset, which is Apache-2.0 except the SAU rows)"),
    code(
        '''import json, urllib.request, pathlib

API = "https://datasets-server.huggingface.co/rows?dataset=SWivid%2FHabibi&config=EGY&split=test&offset=0&length=40"
payload = json.load(urllib.request.urlopen(API, timeout=60))
row = next(e["row"] for e in payload["rows"] if 6.0 <= float(e["row"]["duration"]) <= 11.0)
pathlib.Path("refs").mkdir(exist_ok=True)
urllib.request.urlretrieve(row["audio"][0]["src"], "refs/ref_egy.wav")
open("refs/ref_egy.txt", "w", encoding="utf-8").write(row["text"].strip())
print(row["text"].strip())'''
    ),
    md("## 3. Run the engines\nEach engine installs on its own; a failure is recorded and the next engine still runs."),
    code(
        '''import subprocess, sys

ENGINES = {
    "habibi_egy": [],
    "habibi_msa": [],
    "chatterbox_v3": ['pip -q install chatterbox-tts'],
    "silma_v1": ['pip -q install git+https://github.com/SILMA-AI/SILMA-TTS.git'],
    "xtts_v2": ['pip -q install coqui-tts'],
    "mms_tts_ara": ['pip -q install transformers accelerate'],
}

for name, installs in ENGINES.items():
    print(f"===== {name}", flush=True)
    for cmd in installs:
        subprocess.run(cmd, shell=True)
    subprocess.run(
        [sys.executable, "-m", "ttsbench.run", "--engine", name,
         "--testset", "data/testset.jsonl", "--out", f"runs/{name}",
         "--ref-audio", "refs/ref_egy.wav", "--ref-text", "refs/ref_egy.txt"],
    )'''
    ),
    md("## 4. Score and build the table"),
    code(
        '''!python -m ttsbench.report --runs runs --out results --asr small
!cat results/results.md'''
    ),
    md("## 5. Package and download"),
    code(
        '''import zipfile, os
from google.colab import files
zp = "/content/benchmark_results.zip"
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    for root, _, names in os.walk("results"):
        for n in names:
            z.write(os.path.join(root, n))
    for root, _, names in os.walk("runs"):
        for n in names:
            if n.endswith(".jsonl"):
                z.write(os.path.join(root, n))
print(round(os.path.getsize(zp)/1e6, 1), "MB")
files.download(zp)'''
    ),
]

# --------------------------------------------------------------------------- #
clone = [
    md(
        """# Voice cloning check: one reference voice, several engines

Drop in a 30-60 second recording, run all, and every engine clones that voice on four Egyptian sentences. Speaker similarity is scored against the reference.

**Consent:** only use a recording you have the right to synthesise. The repository's default is a CC0/CC-BY corpus speaker; a personal recording needs the speaker's written permission and should be labelled as synthetic wherever it is published.

**Before you run:** `Runtime > Change runtime type > T4 GPU`, then `Runtime > Run all`."""
    ),
    md("## 1. Upload the reference voice\nRun this cell and pick the audio file (wav/mp3, 30-60 s, quiet room)."),
    code(
        '''from google.colab import files
import pathlib, shutil

uploaded = files.upload()
name = next(iter(uploaded))
pathlib.Path("refs").mkdir(exist_ok=True)
REF_AUDIO = f"refs/{name}"
shutil.move(name, REF_AUDIO)

# Optional: paste the exact transcript of the recording. Leave empty to transcribe it.
REF_TEXT = ""
print(REF_AUDIO, pathlib.Path(REF_AUDIO).stat().st_size / 1e6, "MB")'''
    ),
    md("## 2. Setup"),
    code(
        f'''!git clone --depth 1 {REPO_URL}.git /content/bench
%cd /content/bench
!mkdir -p refs && cp /content/{{REF_AUDIO}} refs/ref.wav 2>/dev/null || true
!pip -q install -e "git+https://github.com/SWivid/F5-TTS.git@main#egg=f5-tts" 2>&1 | tail -2
!pip -q install faster-whisper resemblyzer soundfile 2>&1 | tail -2'''
    ),
    md("## 3. Transcribe the reference (check the transcript before trusting it)"),
    code(
        '''import json, os, subprocess, sys
from faster_whisper import WhisperModel

ref = "refs/ref.wav"
if not os.path.exists(ref):
    ref = "/content/" + REF_AUDIO

model = WhisperModel("small", device="cuda", compute_type="float16")
segments, _ = model.transcribe(ref, language="ar", beam_size=5)
transcript = " ".join(s.text for s in segments).strip()
print("TRANSCRIPT:", transcript)
open("refs/ref.txt", "w", encoding="utf-8").write(transcript)'''
    ),
    md("## 4. Clone with each engine"),
    code(
        '''engines = ["habibi_egy", "chatterbox_v3", "silma_v1"]
for name, install in [("chatterbox_v3", "pip -q install chatterbox-tts"),
                      ("silma_v1", "pip -q install git+https://github.com/SILMA-AI/SILMA-TTS.git")]:
    if name in engines:
        subprocess.run(install, shell=True)

for name in engines:
    print(f"===== {name}", flush=True)
    subprocess.run([sys.executable, "-m", "ttsbench.cloning",
                    "--ref-audio", ref, "--ref-text", "refs/ref.txt",
                    "--engines", name, "--out", "runs/cloning", "--limit", "4"])'''
    ),
    md("## 5. Package and download"),
    code(
        '''import zipfile
from google.colab import files
zp = "/content/cloning_outputs.zip"
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    for root, _, names in os.walk("runs/cloning"):
        for n in names:
            z.write(os.path.join(root, n), os.path.relpath(os.path.join(root, n), "runs/cloning"))
print(round(os.path.getsize(zp)/1e6, 2), "MB")
files.download(zp)'''
    ),
]

base = pathlib.Path(__file__).resolve().parents[1] / "notebooks"
(base / "02_benchmark_colab.ipynb").write_text(json.dumps(nb(bench), ensure_ascii=False, indent=1), encoding="utf-8")
(base / "03_voice_cloning_colab.ipynb").write_text(json.dumps(nb(clone), ensure_ascii=False, indent=1), encoding="utf-8")
print("wrote notebooks 02 and 03")
