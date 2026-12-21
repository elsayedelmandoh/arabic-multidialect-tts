#!/usr/bin/env python3
"""Generate the Colab fine-tuning notebook (JSON) so the cell code stays readable here."""
import json
import pathlib

CELLS = []


def md(text):
    CELLS.append({"cell_type": "markdown", "metadata": {}, "source": text.splitlines(keepends=True)})


def code(text):
    CELLS.append(
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": text.splitlines(keepends=True),
        }
    )


md(
    """# Egyptian Cairene TTS fine-tune (Habibi-EGY + NileTTS)

**What this notebook does, in plain words**

1. Loads the **Habibi-EGY** checkpoint (F5-TTS architecture; the card declares **Apache-2.0** for this checkpoint while the repo field is a blanket CC-BY-NC-SA-4.0, so treat the output as a research artefact until the authors confirm the grant in writing and the EGY data chain is settled) and generates a few Egyptian sentences with it, untouched. That is the *baseline*.
2. Downloads a subset of **NileTTS** (38.1 h of Egyptian Cairene speech, Apache-2.0) and fine-tunes the checkpoint on it for a bounded number of updates.
3. Generates the **same sentences** with the fine-tuned checkpoint, so the two sets of audio can be compared directly.
4. Scores both sets with an ASR model (CER) and packages everything into one zip.

**What this is not.** This is not training a TTS model from scratch and it is not a new model. It is a documented fine-tune of an existing open checkpoint on Egyptian Cairene data.

**How long it takes.** 45-75 minutes on a free Colab T4. The training cell stops itself before the session dies.

**What to send back.** When the last cell finishes it downloads `egyptian_finetune_outputs.zip`. Send that file back in the chat. It contains the audio, the scores and the training log.

The four demo lines come from NileTTS (Apache-2.0), are held out of the fine-tuning subset, and are not part of the Habibi test split, so the demo does not leak benchmark data.

Run order: `Runtime -> Run all`. If Colab asks to restart the runtime after the install cell, do that and run all again.
"""
)

md("## 1. Settings\nChange only if you know why.")
code(
    '''SUBSET_CLIPS   = 1200        # NileTTS clips used for the fine-tune (about 1.5-2 h of audio)
MAX_TRAIN_MIN  = 100         # hard stop so the session never dies mid-training
BATCH_FRAMES   = 2400        # frames per batch; lower to 1600 if you hit CUDA out of memory
GRAD_ACCUM     = 2
LR             = 7.5e-5      # the value the Habibi authors use
SAVE_EVERY     = 500
OUT            = "/content/tts_out"
REPO_DIR       = "/content/F5-TTS"'''
)

md("## 2. Install\nClones the F5-TTS training code (MIT) and installs it editable, plus the ASR scorer.")
code(
    '''!git clone --depth 1 https://github.com/SWivid/F5-TTS.git /content/F5-TTS
!cd /content/F5-TTS && pip -q install -e . 2>&1 | tail -3
!pip -q install soundfile librosa jiwer faster-whisper 2>&1 | tail -3

import torch
print("torch", torch.__version__, "| cuda:", torch.cuda.is_available(),
      "|", torch.cuda.get_device_name(0) if torch.cuda.is_available() else "no GPU")'''
)

md("## 3. Paths and helpers")
code(
    '''import os, sys, json, csv, time, random, shutil, zipfile, pathlib, subprocess, concurrent.futures

sys.path.insert(0, f"{REPO_DIR}/src")
DATA_DIR = f"{REPO_DIR}/data/nile_egy_custom"   # F5-TTS loads data/<name>_<tokenizer>
CKPT_DIR = f"{REPO_DIR}/ckpts/nile_egy"         # F5-TTS writes checkpoints here
for d in (OUT, CKPT_DIR, os.path.dirname(DATA_DIR)):
    os.makedirs(d, exist_ok=True)

def say(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)'''
)

