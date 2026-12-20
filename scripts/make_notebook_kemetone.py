#!/usr/bin/env python3
"""Generate notebook 04: evaluate the untouched KemeTone on the Egyptian lines."""
import json
import pathlib

REPO_URL = "https://github.com/elsayedelmandoh/arabic-multidialect-tts"


def md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": text.splitlines(keepends=True)}


def code(text):
    return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": text.splitlines(keepends=True)}


cells = [
    md(
        """# KemeTone: the untouched model on Egyptian lines

KemeTone (`Rabe3/kemetone`, **Apache-2.0**) is an 81.8M-parameter Egyptian Cairene model built on Kokoro, with one female voice. No training here: this measures what the model already does on the 12 Egyptian lines of the fixed test set, with the same ASR scorer as the benchmark.

Two things this run will show, and both are worth knowing before any fine-tune:
- KemeTone wants **diacritised** input. The test lines are undiacritised, so the phonemiser guesses short vowels with MSA patterns. That is a real limitation, not a bug in this harness.
- The model ships **one voice**. Speaker similarity to a reference is therefore not the point here; CER and a listen are.

Runtime: T4 GPU, `Runtime > Run all`, about 10 minutes."""
    ),
    md("## 1. Setup"),
    code(
        f'''!git clone --depth 1 {REPO_URL}.git /content/bench
%cd /content/bench
!apt-get -qq install -y espeak-ng > /dev/null
!pip -q install "kokoro>=0.9.2" soundfile faster-whisper huggingface_hub 2>&1 | tail -2
!python -c "import kokoro, torch; print('kokoro ok', torch.cuda.is_available())"'''
    ),
    md("## 2. Reference voice (unused by KemeTone, kept for the benchmark's other engines)"),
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
    md("## 3. Run KemeTone on the Egyptian lines"),
    code(
        '''import subprocess, sys

subprocess.run([sys.executable, "-m", "ttsbench.run", "--engine", "kemetone",
                "--testset", "data/testset.jsonl", "--out", "runs/kemetone",
                "--ref-audio", "refs/ref_egy.wav", "--ref-text", "refs/ref_egy.txt",
                "--varieties", "EGY"])'''
    ),
    md("## 4. Score it"),
    code(
        '''!python -m ttsbench.report --runs runs --out results --asr small
!cat results/results.md
import json
rows = [json.loads(l) for l in open("runs/kemetone/clips.jsonl", encoding="utf-8")]
print("clips:", len(rows), "| failures:", sum(1 for r in rows if r["error"]))
for r in rows[:3]:
    print(r["item_id"], "| audio s:", r["seconds_audio"], "| error:", (r["error"] or "none").splitlines()[-1][:120])'''
    ),
    md("## 5. Package and download"),
    code(
        '''import zipfile, os
from google.colab import files
zp = "/content/kemetone_eval.zip"
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    for root, _, names in os.walk("runs/kemetone"):
        for n in names:
            z.write(os.path.join(root, n), os.path.relpath(os.path.join(root, n), "runs/kemetone"))
    for root, _, names in os.walk("results"):
        for n in names:
            z.write(os.path.join(root, n), os.path.join("results", n))
print(round(os.path.getsize(zp) / 1e6, 2), "MB")
files.download(zp)'''
    ),
]

notebook = {
    "nbformat": 4,
    "nbformat_minor": 5,
    "metadata": {
        "colab": {"provenance": [], "gpuType": "T4"},
        "kernelspec": {"name": "python3", "display_name": "Python 3"},
        "language_info": {"name": "python"},
        "accelerator": "GPU",
    },
    "cells": cells,
}

out = pathlib.Path(__file__).resolve().parents[1] / "notebooks" / "04_kemetone_eval_colab.ipynb"
out.write_text(json.dumps(notebook, ensure_ascii=False, indent=1), encoding="utf-8")
print("wrote", out)
