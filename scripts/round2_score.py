"""Score round-2 runs: transcribe every clip once, per configuration, and report CER.

One ASR pass, one model, one set of settings for every row it reports, so two rows in the
same table are comparable. The scorer is named in the output because a CER is a statement
about what that ASR heard, not about how good a voice sounds.

    PYTHONPATH=src python3 scripts/round2_score.py --run-root runs/round2 \
        --testset-dir data --asr small --compute-type int8 --out docs/results

Writes:
    <out>/round2_scores.json       every per-line row, both sets, every configuration
    <out>/round2_table.md          the table that goes into the docs
    <out>/<config>.mp3             the 26 lines of one configuration, back to back, for listening
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from ttsbench.metrics import _edit_distance, cer, wer  # noqa: E402
from ttsbench.numeric import cer_numeric  # noqa: E402


def read_run(path: Path) -> list[dict]:
    rows = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            record = json.loads(line)
            rows[record["item_id"]] = record  # last record wins, so a retry replaces a failure
    return [r for r in rows.values() if not r.get("error")]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-root", default="runs/round2")
    parser.add_argument("--testset-dir", default="data")
    parser.add_argument("--asr", default="small")
    parser.add_argument("--compute-type", default="int8")
    parser.add_argument("--out", default="docs/results")
    parser.add_argument("--configs", default="")
    parser.add_argument("--no-mp3", action="store_true")
    parser.add_argument("--from-cache", action="store_true", help="rescore stored hypotheses, no ASR pass")
    args = parser.parse_args()

    try:
        from faster_whisper import WhisperModel
    except Exception as exc:  # ctranslate2 missing, or numpy ABI broken under it
        # The clips are the expensive part and they are already on disk. Scoring through transformers
        # uses the same checkpoint family, the same normalisation and the same two readings, so a
        # broken ctranslate2 must not throw the run away.
        print(f"faster-whisper unavailable ({exc}); scoring through transformers instead", flush=True)
        import subprocess

        raise SystemExit(
            subprocess.call(
                [sys.executable, str(Path(__file__).with_name("round2_score_hf.py")), *sys.argv[1:], "--merge"]
            )
        )

    texts: dict[str, str] = {}
    for name in ("saudi_26", "sudanese_26"):
        path = Path(args.testset_dir) / f"testset_{name}.jsonl"
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                record = json.loads(line)
                texts[record["id"]] = record["text"]

    cached: dict[tuple[str, str], str] = {}
    scores_path = Path(args.out) / "round2_scores.json"
    if args.from_cache and scores_path.exists():
        for row in json.loads(scores_path.read_text(encoding="utf-8"))["per_line"]:
            cached[(row["config"], row["item_id"])] = row["hypothesis"]
        model = None
    else:
        model = WhisperModel(args.asr, device="cpu", compute_type=args.compute_type)
    wanted = {c.strip() for c in args.configs.split(",") if c.strip()}
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    all_rows = []
    summaries = []

    for run_dir in sorted(Path(args.run_root).iterdir()):
        clips = run_dir / "clips.jsonl"
        if not clips.exists() or (wanted and run_dir.name not in wanted):
            continue
        records = sorted(read_run(clips), key=lambda r: r["item_id"])
        per_line = []
        for record in records:
            if model is None:
                hypothesis = cached.get((run_dir.name, record["item_id"]), "")
            else:
                segments, _ = model.transcribe(record["wav"], language="ar", beam_size=5)
                hypothesis = " ".join(s.text for s in segments).strip()
            # A run that rewrote the text before synthesis is scored against what it sent,
            # so the score answers "did the voice say what it was asked to say" either way.
            reference = record.get("text_sent") or texts[record["item_id"]]
            per_line.append(
                {
                    "config": run_dir.name,
                    "engine": record["engine"],
                    "model": record["model"],
                    "licence": record["licence"],
                    "voice": record["voice"],
                    "settings": record["settings"],
                    "item_id": record["item_id"],
                    "variety": record["variety"],
                    "beat": record.get("beat"),
                    "text": reference,
                    "text_set": texts[record["item_id"]],
                    "scored_against": "text_sent" if record.get("text_sent") else "set_text",
                    "hypothesis": hypothesis,
                    "cer": round(cer(reference, hypothesis), 4),
                    "cer_numeric": round(cer_numeric(reference, hypothesis, _edit_distance), 4),
                    "wer": round(wer(reference, hypothesis), 4),
                    "seconds_audio": record["seconds_audio"],
                }
            )
        mean_cer = sum(r["cer"] for r in per_line) / len(per_line)
        mean_cer_numeric = sum(r["cer_numeric"] for r in per_line) / len(per_line)
        mean_wer = sum(r["wer"] for r in per_line) / len(per_line)
        worst = max(per_line, key=lambda r: r["cer"])
        best = min(per_line, key=lambda r: r["cer"])
        summaries.append(
            {
                "config": run_dir.name,
                "engine": per_line[0]["engine"],
                "model": per_line[0]["model"],
                "licence": per_line[0]["licence"],
                "voice": per_line[0]["voice"],
                "settings": per_line[0]["settings"],
                "lines": len(per_line),
                "mean_cer": round(mean_cer, 4),
                "mean_wer": round(mean_wer, 4),
                "min_cer": best["cer"],
                "min_item": best["item_id"],
                "max_cer": worst["cer"],
                "max_item": worst["item_id"],
                "mean_cer_numeric": round(mean_cer_numeric, 4),
                "max_cer_numeric": max(r["cer_numeric"] for r in per_line),
                "max_item_numeric": max(per_line, key=lambda r: r["cer_numeric"])["item_id"],
                "median_cer": round(sorted(r["cer"] for r in per_line)[len(per_line) // 2], 4),
                "over_25pct": sum(1 for r in per_line if r["cer"] > 0.25),
                "over_40pct": sum(1 for r in per_line if r["cer"] > 0.40),
                "total_audio_s": round(sum(r["seconds_audio"] for r in per_line), 2),
            }
        )
        all_rows.extend(per_line)

        if not args.no_mp3:
            listing = run_dir / "concat.txt"
            listing.write_text(
                "".join(f"file '{Path(r['wav']).resolve()}'\n" for r in records), encoding="utf-8"
            )
            mp3 = out_dir / f"round2_{run_dir.name}.mp3"
            subprocess.run(
                ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(listing),
                 "-ar", "24000", "-ac", "1", "-b:a", "64k", str(mp3)],
                check=True,
            )
        print(f"{run_dir.name}: CER {mean_cer:.4f} (numeric {mean_cer_numeric:.4f}) worst {worst['cer']:.4f} ({worst['item_id']})")

    # A run over a subset of configurations keeps the rows already scored, so the file
    # can be built in more than one pass on a small machine.
    scores_path = out_dir / "round2_scores.json"
    if scores_path.exists():
        previous = json.loads(scores_path.read_text(encoding="utf-8"))
        seen = {(r["config"], r["item_id"]) for r in all_rows}
        all_rows = [r for r in previous.get("per_line", []) if (r["config"], r["item_id"]) not in seen] + all_rows
        known = {s["config"] for s in summaries}
        summaries = [s for s in previous.get("summaries", []) if s["config"] not in known] + summaries
        summaries.sort(key=lambda s: s["mean_cer"])
    (out_dir / "round2_scores.json").write_text(
        json.dumps({"asr": f"faster-whisper {args.asr}, Arabic, beam 5, {args.compute_type} on CPU",
                    "summaries": summaries, "per_line": sorted(all_rows, key=lambda r: (r["config"], r["item_id"]))}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"wrote {out_dir / 'round2_scores.json'} ({len(all_rows)} rows)")


if __name__ == "__main__":
    # Colab swallows a child's stderr, so a scorer that dies takes its own reason with it. Print the
    # traceback to stdout as well: stdout is what the notebook shows, and a failure has to be readable.
    import traceback

    try:
        main()
    except SystemExit:
        raise
    except Exception:
        print("SCORER FAILED, traceback follows on stdout:", flush=True)
        traceback.print_exc(file=sys.stdout)
        raise