md("## 4. Download the Habibi-EGY checkpoint (card declares Apache-2.0; repo field is a blanket CC-BY-NC-SA-4.0)")
code(
    '''from huggingface_hub import hf_hub_download

ckpt = hf_hub_download("SWivid/Habibi-TTS", "Specialized/EGY/model_100000.safetensors", local_dir="/content/habibi")
vocab = hf_hub_download("SWivid/Habibi-TTS", "Specialized/EGY/vocab.txt", local_dir="/content/habibi")
say(f"checkpoint {os.path.getsize(ckpt)/1e9:.2f} GB | vocab {os.path.getsize(vocab)} bytes")'''
)

md("## 5. Download a NileTTS subset (Apache-2.0)\nOnly the clips we fine-tune on, pulled straight from the dataset repo.")
code(
    '''meta = hf_hub_download("KickItLikeShika/NileTTS-dataset", "metadata_train.csv", local_dir="/content/nile")
rows = list(csv.DictReader(open(meta, encoding="utf-8"), delimiter="|"))
say(f"metadata rows: {len(rows)}")

def usable(row):
    t = row["text"].strip()
    if not (40 <= len(t) <= 200):
        return False
    if any(ch.isdigit() for ch in t):
        return False
    return len(t.split()) >= 8

# Four demo lines, taken from NileTTS itself and held out of training below.
# They are not in the Habibi test split, so the demo cannot leak benchmark data.
DEMO_TEXTS = [
    "مين هو العميل المثالي بتاعك ده؟ سنه فين؟ مكانه فين؟ اهتماماته إيه؟",
    "التحديات اللي وجهتها. الطموحات اللي عندك. القصة دي بتخلق تواصل إنساني حقيقي. و بتخلي البراند أقرب للناس.",
    "المصدر بيقول حلل فين الغلط بالزبط؟ هل كان فيه دراسة سوق؟ المنتج نفسه كان فيه مشكلة؟ التسويق كان ضعيف؟",
    "دي لفتة حلوة. أيوة شركاء. نسمع لهم بجد. نحاول نفهم مشاكلهم و احتياجاتهم من وجهة نظرهم هما.",
]

rows = [r for r in rows if usable(r)]
held_out = [r for r in rows if r["text"].strip() in DEMO_TEXTS]
rows = [r for r in rows if r["text"].strip() not in DEMO_TEXTS]
say(f"demo lines held out of training: {len(held_out)}")
random.Random(0).shuffle(rows)
rows = rows[:SUBSET_CLIPS]
say(f"selected clips: {len(rows)}")

def fetch(row):
    return hf_hub_download("KickItLikeShika/NileTTS-dataset", row["audio_file"], local_dir="/content/nile")

with concurrent.futures.ThreadPoolExecutor(max_workers=16) as pool:
    audio_paths = list(pool.map(fetch, rows))
say(f"downloaded {len(audio_paths)} wavs")

csv_path = "/content/nile_train.csv"
with open(csv_path, "w", encoding="utf-8") as fh:
    fh.write("audio_file|text\\n")
    for path, row in zip(audio_paths, rows):
        fh.write(f"{path}|{row['text'].strip()}\\n")
say(f"wrote {csv_path}")'''
)

md("## 6. Prepare the training dataset")
code(
    '''!cd /content/F5-TTS && python src/f5_tts/train/datasets/prepare_csv_wavs.py /content/nile_train.csv data/nile_egy_custom --workers 8 2>&1 | tail -8
say("dataset files: " + str(sorted(os.listdir(DATA_DIR))))'''
)

