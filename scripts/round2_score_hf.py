"""Score round-2 runs with transformers' whisper, for a runtime where faster-whisper will not load.

Same normalisation, same two readings (strict and numeric-aware), same per-line record shape as
`round2_score.py`. The only difference is the runtime: this path uses `transformers` and torch, which
every GPU image has, instead of ctranslate2, which is what failed in the Colab image.

    python3 scripts/round2_score_hf.py --run-root runs/round2 --out docs/results --model openai/whisper-small

Writes `<out>/round2_scores.json` in the same shape as the other scorer, with the ASR named in the file.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))

from ttsbench.metrics import _edit_distance, cer, wer  # noqa: E402
from ttsbench.numeric import cer_numeric  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-root", default="runs/round2")
    parser.add_argument("--testset-dir", default="data")
    parser.add_argument("--out", default="docs/results")
    parser.add_argument("--model", default="openai/whisper-small")
    parser.add_argument("--configs", default="")
    parser.add_argument("--merge", action="store_true", help="keep rows already in the output file")
    args = parser.parse_args()

    import torch
    from transformers import pipeline

    texts = {}
    for name in ("saudi_26", "sudanese_26"):
        for line in (pathlib.Path(args.testset_dir) / f"testset_{name}.jsonl").read_text(encoding="utf-8").splitlines():
            if line.strip():
                record = json.loads(line)
                texts[record["id"]] = record["text"]

    asr = pipeline("automatic-speech-recognition", model=args.model, device=0 if torch.cuda.is_available() else -1,
                   generate_kwargs={"language": "ar", "task": "transcribe"})
    wanted = {c.strip() for c in args.configs.split(",") if c.strip()}
    out_dir = pathlib.Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    rows, summaries = [], []

    for run_dir in sorted(pathlib.Path(args.run_root).iterdir()):
        clips = run_dir / "clips.jsonl"
        if not clips.exists() or (wanted and run_dir.name not in wanted):
            continue
        latest = {}
        for line in clips.read_text(encoding="utf-8").splitlines():
            if line.strip():
                record = json.loads(line)
                if not record.get("error"):
                    latest[record["item_id"]] = record
        per_line = []
        for item, record in sorted(latest.items()):
            reference = record.get("text_sent") or texts[item]
            hypothesis = asr(record["wav"])["text"].strip()
            per_line.append({
                "config": run_dir.name, "engine": record["engine"], "model": record["model"],
                "licence": record["licence"], "voice": record["voice"], "settings": record["settings"],
                "item_id": item, "variety": record["variety"], "beat": record.get("beat"),
                "text": reference, "text_set": texts[item],
                "scored_against": "text_sent" if record.get("text_sent") else "set_text",
                "hypothesis": hypothesis,
                "cer": round(cer(reference, hypothesis), 4),
                "cer_numeric": round(cer_numeric(reference, hypothesis, _edit_distance), 4),
                "wer": round(wer(reference, hypothesis), 4),
                "seconds_audio": record["seconds_audio"],
            })
        worst = max(per_line, key=lambda r: r["cer"])
        summaries.append({
            "config": run_dir.name, "engine": per_line[0]["engine"], "model": per_line[0]["model"],
            "licence": per_line[0]["licence"], "voice": per_line[0]["voice"], "settings": per_line[0]["settings"],
            "lines": len(per_line),
            "mean_cer": round(sum(r["cer"] for r in per_line) / len(per_line), 4),
            "mean_cer_numeric": round(sum(r["cer_numeric"] for r in per_line) / len(per_line), 4),
            "median_cer": round(sorted(r["cer"] for r in per_line)[len(per_line) // 2], 4),
            "min_cer": min(r["cer"] for r in per_line), "min_item": min(per_line, key=lambda r: r["cer"])["item_id"],
            "max_cer": worst["cer"], "max_item": worst["item_id"],
            "max_cer_numeric": max(r["cer_numeric"] for r in per_line),
            "max_item_numeric": max(per_line, key=lambda r: r["cer_numeric"])["item_id"],
            "over_25pct": sum(1 for r in per_line if r["cer"] > 0.25),
            "over_40pct": sum(1 for r in per_line if r["cer"] > 0.40),
            "total_audio_s": round(sum(r["seconds_audio"] for r in per_line), 2),
        })
        rows.extend(per_line)
        print(f'{run_dir.name}: n={len(per_line)} CER {summaries[-1]["mean_cer"]:.4f} '
              f'numeric {summaries[-1]["mean_cer_numeric"]:.4f} worst {worst["cer"]:.4f} ({worst["item_id"]})')

    path = out_dir / "round2_scores.json"
    if args.merge and path.exists():
        previous = json.loads(path.read_text(encoding="utf-8"))
        seen = {(r["config"], r["item_id"]) for r in rows}
        rows = [r for r in previous.get("per_line", []) if (r["config"], r["item_id"]) not in seen] + rows
        known = {s["config"] for s in summaries}
        summaries = [s for s in previous.get("summaries", []) if s["config"] not in known] + summaries
    path.write_text(json.dumps({
        "asr": f"transformers {args.model}, Arabic, on a GPU (the faster-whisper path is in round2_score.py)",
        "summaries": sorted(summaries, key=lambda s: s["mean_cer"]),
        "per_line": sorted(rows, key=lambda r: (r["config"], r["item_id"])),
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print("wrote", path, len(rows), "rows")


if __name__ == "__main__":
    main()
