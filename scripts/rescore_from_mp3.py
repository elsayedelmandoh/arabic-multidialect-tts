"""Score a round-2 configuration again from the audio the repository kept.

The per-line wavs behind the round-2 rows were written in a recycled session and were
never committed, so those rows cannot be re-derived from this repository. What the
repository does keep is `docs/results/round2_<config>.mp3`: the 26 lines of a
configuration back to back, which `scripts/round2_score.py` writes for listening, and the
per-line durations in `docs/results/round2_scores.json`. The Saudi `a000` mp3 is 106.944 s
against a recorded per-line total of 106.945 s, so it splits back into the same 26 lines at
the recorded boundaries.

This script does that split and one ASR pass. It synthesises nothing, so the only
variables between its figures and the ones beside them are the scorer and the machine.

    PYTHONPATH=src python3 scripts/rescore_from_mp3.py --config tv_saudi_a000 \
        --asr small --compute-type int8 --out docs/results/round2_a000_mp3_rescore.json

Writes one JSON file: the split, the settings, every per-line row and the summary.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from ttsbench.metrics import _edit_distance, cer, wer  # noqa: E402
from ttsbench.numeric import cer_numeric  # noqa: E402

SR = 16000  # what whisper reads; the mp3 is 24 kHz mono


def durations(scores_path: Path, config: str) -> list[tuple[str, float]]:
    rows = [r for r in json.loads(scores_path.read_text(encoding="utf-8"))["per_line"] if r["config"] == config]
    if not rows:
        raise SystemExit(f"{config} has no per-line rows in {scores_path}")
    return [(r["item_id"], r["seconds_audio"]) for r in sorted(rows, key=lambda r: r["item_id"])]


def split(mp3: Path, plan: list[tuple[str, float]], out_dir: Path) -> list[tuple[str, Path, float]]:
    """Decode the mp3 once, then cut it at the recorded durations."""
    decoded = out_dir / "decoded.wav"
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp3), "-ar", str(SR), "-ac", "1",
         "-c:a", "pcm_s16le", str(decoded)],
        check=True,
    )
    with wave.open(str(decoded)) as w:
        audio = w.readframes(w.getnframes())
    frames = len(audio) // 2
    out = []
    position = 0.0
    for item_id, seconds in plan:
        start = int(round(position * SR))
        end = min(int(round((position + seconds) * SR)), frames)
        path = out_dir / f"{item_id}.wav"
        with wave.open(str(path), "wb") as o:
            o.setnchannels(1)
            o.setsampwidth(2)
            o.setframerate(SR)
            o.writeframes(audio[start * 2 : end * 2])
        out.append((item_id, path, seconds))
        position += seconds
    print(f"split {len(out)} lines, {frames / SR:.3f} s of audio, planned {position:.3f} s")
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="tv_saudi_a000")
    parser.add_argument("--mp3", default="docs/results/round2_tv_saudi_a000.mp3")
    parser.add_argument("--scores", default="docs/results/round2_scores.json")
    parser.add_argument("--testset", default="data/testset_saudi_26.jsonl")
    parser.add_argument("--asr", default="small")
    parser.add_argument("--compute-type", default="int8")
    parser.add_argument("--out", default="docs/results/round2_a000_mp3_rescore.json")
    args = parser.parse_args()

    from faster_whisper import WhisperModel

    texts = {}
    for line in Path(args.testset).read_text(encoding="utf-8").splitlines():
        if line.strip():
            record = json.loads(line)
            texts[record["id"]] = record["text"]

    plan = durations(Path(args.scores), args.config)
    with tempfile.TemporaryDirectory() as tmp:
        clips = split(Path(args.mp3), plan, Path(tmp))
        model = WhisperModel(args.asr, device="cpu", compute_type=args.compute_type)
        rows = []
        for item_id, path, seconds in clips:
            segments, _ = model.transcribe(str(path), language="ar", beam_size=5)
            hypothesis = " ".join(s.text for s in segments).strip()
            reference = texts[item_id]
            rows.append(
                {
                    "config": args.config,
                    "item_id": item_id,
                    "text": reference,
                    "hypothesis": hypothesis,
                    "cer": round(cer(reference, hypothesis), 4),
                    "cer_numeric": round(cer_numeric(reference, hypothesis, _edit_distance), 4),
                    "wer": round(wer(reference, hypothesis), 4),
                    "seconds_audio": seconds,
                }
            )
            print(item_id, rows[-1]["cer"], rows[-1]["cer_numeric"], flush=True)

    n = len(rows)
    worst = max(rows, key=lambda r: r["cer"])
    worst_numeric = max(rows, key=lambda r: r["cer_numeric"])
    summary = {
        "config": args.config,
        "audio": args.mp3,
        "split": "at the per-line durations recorded in " + args.scores,
        "asr": f"faster-whisper {args.asr}, Arabic, beam 5, {args.compute_type} on CPU",
        "lines": n,
        "mean_cer": round(sum(r["cer"] for r in rows) / n, 4),
        "mean_cer_numeric": round(sum(r["cer_numeric"] for r in rows) / n, 4),
        "mean_wer": round(sum(r["wer"] for r in rows) / n, 4),
        "median_cer": sorted(r["cer"] for r in rows)[n // 2],
        "max_cer": worst["cer"],
        "max_item": worst["item_id"],
        "max_cer_numeric": worst_numeric["cer_numeric"],
        "max_item_numeric": worst_numeric["item_id"],
        "over_25pct": sum(1 for r in rows if r["cer"] > 0.25),
        "over_40pct": sum(1 for r in rows if r["cer"] > 0.40),
        "total_audio_s": round(sum(r["seconds_audio"] for r in rows), 3),
    }
    Path(args.out).write_text(json.dumps({"summary": summary, "per_line": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