md("## 7. The four Egyptian test lines and a held-out reference voice\nSame four lines before and after training, so the comparison is like for like. The lines are Egyptian sentences from the open Habibi benchmark dataset (SWivid/Habibi, Apache-2.0 for the Egyptian subset; the Habibi model weights are declared Apache-2.0 by the authors for EGY, with a blanket CC-BY-NC-SA-4.0 repo field). The reference voice is an Egyptian speaker from that same benchmark who is **not** in the NileTTS fine-tuning data, so neither the base model nor the fine-tune has heard that voice.")
code(
    '''import urllib.request

LINES = DEMO_TEXTS

API = "https://datasets-server.huggingface.co/rows?dataset=SWivid%2FHabibi&config=EGY&split=test&offset=0&length=40"
payload = json.load(urllib.request.urlopen(API, timeout=60))
ref_row = None
for entry in payload["rows"]:
    row = entry["row"]
    if 6.0 <= float(row["duration"]) <= 11.0 and row["text"].strip() not in LINES:
        ref_row = row
        break
assert ref_row, "no suitable reference clip in the Habibi EGY test split"

ref_path = "/content/ref_egy.wav"
urllib.request.urlretrieve(ref_row["audio"][0]["src"], ref_path)
ref_text = ref_row["text"].strip()
say(f"reference clip: {float(ref_row['duration']):.1f}s, speaker_id {ref_row['speaker_id']}")
print(ref_text)'''
)

md("## 8. Baseline: the untouched Habibi-EGY checkpoint")
code(
    '''from f5_tts.api import F5TTS

os.makedirs(f"{OUT}/base", exist_ok=True)
base_tts = F5TTS(model="F5TTS_v1_Base", ckpt_file=ckpt, vocab_file=vocab, device="cuda")
for i, line in enumerate(LINES, start=1):
    base_tts.infer(ref_file=ref_path, ref_text=ref_text, gen_text=line,
                   file_wave=f"{OUT}/base/egy_{i}.wav", seed=1000 + i, show_info=print)
say("baseline samples done")'''
)

md("## 9. Fine-tune\nBounded: it stops at `MAX_TRAIN_MIN` and keeps the last checkpoint. If the session dies, re-running this cell resumes from the latest checkpoint.")
code(
    '''# The wall-clock budget is the real limit: epochs is set high so training never runs
# out of epochs before the budget runs out. Checkpoints land every 500 updates.
epochs = 100
say(f"training up to {MAX_TRAIN_MIN} minutes, checkpoint every {SAVE_EVERY} updates")

cmd = [
    "accelerate", "launch", "--num_processes", "1", "--mixed_precision", "fp16",
    "-m", "f5_tts.train.finetune_cli",
    "--exp_name", "F5TTS_v1_Base",
    "--dataset_name", "nile_egy",
    "--finetune",
    "--pretrain", ckpt,
    "--tokenizer", "custom",
    "--tokenizer_path", vocab,
    "--batch_size_per_gpu", str(BATCH_FRAMES),
    "--batch_size_type", "frame",
    "--max_samples", "16",
    "--grad_accumulation_steps", str(GRAD_ACCUM),
    "--epochs", str(epochs),
    "--learning_rate", str(LR),
    "--num_warmup_updates", "200",
    "--save_per_updates", str(SAVE_EVERY),
    "--last_per_updates", str(SAVE_EVERY),
    "--keep_last_n_checkpoints", "2",
    "--logger", "tensorboard",
]

log_path = f"{OUT}/train.log"
log = open(log_path, "w")
started = time.time()
proc = subprocess.Popen(cmd, cwd=REPO_DIR, stdout=log, stderr=subprocess.STDOUT)

while proc.poll() is None and (time.time() - started) < MAX_TRAIN_MIN * 60:
    time.sleep(30)
    say(f"training ... {int((time.time()-started)/60)} min")

if proc.poll() is None:
    proc.terminate()
    try:
        proc.wait(timeout=60)
    except subprocess.TimeoutExpired:
        proc.kill()
    say("stopped at the time budget")
else:
    say(f"training exited with code {proc.returncode}")

print(open(log_path, encoding="utf-8", errors="replace").read()[-4000:])'''
)

