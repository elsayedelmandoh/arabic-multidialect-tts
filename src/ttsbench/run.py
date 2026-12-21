"""Run one engine over the fixed test set and write per-clip results as JSONL.

Usage:
    python -m ttsbench.run --engine habibi_egy --out runs/habibi_egy \
        --testset data/testset.jsonl --ref-audio refs/ref_egy.wav --ref-text refs/ref_egy.txt

Design notes:
- results are appended to <out>/clips.jsonl after every clip, so a crashed Colab
  session never loses completed work;
- a failing clip records the error instead of killing the run;
- CER is computed later, in report.py, so ASR can run once over every engine.
"""
from __future__ import annotations

import argparse
import json
import time
import traceback
from pathlib import Path

from .engines import build
from .metrics import audio_seconds
from .testset import load_testset


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--engine", required=True)
    parser.add_argument("--testset", default="data/testset.jsonl")
    parser.add_argument("--out", required=True)
    parser.add_argument("--ref-audio", default=None, help="reference clip; engines that clone need one")
    parser.add_argument("--ref-text", default=None, help="transcript of the reference clip")
    parser.add_argument("--varieties", default="", help="comma separated subset, default all")
    parser.add_argument("--limit", type=int, default=0, help="max clips per variety, 0 = all")
    args = parser.parse_args()

    out_dir = Path(args.out)
    (out_dir / "wav").mkdir(parents=True, exist_ok=True)
    records = load_testset(args.testset)
    if args.varieties:
        wanted = {v.strip().upper() for v in args.varieties.split(",") if v.strip()}
        records = [r for r in records if r["variety"] in wanted]
    if args.limit:
        kept, counts = [], {}
        for record in records:
            counts[record["variety"]] = counts.get(record["variety"], 0) + 1
            if counts[record["variety"]] <= args.limit:
                kept.append(record)
        records = kept

    ref_text = Path(args.ref_text).read_text(encoding="utf-8").strip() if args.ref_text else None
    engine = build(args.engine)
    print(f"engine={engine.info.name} model={engine.info.model} licence={engine.info.licence}")
    engine.load()

    # Resume: skip anything this run already produced without an error, so a killed
    # session continues instead of duplicating clips.
    done: set[str] = set()
    if (out_dir / "clips.jsonl").exists():
        with (out_dir / "clips.jsonl").open(encoding="utf-8") as handle:
            for line in handle:
                line = line.strip()
                if not line:
                    continue
                previous = json.loads(line)
                if not previous.get("error"):
                    done.add(previous["item_id"])
        records = [r for r in records if r["id"] not in done]
    jsonl = (out_dir / "clips.jsonl").open("a", encoding="utf-8")
    for record in records:
        wav_path = out_dir / "wav" / f"{record['id']}.wav"
        started = time.time()
        error = None
        seconds_audio = 0.0
        try:
            engine.synth(record["text"], str(wav_path), args.ref_audio, ref_text)
            seconds_audio = audio_seconds(str(wav_path))
        except Exception:
            error = traceback.format_exc(limit=2)
            print(f"FAILED {record['id']}: {error.splitlines()[-1]}")
        payload = {
            "engine": engine.info.name,
            "model": engine.info.model,
            "licence": engine.info.licence,
            "commercial_ok": engine.info.commercial_ok,
            "variety": record["variety"],
            "item_id": record["id"],
            "text": record["text"],
            "wav": str(wav_path),
            "seconds_audio": round(seconds_audio, 3),
            "seconds_compute": round(time.time() - started, 3),
            "error": error,
        }
        jsonl.write(json.dumps(payload, ensure_ascii=False) + "\n")
        jsonl.flush()
    jsonl.close()
    print(f"done: {len(records)} clips -> {out_dir / 'clips.jsonl'}")


if __name__ == "__main__":
    main()
