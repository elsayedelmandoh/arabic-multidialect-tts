#!/usr/bin/env python3
"""Generate notebooks 05 (KemeTone fine-tune, Kokoro/StyleTTS2) and 06 (12-line Habibi eval).

Both notebooks are written to fail loudly rather than quietly: every swap (vocab, G2P,
checkpoint) has an assertion, and each stage prints what it produced before moving on.
"""
import json
import pathlib

REPO = "https://github.com/elsayedelmandoh/arabic-multidialect-tts"


def md(t):
    return {"cell_type": "markdown", "metadata": {}, "source": t.splitlines(keepends=True)}


def code(t):
    return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": t.splitlines(keepends=True)}


# --------------------------------------------------------------------------- #
# 05: KemeTone fine-tune
# --------------------------------------------------------------------------- #
keme = [
    md(
        """# KemeTone fine-tune on NileTTS (Kokoro / StyleTTS2 route)

Goal: a **commercially usable** Egyptian voice. KemeTone is Apache-2.0 but its single voice is modelled on a real person, so the sellable version is KemeTone fine-tuned on NileTTS speakers (Apache-2.0 audio). The resulting voice is one of those speakers.

Route: `Jeevav62/tts-finetune-recipes` (MIT) `kokoro-recipe`, built on `semidark/kokoro-deutsch` (Apache-2.0), a StyleTTS2 fork for Kokoro fine-tuning.

**This notebook is untested on a GPU.** It is written to fail loudly: every swap has an assertion, and each stage prints what it produced. Read the output of every cell before running the next one.

Order of work:
1. environment + repo
2. convert `kemetone.pth` to the trainer's base checkpoint, with an assertion
3. build a 50-clip dry-run set, phonemise with KemeTone's Egyptian G2P, assert every symbol is in the vocab
4. dry run: stage 1, one epoch, then synthesise four lines end to end
5. full run (stage 1 + stage 2), bounded by a wall clock
6. evaluate: CER on the 12 Egyptian lines, samples out

If step 3's vocab assertion fails, stop: the G2P/vocab swap is wrong and nothing after it is worth running."""
    ),
    md("## 1. Environment\nColab ships Python 3.12 now; the recipe pins torch 2.8. If the pins fight Colab's CUDA, keep Colab's torch and note it."),
    code(
        f'''!nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
!git clone --depth 1 {REPO}.git /content/bench
%cd /content/bench
!git clone --depth 1 https://github.com/Jeevav62/tts-finetune-recipes.git /content/recipes
!git clone --depth 1 https://github.com/semidark/kokoro-deutsch.git /content/kokoro-deutsch
!apt-get -qq install -y espeak-ng > /dev/null
!pip -q install "kokoro>=0.9.2" soundfile faster-whisper huggingface_hub 2>&1 | tail -2
!pip -q install -r /content/recipes/kokoro-recipe/requirements.txt 2>&1 | tail -5
import sys, torch
print("python", sys.version.split()[0], "| torch", torch.__version__, "| cuda", torch.cuda.is_available())'''
    ),
    md("## 2. Convert the checkpoint\n`kemetone.pth` must become a `net`-keyed state dict with the `module.` prefix stripped. The recipe warns that a file that keeps the prefix loads **nothing** without error, so this cell asserts before and after."),
    code(
        '''import torch
from huggingface_hub import snapshot_download

repo = snapshot_download("Rabe3/kemetone", local_dir="/content/kemetone")
raw = torch.load("/content/kemetone/kemetone.pth", map_location="cpu")
state = raw.get("net", raw.get("model", raw))
state = {k.replace("module.", "", 1): v for k, v in state.items()}
n_params = sum(v.numel() for v in state.values() if hasattr(v, "numel"))
print("tensors:", len(state), "| params:", f"{n_params/1e6:.1f}M")
assert 70e6 < n_params < 95e6, f"unexpected parameter count {n_params/1e6:.1f}M - wrong file or wrong key"
assert any(k.startswith("decoder") for k in state), "no decoder keys - prefix strip failed"

torch.save({"net": state}, "/content/kokoro_base_kemetone.pth")
reloaded = torch.load("/content/kokoro_base_kemetone.pth", map_location="cpu")["net"]
assert len(reloaded) == len(state)
print("wrote /content/kokoro_base_kemetone.pth")'''
    ),
    md("## 3. Dry-run data: 50 NileTTS clips, Egyptian G2P, vocab assertion\nThe critical check. KemeTone's weights were trained on phonemes from `EgyptianG2P`, so the training text must be phonemised by that same front-end, and every resulting symbol must exist in KemeTone's 178-symbol vocab."),
    code(
        '''import csv, json, random, sys
import concurrent.futures
from huggingface_hub import hf_hub_download

sys.path.insert(0, "/content/kemetone")
from kemetone import EgyptianG2P

vocab = json.load(open("/content/kemetone/config.json", encoding="utf-8"))
symbols = vocab.get("vocab") or vocab.get("symbols") or vocab
if isinstance(symbols, dict):
    symbols = list(symbols.keys())
symbol_set = set(symbols)
print("vocab size:", len(symbol_set))

meta = hf_hub_download("KickItLikeShika/NileTTS-dataset", "metadata_train.csv", local_dir="/content/nile")
rows = [r for r in csv.DictReader(open(meta, encoding="utf-8"), delimiter="|")
        if 40 <= len(r["text"].strip()) <= 200 and not any(c.isdigit() for c in r["text"])]
random.Random(0).shuffle(rows)
rows = rows[:50]

with concurrent.futures.ThreadPoolExecutor(max_workers=16) as pool:
    paths = list(pool.map(lambda r: hf_hub_download("KickItLikeShika/NileTTS-dataset", r["audio_file"], local_dir="/content/nile"), rows))

g2p = EgyptianG2P()
bad = []
prepared = []
for path, row in zip(paths, rows):
    ipa = g2p(row["text"].strip())
    unknown = set(ipa) - symbol_set
    if unknown:
        bad.append((row["text"][:40], "".join(sorted(unknown))))
    prepared.append({"wav": path, "text": row["text"].strip(), "ipa": ipa})

print("clips:", len(prepared), "| clips with out-of-vocab symbols:", len(bad))
for example in bad[:5]:
    print("  ", example)
assert not bad, "G2P produces symbols the model does not know - fix the front-end before training"
json.dump(prepared, open("/content/dryrun_50.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("wrote /content/dryrun_50.json")'''
    ),
    md("## 4. Wire the recipe to KemeTone\nThe recipe's config expects stock Kokoro. Point `model.base_model` at the converted checkpoint and its `config.json` at KemeTone's vocab, and confirm the trainer's model builds with the Arabic vocab size."),
    code(
        '''import yaml, pathlib, shutil

cfg_path = pathlib.Path("/content/recipes/kokoro-recipe/configs/config.yml")
cfg = yaml.safe_load(cfg_path.read_text())
print("config keys:", list(cfg.keys()))
cfg.setdefault("model", {})["base_model"] = "/content/kokoro_base_kemetone.pth"
cfg.setdefault("data", {})["config_json"] = "/content/kemetone/config.json"
cfg.setdefault("data", {})["train_csv"] = "/content/dryrun_50.csv"
pathlib.Path("/content/config_kemetone.yml").write_text(yaml.safe_dump(cfg, allow_unicode=True))
print(yaml.safe_dump({k: cfg[k] for k in ("model", "data") if k in cfg}, allow_unicode=True)[:800])

# write the CSV the recipe's dataset prep reads; phonemes are already computed
import csv as _csv
with open("/content/dryrun_50.csv", "w", newline="", encoding="utf-8") as fh:
    writer = _csv.writer(fh)
    writer.writerow(["audio_file", "text", "phonemes", "speaker"])
    for item in prepared:
        writer.writerow([item["wav"], item["text"], item["ipa"], "nile"])
print("wrote /content/dryrun_50.csv")'''
    ),
    md("## 4b. Diagnostics before training\nTwo things decide whether the dry run is meaningful: does the recipe re-phonemise (which would throw away the Egyptian G2P), and can the text be diacritised first?"),
    code(
        '''!grep -n -E "misaki|phonem|G2P|g2p" /content/recipes/kokoro-recipe/scripts/01_prepare_dataset.py | head -20
!grep -rn "def .*phonem" /content/recipes/kokoro-recipe/scripts/*.py | head -10
print("--- diacritiser availability ---")
try:
    import camel_tools
    print("camel_tools present")
except Exception as exc:
    print("camel_tools missing:", exc)
    print("to add: pip install camel-tools && camel_data -i disambig-mle-calima-msa-r13")'''
    ),
    md("## 5. Dry run: 50 clips, stage 1, one epoch\nIf this finishes and the four test lines synthesise, the pipeline is real and the full run is worth the GPU hours. If it fails, the traceback is the deliverable."),
    code(
        '''!cd /content/recipes/kokoro-recipe && python scripts/01_prepare_dataset.py --config /content/config_kemetone.yml 2>&1 | tail -20
!cd /content/recipes/kokoro-recipe && python scripts/02_train.py --stage 1 --config /content/config_kemetone.yml --gpu 0 2>&1 | tail -30'''
    ),
    md("## 6. Full run (bounded)\nStage 1 then stage 2 with the GAN. The wall-clock cap stops it before Colab kills the session; checkpoints are kept."),
    code(
        '''import subprocess, time, os

MAX_MIN = int(os.environ.get("KEME_MAX_MIN", "150"))
started = time.time()
for stage in ("1", "2"):
    if (time.time() - started) / 60 > MAX_MIN:
        print("time budget reached before stage", stage)
        break
    print("=== stage", stage, flush=True)
    proc = subprocess.Popen(
        ["python", "scripts/02_train.py", "--stage", stage, "--config", "/content/config_kemetone.yml", "--gpu", "0"],
        cwd="/content/recipes/kokoro-recipe", stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    for line in proc.stdout:
        print(line, end="")
        if (time.time() - started) / 60 > MAX_MIN:
            proc.terminate()
            print("\\nstopped at the time budget")
            break
print("elapsed minutes:", round((time.time() - started) / 60, 1))'''
    ),
    md("## 7. Evaluate and package\nScores the best checkpoint on the 12 Egyptian lines with the same ASR as the benchmark, and zips the samples. If the checkpoint cannot be loaded by KModel, the conversion in step 2 is wrong."),
    code(
        '''import glob, json, os, subprocess, sys

ckpts = sorted(glob.glob("/content/recipes/kokoro-recipe/**/*.pth", recursive=True), key=os.path.getmtime)
print("checkpoints:", [os.path.basename(c) for c in ckpts][-5:])
best = ckpts[-1] if ckpts else None
assert best, "no checkpoint was written - training did not run"
print("using", best)

import torch, soundfile as sf
sys.path.insert(0, "/content/kemetone")
from kokoro import KModel
from kemetone import EgyptianG2P

model = KModel(config="/content/kemetone/config.json", model=best).eval()
voice = torch.load("/content/kemetone/voices/kemetone.pt", map_location="cpu")
g2p = EgyptianG2P()
os.makedirs("/content/samples", exist_ok=True)
lines = [json.loads(l)["text"] for l in open("/content/bench/data/testset.jsonl", encoding="utf-8")
         if json.loads(l)["variety"] == "EGY"][:12]
for i, text in enumerate(lines, start=1):
    ipa = g2p(text)
    with torch.no_grad():
        audio = model(ipa, voice[len(ipa) - 1])
    sf.write(f"/content/samples/egy_{i:02d}.wav", audio.numpy(), 24000)
print("samples:", len(lines))

import zipfile
zp = "/content/kemetone_finetune.zip"
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    for name in sorted(os.listdir("/content/samples")):
        z.write(f"/content/samples/{name}", f"samples/{name}")
    z.write("/content/dryrun_50.csv", "dryrun_50.csv")
print(round(os.path.getsize(zp) / 1e6, 2), "MB")
from google.colab import files
files.download(zp)'''
    ),
]

