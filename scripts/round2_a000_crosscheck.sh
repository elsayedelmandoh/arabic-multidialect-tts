#!/usr/bin/env bash
# Round 2, second cross-check: the CPU winner (`a000`) transcribed twice, on the same 26 Saudi clips.
# Run as a single cell: bash scripts/round2_a000_crosscheck.sh
#
# Why: every 26-line row was scored with faster-whisper small, and the NAMAA cross-check then showed
# that small overstates error on Saudi audio by about a factor of two on identical clips. The 5.17%
# that made `a000` the Saudi recommendation came from that same small scorer, so it needs the same
# treatment before it is quoted: one synthesis, two ASR passes, same texts, same settings, same box.
#
# The engine needs no GPU. This is the configuration that won the CPU round on a 2 GB machine, so the
# whole check runs on a CPU session and needs no accelerator.
#
# Output is deliberately short: a long output pane gets truncated, and a round that cannot be read is
# a round that cannot be quoted. The numbers also land in /tmp/a000_summary.txt for a one-line `cat`.
cd "$(dirname "$0")/.." || exit 1
exec 2>&1

echo "STEP install"
python -c "import torch, soundfile" 2>/dev/null || pip -q install --only-binary=:all: torch soundfile >/tmp/pip_torch.log 2>&1 || echo "pip torch FAILED"
pip -q install --only-binary=:all: faster-whisper onnxruntime huggingface_hub >/tmp/pip_score.log 2>&1 || echo "pip scorer deps FAILED"
python -c "import torch, soundfile, faster_whisper, onnxruntime; print('STEP imports ok')" || tail -5 /tmp/pip_score.log

echo "STEP model snapshot"
python - <<'PY'
from huggingface_hub import snapshot_download
path = snapshot_download("Messam174/tiny-voca-arabic-TTS-saudi", local_dir="/tmp/tv_saudi_a000")
print("SNAPSHOT", path)
PY

echo "STEP synth saudi a000"
TV_SAUDI_A000=/tmp/tv_saudi_a000 PYTHONPATH=src python scripts/round2_synth.py \
  --config tv_saudi_a000 --testset data/testset_saudi_26.jsonl >/tmp/synth_a000.log 2>&1 || {
  echo "synth FAILED"; tail -20 /tmp/synth_a000.log; }

echo "STEP counts"
python - <<'PY'
import json, pathlib
clips = pathlib.Path("runs/round2/tv_saudi_a000/clips.jsonl")
latest = {}
if clips.exists():
    for line in clips.read_text(encoding="utf-8").splitlines():
        if line.strip():
            r = json.loads(line)
            latest[r["item_id"]] = r
ok = [r for r in latest.values() if not r.get("error")]
failed = [r["item_id"] for r in latest.values() if r.get("error")]
print(f"CLIPS {len(ok)} of {len(latest)} synthesized; failed: {failed or 'none'}")
print("AUDIO SECONDS", round(sum(r.get("seconds_audio") or 0 for r in ok), 2))
PY

# faster-whisper decodes through PyAV, and a runtime without a working PyAV loses the whole pass at
# decode. The clips are on disk; decode them with soundfile and hand the scorer an array, exactly as
# the NAMAA round did.
cat > /tmp/patch_score.py <<'PY'
import sys
import soundfile as sf
import faster_whisper.audio as A, faster_whisper.transcribe as T


def dec(f, sampling_rate=16000):
    d, sr = sf.read(str(f), dtype="float32", always_2d=True)
    return d.mean(axis=1).astype("float32")


A.decode_audio = dec
T.decode_audio = dec
import runpy
sys.argv = ["scripts/round2_score.py"] + sys.argv[1:]
runpy.run_path("scripts/round2_score.py", run_name="__main__")
PY

echo "STEP large-v3"
PYTHONPATH=src python /tmp/patch_score.py --no-mp3 --asr large-v3 --out /tmp/lv3 \
  --configs tv_saudi_a000 2>&1 | tail -8
echo "STEP small"
PYTHONPATH=src python /tmp/patch_score.py --no-mp3 --asr small --out /tmp/small \
  --configs tv_saudi_a000 2>&1 | tail -8

echo "STEP summary"
python - <<'PY'
import json, pathlib

out = []
for tag, path in (("large-v3", "/tmp/lv3/round2_scores.json"), ("small", "/tmp/small/round2_scores.json")):
    p = pathlib.Path(path)
    if not p.exists():
        out.append(f"{tag}: NO OUTPUT FILE")
        continue
    d = json.loads(p.read_text(encoding="utf-8"))
    for s in d["summaries"]:
        if s["config"] != "tv_saudi_a000":
            continue
        out.append(
            f"{tag}: lines={s['lines']} strict={s['mean_cer']:.4f} numeric={s['mean_cer_numeric']:.4f} "
            f"median={s['median_cer']:.4f} worst={s['max_cer']:.4f} ({s['max_item']}) "
            f"worst_numeric={s['max_cer_numeric']:.4f} ({s['max_item_numeric']}) "
            f"over25={s['over_25pct']} over40={s['over_40pct']} audio_s={s['total_audio_s']} asr={d['asr']}"
        )

rows = {}
for tag, path in (("large-v3", "/tmp/lv3/round2_scores.json"), ("small", "/tmp/small/round2_scores.json")):
    p = pathlib.Path(path)
    if not p.exists():
        continue
    for r in json.loads(p.read_text(encoding="utf-8"))["per_line"]:
        if r["config"] == "tv_saudi_a000":
            rows.setdefault(r["item_id"], {})[tag] = r

out.append("")
out.append("per line: item audio_s strict(large-v3) strict(small) numeric(large-v3) numeric(small)")
for item in sorted(rows):
    a, b = rows[item].get("large-v3"), rows[item].get("small")

    def f(x, k):
        return f"{x[k]:.4f}" if x else "  -   "

    secs = (a or b or {}).get("seconds_audio")
    out.append(f"{item} {secs} {f(a,'cer')} {f(b,'cer')} {f(a,'cer_numeric')} {f(b,'cer_numeric')}")
    # Where the two passes disagree on the same clip, print what each one heard: a score difference
    # is only readable if the words behind it are visible.
    if a and b and abs(a["cer"] - b["cer"]) > 0.05:
        out.append(f"  DISAGREE large-v3 {a['cer']:.4f}: {a['hypothesis']}")
        out.append(f"  DISAGREE small     {b['cer']:.4f}: {b['hypothesis']}")
    for tag, x in (("large-v3", a), ("small", b)):
        if x and (x["cer"] > 1 or x["cer_numeric"] > 1):
            out.append(f"  ABOVE 1 under {tag}: {x['hypothesis']}")

text = "\n".join(out)
pathlib.Path("/tmp/a000_summary.txt").write_text(text, encoding="utf-8")
print(text)
PY

echo "DONE"
