#!/usr/bin/env python3
"""Aggregate human listening scores across listeners.

Input: results/human/<listener>.csv with columns
    item_id,engine,intelligibility,dialect_authenticity,naturalness,preferred

Scores are 1-5; `preferred` is 1 for the clip the listener picked for that line.
Only varieties a listener can actually judge are rated; blank cells are skipped.

Output: results/human/aggregate.csv and a markdown table on stdout.
"""
from __future__ import annotations

import argparse
import csv
import statistics
from collections import defaultdict
from pathlib import Path

METRICS = ["intelligibility", "dialect_authenticity", "naturalness"]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--human-dir", default="results/human")
    parser.add_argument("--out", default="results/human/aggregate.csv")
    args = parser.parse_args()

    rows: list[dict] = []
    for path in sorted(Path(args.human_dir).glob("*.csv")):
        if path.name == "aggregate.csv":
            continue
        with path.open(encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                row["listener"] = path.stem
                rows.append(row)
    if not rows:
        raise SystemExit("no listener files found")

    grouped: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for row in rows:
        grouped[(row["engine"], row["item_id"][:3])].append(row)

    out = []
    for (engine, variety), items in sorted(grouped.items()):
        entry = {"engine": engine, "variety": variety, "ratings": len(items)}
        for metric in METRICS:
            values = [float(i[metric]) for i in items if i.get(metric)]
            entry[metric] = round(statistics.mean(values), 2) if values else ""
        picks = [float(i["preferred"]) for i in items if i.get("preferred")]
        entry["preferred_rate"] = round(statistics.mean(picks), 2) if picks else ""
        out.append(entry)

    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    with open(args.out, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(out[0].keys()))
        writer.writeheader()
        writer.writerows(out)

    header = "| engine | variety | ratings | intelligibility | authenticity | naturalness | preferred |"
    print(header)
    print("|" + "---|" * 7)
    for row in out:
        print(
            f"| {row['engine']} | {row['variety']} | {row['ratings']} | {row['intelligibility']} | "
            f"{row['dialect_authenticity']} | {row['naturalness']} | {row['preferred_rate']} |"
        )


if __name__ == "__main__":
    main()