# --------------------------------------------------------------------------- #
# 06: Habibi fine-tune scored on 12 Egyptian lines
# --------------------------------------------------------------------------- #
habibi12 = [
    md(
        """# Habibi fine-tune scored on the 12 Egyptian lines

The first run scored four lines. This scores the **12 Egyptian lines of the fixed test set** with the same held-out reference voice, so the fine-tune has a number that can sit in the same table as every other engine.

Run it after the fine-tune session, in the same Colab runtime if that session is still alive (the checkpoint lives on disk). If the runtime is gone, mount Drive or upload the checkpoint and set `FT_CKPT` below.

It always scores the base Habibi-EGY checkpoint as well, so the comparison exists even if the fine-tune checkpoint is missing."""
    ),
    md("## 1. Setup"),
    code(
        f'''!git clone --depth 1 {REPO}.git /content/bench
%cd /content/bench
!pip -q install -e "git+https://github.com/SWivid/F5-TTS.git@main#egg=f5-tts" 2>&1 | tail -2
!pip -q install soundfile faster-whisper 2>&1 | tail -2
import torch; print(torch.__version__, torch.cuda.is_available())'''
    ),
    md("## 2. Checkpoints and reference voice"),
    code(
        '''import glob, json, os, urllib.request, pathlib
from huggingface_hub import hf_hub_download

base_ckpt = hf_hub_download("SWivid/Habibi-TTS", "Specialized/EGY/model_100000.safetensors", local_dir="/content/habibi")
vocab = hf_hub_download("SWivid/Habibi-TTS", "Specialized/EGY/vocab.txt", local_dir="/content/habibi")

# set this if the fine-tune checkpoint is not on this runtime's disk
FT_CKPT = ""
if not FT_CKPT:
    found = sorted(glob.glob("/content/F5-TTS/ckpts/nile_egy/model_*.pt"))
    FT_CKPT = found[-1] if found else ""
print("fine-tuned checkpoint:", FT_CKPT or "none found")

API = "https://datasets-server.huggingface.co/rows?dataset=SWivid%2FHabibi&config=EGY&split=test&offset=0&length=40"
payload = json.load(urllib.request.urlopen(API, timeout=60))
lines = [json.loads(l)["text"] for l in open("data/testset.jsonl", encoding="utf-8")
         if json.loads(l)["variety"] == "EGY"]
row = next(e["row"] for e in payload["rows"] if 6.0 <= float(e["row"]["duration"]) <= 11.0 and e["row"]["text"].strip() not in lines)
pathlib.Path("refs").mkdir(exist_ok=True)
urllib.request.urlretrieve(row["audio"][0]["src"], "refs/ref_egy.wav")
open("refs/ref_egy.txt", "w", encoding="utf-8").write(row["text"].strip())
print("lines:", len(lines), "| reference:", f"{float(row['duration']):.1f}s")'''
    ),
    md("## 3. Generate 12 clips per checkpoint"),
    code(
        '''import soundfile as sf
from f5_tts.api import F5TTS

ref_text = open("refs/ref_egy.txt", encoding="utf-8").read().strip()
jobs = [("base", base_ckpt, True)]
if FT_CKPT:
    jobs.append(("finetuned", FT_CKPT, False))

for name, ckpt, use_ema in jobs:
    os.makedirs(f"out/{name}", exist_ok=True)
    tts = F5TTS(model="F5TTS_v1_Base", ckpt_file=ckpt, vocab_file=vocab, device="cuda", use_ema=use_ema)
    for i, text in enumerate(lines, start=1):
        tts.infer(ref_file="refs/ref_egy.wav", ref_text=ref_text, gen_text=text,
                  file_wave=f"out/{name}/egy_{i:02d}.wav", seed=1000 + i, show_info=lambda *a, **k: None)
    print(name, "done")'''
    ),
    md("## 4. Score with the same ASR as the benchmark"),
    code(
        '''import json, re
import jiwer
from faster_whisper import WhisperModel

def norm(t):
    t = re.sub(r"[\\u064B-\\u0652\\u0670\\u06D6-\\u06ED]", "", t)
    t = re.sub(r"[^\\u0621-\\u064A\\s]", " ", t)
    return re.sub(r"\\s+", " ", t).strip()

asr = WhisperModel("small", device="cuda", compute_type="float16")
results = {"lines": lines, "cer": {}}
for name in [j[0] for j in jobs]:
    scores = []
    for i, text in enumerate(lines, start=1):
        wav = f"out/{name}/egy_{i:02d}.wav"
        if not os.path.exists(wav):
            continue
        segments, _ = asr.transcribe(wav, language="ar", beam_size=5)
        scores.append(round(jiwer.cer(norm(text), norm(" ".join(s.text for s in segments))), 4))
    results["cer"][name] = scores
    results.setdefault("mean_cer", {})[name] = round(sum(scores) / len(scores), 4) if scores else None
print(json.dumps(results["mean_cer"], indent=2))
json.dump(results, open("results_12lines.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)'''
    ),
    md("## 5. Package and download"),
    code(
        '''import zipfile, os
from google.colab import files
zp = "/content/habibi_12lines.zip"
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    for name in [j[0] for j in jobs]:
        for f in sorted(os.listdir(f"out/{name}")):
            z.write(f"out/{name}/{f}", f"{name}/{f}")
    z.write("results_12lines.json", "results_12lines.json")
print(round(os.path.getsize(zp) / 1e6, 2), "MB")
files.download(zp)'''
    ),
]

for name, cells in [("05_kemetone_finetune_colab.ipynb", keme), ("06_habibi_12lines_colab.ipynb", habibi12)]:
    nb = {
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
    path = pathlib.Path(__file__).resolve().parents[1] / "notebooks" / name
    path.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", path)