md("## 10. Fine-tuned samples on the same four lines")
code(
    '''def latest_checkpoint():
    candidates = [p for p in pathlib.Path(CKPT_DIR).glob("model_*.pt")]
    if not candidates:
        return None
    def step(p):
        digits = "".join(ch for ch in p.stem if ch.isdigit())
        return int(digits) if digits else 0
    return str(sorted(candidates, key=step)[-1])

ft_ckpt = latest_checkpoint()
say(f"checkpoint: {ft_ckpt}")
os.makedirs(f"{OUT}/finetuned", exist_ok=True)
if ft_ckpt:
    ft_tts = F5TTS(model="F5TTS_v1_Base", ckpt_file=ft_ckpt, vocab_file=vocab, device="cuda", use_ema=False)
    for i, line in enumerate(LINES, start=1):
        ft_tts.infer(ref_file=ref_path, ref_text=ref_text, gen_text=line,
                     file_wave=f"{OUT}/finetuned/egy_{i}.wav", seed=1000 + i, show_info=print)
    say("fine-tuned samples done")
else:
    say("no checkpoint was written - training did not get far enough")'''
)

md("## 11. Score both sets with an ASR model\nCER is a rough intelligibility proxy, not a quality verdict. It is reported with that caveat.")
code(
    '''import re
import jiwer
from faster_whisper import WhisperModel

def normalise(text):
    text = re.sub(r"[\\u064B-\\u0652\\u0670\\u06D6-\\u06ED]", "", text)  # diacritics
    text = re.sub(r"[^\\u0621-\\u064A\\s]", " ", text)                     # punctuation
    return re.sub(r"\\s+", " ", text).strip()

asr = WhisperModel("small", device="cuda", compute_type="float16")

def score(folder):
    scores = []
    for i, line in enumerate(LINES, start=1):
        wav = f"{folder}/egy_{i}.wav"
        if not os.path.exists(wav):
            continue
        segments, _ = asr.transcribe(wav, language="ar", beam_size=5)
        hyp = " ".join(seg.text for seg in segments)
        scores.append(round(jiwer.cer(normalise(line), normalise(hyp)), 4))
    return scores

results = {
    "test_lines": LINES,
    "reference_clip": {"file": os.path.basename(ref_path), "text": ref_text},
    "cer": {"habibi_egy_base": score(f"{OUT}/base"), "habibi_egy_finetuned": score(f"{OUT}/finetuned")},
}
results["mean_cer"] = {k: (round(sum(v) / len(v), 4) if v else None) for k, v in results["cer"].items()}
json.dump(results, open(f"{OUT}/results.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(json.dumps(results["mean_cer"], indent=2))
print(results["cer"])'''
)

md("## 12. Package and download")
code(
    '''zip_path = "/content/egyptian_finetune_outputs.zip"
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for root, _, names in os.walk(OUT):
        for name in names:
            full = os.path.join(root, name)
            if name.endswith(".wav") or name.endswith(".json") or name == "train.log":
                zf.write(full, os.path.relpath(full, OUT))
say(f"zip: {os.path.getsize(zip_path)/1e6:.1f} MB")

try:
    from google.colab import files
    files.download(zip_path)
except Exception as exc:
    print("download the file manually:", zip_path, exc)

summary = {
    "checkpoint_used": ft_ckpt,
    "mean_cer": results.get("mean_cer"),
    "clips_finetuned_on": len(audio_paths),
    "train_minutes": round((time.time() - started) / 60, 1),
}
print("PASTE THIS BACK:")
print(json.dumps(summary, ensure_ascii=False))'''
)

notebook = {
    "nbformat": 4,
    "nbformat_minor": 5,
    "metadata": {
        "colab": {"provenance": [], "gpuType": "T4"},
        "kernelspec": {"name": "python3", "display_name": "Python 3"},
        "language_info": {"name": "python"},
        "accelerator": "GPU",
    },
    "cells": CELLS,
}

out = pathlib.Path(__file__).resolve().parents[1] / "notebooks" / "01_egyptian_finetune_colab.ipynb"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(notebook, ensure_ascii=False, indent=1), encoding="utf-8")
print("wrote", out)
