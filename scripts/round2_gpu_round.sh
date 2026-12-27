#!/usr/bin/env bash
# Round 2 GPU round: synthesize the 26-line Saudi and Sudanese sets, then score them.
# Written to be run as a single Colab cell: bash scripts/round2_gpu_round.sh
# The scorer decodes audio with soundfile and hands faster-whisper an array, so PyAV and
# torchcodec never enter the path (see docs/round2-saudi-sudanese.md).
set -x
cd "$(dirname "$0")/.." || exit 1

pip -q install torch==2.6.0 torchaudio==2.6.0 torchvision==0.21.0 2>&1 | tail -2
pip -q install --only-binary=:all: "chatterbox-tts==0.1.6" faster-whisper soundfile 2>&1 | tail -3

echo "=== synth saudi"
PYTHONPATH=src python scripts/round2_synth.py --config namaa_saudi_v1 --testset data/testset_saudi_26.jsonl 2>&1 | tail -4
echo "=== synth sudanese"
PYTHONPATH=src python scripts/round2_synth.py --config sudanese_spk08 --testset data/testset_sudanese_26.jsonl 2>&1 | tail -4

echo "=== clip counts"
for d in runs/round2/*/; do printf '%s ' "$d"; wc -l < "$d/clips.jsonl"; done

cat > /tmp/patch_score.py <<'PY'
import sys
import numpy as np, soundfile as sf
import faster_whisper.audio as A, faster_whisper.transcribe as T

def dec(f, sampling_rate=16000):
    d, sr = sf.read(str(f), dtype="float32", always_2d=True)
    d = d.mean(axis=1)
    return d.astype("float32")

A.decode_audio = dec
T.decode_audio = dec
import runpy
sys.argv = ["scripts/round2_score.py"] + sys.argv[1:]
runpy.run_path("scripts/round2_score.py", run_name="__main__")
PY

echo "=== large-v3"
PYTHONPATH=src python /tmp/patch_score.py --no-mp3 --asr large-v3 --out /tmp/lv3 \
  --configs namaa_saudi_v1,sudanese_spk08 2>&1 | tail -20

echo "=== small (comparison, same clips)"
PYTHONPATH=src python /tmp/patch_score.py --no-mp3 --out /tmp/small \
  --configs namaa_saudi_v1,sudanese_spk08 2>&1 | tail -20
