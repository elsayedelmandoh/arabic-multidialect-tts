#!/usr/bin/env python3
"""Build the README charts from results/summary.json.

Muted colours, one panel per metric, dialects on the x axis. No 3D, no gradients.
"""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

PALETTE = ["#4C6A92", "#7A8B6F", "#B08968", "#6B5B95", "#8D99AE", "#A26769", "#5F7A61"]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--summary", default="results/summary.json")
    parser.add_argument("--out", default="docs/results")
    args = parser.parse_args()

    summary = json.loads(Path(args.summary).read_text(encoding="utf-8"))
    data: dict[str, dict[str, float]] = defaultdict(dict)
    for row in summary:
        if row.get("cer") is not None:
            data[row["engine"]][row["variety"]] = row["cer"]

    engines = sorted(data)
    varieties = sorted({v for per_engine in data.values() for v in per_engine})
    if not engines or not varieties:
        raise SystemExit("nothing to plot")

    width = 0.8 / len(engines)
    positions = range(len(varieties))
    fig, ax = plt.subplots(figsize=(max(9, len(varieties) * 1.1), 4.6))
    for index, engine in enumerate(engines):
        offsets = [p + index * width - 0.4 + width / 2 for p in positions]
        values = [data[engine].get(variety, 0.0) for variety in varieties]
        ax.bar(offsets, values, width=width, label=engine, color=PALETTE[index % len(PALETTE)])
    ax.set_xticks(list(positions))
    ax.set_xticklabels(varieties)
    ax.set_ylabel("CER (lower is better)")
    ax.set_title("Arabic TTS by dialect: character error rate", fontsize=11)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, fontsize=8, ncol=2)
    fig.tight_layout()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "cer_by_dialect.png"
    fig.savefig(target, dpi=160)
    print(f"wrote {target}")


if __name__ == "__main__":
    main()
