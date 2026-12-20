#!/usr/bin/env python3
"""Build a blind listening sheet from a benchmark run.

For every test line the engines are shuffled and the clips renamed (a, b, c...), so
the listener cannot see which model made which clip. The mapping is written to
key.json and stays with whoever runs the study, not with the listener.

Outputs, under --out:
    sheet.csv          item_id, variety, file, intelligibility, authenticity, naturalness, preferred
    key.json           file -> engine (hidden from the listener)
    audio/             renamed clips

Scoring: 1-5 for each of the three scales, 1 in `preferred` for the pick per line.
Varieties the listener cannot judge are left blank and skipped by
scripts/aggregate_human.py.
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import shutil
from collections import defaultdict
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--runs", default="runs")
    parser.add_argument("--out", default="listening")
    parser.add_argument("--seed", type=int, default=7)
    args = parser.parse_args()

    rows: list[dict] = []
    for path in sorted(Path(args.runs).glob("*/clips.jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                record = json.loads(line)
                if not record.get("error"):
                    rows.append(record)

    grouped: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        grouped[row["item_id"]].append(row)

    out_dir = Path(args.out)
    (out_dir / "audio").mkdir(parents=True, exist_ok=True)
    rng = random.Random(args.seed)
    key: dict[str, str] = {}
    sheet: list[dict] = []

    for item_id in sorted(grouped):
        clips = grouped[item_id]
        rng.shuffle(clips)
        for index, clip in enumerate(clips):
            suffix = chr(ord("a") + index)
            name = f"{item_id}_{suffix}.wav"
            source = Path(clip["wav"])
            if source.exists():
                shutil.copy2(source, out_dir / "audio" / name)
            key[name] = clip["engine"]
            sheet.append(
                {
                    "item_id": item_id,
                    "variety": clip["variety"],
                    "file": f"audio/{name}",
                    "intelligibility": "",
                    "authenticity": "",
                    "naturalness": "",
                    "preferred": "",
                }
            )

    with (out_dir / "sheet.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(sheet[0].keys()))
        writer.writeheader()
        writer.writerows(sheet)
    (out_dir / "key.json").write_text(json.dumps(key, indent=2), encoding="utf-8")
    print(f"{len(sheet)} clips, {len(grouped)} lines -> {out_dir}")
    print("Give the listener sheet.csv and audio/. Keep key.json.")


if __name__ == "__main__":
    main()
