"""Score generated clips and build the results table.

Steps:
1. read every runs/*/clips.jsonl;
2. transcribe each clip with faster-whisper (one pass, all engines);
3. compute CER/WER against the fixed test line;
4. write results/results.csv, results/results.md and results/summary.json.

The table keeps failing clips visible: a model that crashes on a dialect scores
worse there, and that is a result, not something to hide.
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path

from .metrics import cer, wer


def read_runs(runs_dir: Path) -> list[dict]:
    """Read every clips.jsonl, keeping the last record per clip.

    A resumed run appends a second record for a clip that failed and was retried, so the
    last record is the one that counts and a transient service error is not reported as a
    permanent failure.
    """
    rows: dict[tuple[str, str], dict] = {}
    paths = sorted(runs_dir.glob("*/clips.jsonl")) + sorted(runs_dir.glob("clips.jsonl"))
    for path in paths:
        with path.open(encoding="utf-8") as handle:
            for line in handle:
                line = line.strip()
                if line:
                    record = json.loads(line)
                    rows[(record.get("engine", ""), record.get("item_id", ""))] = record
    return list(rows.values())


def transcribe_all(
    rows: list[dict],
    model_size: str = "small",
    device: str = "cuda",
    compute_type: str = "float16",
    cache_path: Path | None = None,
) -> None:
    from faster_whisper import WhisperModel

    cache: dict[str, str] = {}
    cache_handle = None
    if cache_path is not None and cache_path.exists():
        with cache_path.open(encoding="utf-8") as handle:
            for line in handle:
                line = line.strip()
                if line:
                    entry = json.loads(line)
                    cache[entry["wav"]] = entry["hypothesis"]
    model = None
    for row in rows:
        if row.get("error") or not Path(row["wav"]).exists():
            row["hypothesis"] = ""
            continue
        if row["wav"] in cache:
            row["hypothesis"] = cache[row["wav"]]
        else:
            if model is None:
                model = WhisperModel(model_size, device=device, compute_type=compute_type)
                if cache_path is not None:
                    cache_handle = cache_path.open("a", encoding="utf-8")
            segments, _ = model.transcribe(row["wav"], language="ar", beam_size=5)
            row["hypothesis"] = " ".join(segment.text for segment in segments).strip()
            if cache_handle is not None:
                cache_handle.write(json.dumps({"wav": row["wav"], "hypothesis": row["hypothesis"]}, ensure_ascii=False) + "\n")
                cache_handle.flush()
        row["cer"] = round(cer(row["text"], row["hypothesis"]), 4)
        row["wer"] = round(wer(row["text"], row["hypothesis"]), 4)
    if cache_handle is not None:
        cache_handle.close()


def summarise(rows: list[dict]) -> list[dict]:
    grouped: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for row in rows:
        grouped[(row["engine"], row["variety"])].append(row)

    summary = []
    for (engine, variety), items in sorted(grouped.items()):
        scored = [i for i in items if i.get("cer") is not None]
        failures = [i for i in items if i.get("error")]
        summary.append(
            {
                "engine": engine,
                "variety": variety,
                "clips": len(items),
                "failures": len(failures),
                "cer": round(sum(i["cer"] for i in scored) / len(scored), 4) if scored else None,
                "wer": round(sum(i["wer"] for i in scored) / len(scored), 4) if scored else None,
                "rtf": round(
                    sum(i["seconds_compute"] for i in items) / max(sum(i["seconds_audio"] for i in items), 1e-9), 3
                ),
                "licence": items[0]["licence"],
                "commercial_ok": items[0]["commercial_ok"],
            }
        )
    return summary


def write_outputs(summary: list[dict], out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    with (out_dir / "results.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(summary[0].keys()))
        writer.writeheader()
        writer.writerows(summary)

    engines = sorted({row["engine"] for row in summary})
    varieties = sorted({row["variety"] for row in summary})
    index = {(row["engine"], row["variety"]): row for row in summary}

    lines = ["| engine | licence | " + " | ".join(varieties) + " |", "|" + "---|" * (len(varieties) + 2)]
    for engine in engines:
        licence = next(row["licence"] for row in summary if row["engine"] == engine)
        cells = []
        for variety in varieties:
            row = index.get((engine, variety))
            cells.append("—" if not row or row["cer"] is None else f"{row['cer']:.3f}")
        lines.append(f"| {engine} | {licence} | " + " | ".join(cells) + " |")
    (out_dir / "results.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    (out_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print("\n".join(lines))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--runs", default="runs")
    parser.add_argument("--out", default="results")
    parser.add_argument("--asr", default="small")
    parser.add_argument("--device", default="cuda", help="cuda or cpu for the ASR pass")
    parser.add_argument("--compute-type", default="float16", help="float16 on GPU, int8 on CPU")
    parser.add_argument("--skip-asr", action="store_true")
    args = parser.parse_args()

    rows = read_runs(Path(args.runs))
    if not rows:
        raise SystemExit("no runs found")
    if not args.skip_asr:
        transcribe_all(rows, args.asr, args.device, args.compute_type, Path(args.runs) / ".asr_cache.jsonl")
    write_outputs(summarise(rows), Path(args.out))


if __name__ == "__main__":
    main()
