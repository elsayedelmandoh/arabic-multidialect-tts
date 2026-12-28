#!/usr/bin/env bash
# Round 2 GPU round: synthesize the 26-line Saudi and Sudanese sets, then score them twice.
# Run as a single Colab cell: bash scripts/round2_gpu_round.sh
# The scorer decodes audio with soundfile and hands faster-whisper an array, so PyAV and
# torchcodec never enter the path (see docs/round2-saudi-sudanese.md).
# Output is deliberately short: Colab truncates long output panes, and a round that cannot be
# read is a round that cannot be quoted.
cd "$(dirname "$0")/.." || exit 1
exec 2>&1

echo "STEP install torch"
pip -q install --only-binary=:all: torch==2.6.0 torchaudio==2.6.0 torchvision==0.21.0 >/tmp/pip1.log 2>&1 || echo "pip torch FAILED"
echo "STEP install chatterbox"
pip -q install --only-binary=:all: faster-whisper soundfile >/tmp/pip3.log 2>&1 || echo "pip scorer deps FAILED"
# chatterbox-tts pins numpy<1.26, and this runtime's Python has no numpy that old, so the
# resolver refuses the normal install. Install it without deps and give it the runtime deps
# it actually imports.
pip -q install --only-binary=:all: "chatterbox-tts==0.1.6" >/tmp/pip2.log 2>&1 || {
  echo "resolver refused chatterbox, installing without deps"
  pip -q install --no-deps "chatterbox-tts==0.1.6" >>/tmp/pip2.log 2>&1
  pip -q install --only-binary=:all: "transformers==4.46.3" librosa s3tokenizer conformer diffusers resemble-perth pykakasi >>/tmp/pip2.log 2>&1
}
python -c "import chatterbox; print('STEP chatterbox ok')" || tail -6 /tmp/pip2.log

echo "STEP synth saudi"
PYTHONPATH=src python scripts/round2_synth.py --config namaa_saudi_v1 --testset data/testset_saudi_26.jsonl >/tmp/synth1.log 2>&1 || echo "synth saudi FAILED"
echo "STEP synth sudanese"
PYTHONPATH=src python scripts/round2_synth.py --config sudanese_spk08 --testset data/testset_sudanese_26.jsonl >/tmp/synth2.log 2>&1 || echo "synth sudanese FAILED"

echo "STEP counts"
for d in runs/round2/namaa_saudi_v1 runs/round2/sudanese_spk08; do
  printf 'CLIPS %s %s\n' "$d" "$(wc -l < "$d/clips.jsonl" 2>/dev/null || echo 0)"
done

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

echo "STEP large-v3"
PYTHONPATH=src python /tmp/patch_score.py --no-mp3 --asr large-v3 --out /tmp/lv3 \
  --configs namaa_saudi_v1,sudanese_spk08 2>&1 | tail -8 | tee -a /tmp/round2_summary.txt

echo "STEP small"
PYTHONPATH=src python /tmp/patch_score.py --no-mp3 --out /tmp/small \
  --configs namaa_saudi_v1,sudanese_spk08 2>&1 | tail -8 | tee -a /tmp/round2_summary.txt

echo "DONE"
echo "SUMMARY FILE"
cat /tmp/round2_summary.txt
