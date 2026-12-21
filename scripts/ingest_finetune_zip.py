#!/usr/bin/env python3
"""Ingest the zip that the fine-tune notebook produces.

Usage:
    python3 scripts/ingest_finetune_zip.py /downloads/egyptian_finetune_outputs.zip

What it does:
1. unzips into a temp dir;
2. copies the audio into docs/results/egyptian_finetune/{base,finetuned}/;
3. reads results.json and writes a markdown table with base vs fine-tuned CER;
4. reports audio sanity numbers (duration, peak, clipping) for each clip, because a
   silent or clipped file is a failed generation even when CER looks fine.

The script never edits the numbers: whatever the notebook produced is what lands in
the table, including a fine-tune that made things worse.
"""
from __future__ import annotations

import argparse
import json
import shutil
import struct
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def wav_stats(path: Path) -> dict:
    import wave

    with wave.open(str(path), "rb") as handle:
        frames = handle.getnframes()
        rate = handle.getframerate()
        width = handle.getsampwidth()
        raw = handle.readframes(frames)
    if width != 2:
        return {"duration": frames / rate, "peak": None, "clipped": None}
    samples = struct.unpack(f"<{len(raw) // 2}h", raw)
    peak = max(abs(s) for s in samples) if samples else 0
    clipped = sum(1 for s in samples if abs(s) >= 32700) / max(len(samples), 1)
    return {"duration": round(frames / rate, 2), "peak": peak, "clipped": round(clipped, 4)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("zip_path")
    parser.add_argument("--out", default="docs/results/egyptian_finetune")
    args = parser.parse_args()

    out_dir = ROOT / args.out
    out_dir.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        with zipfile.ZipFile(args.zip_path) as archive:
            archive.extractall(tmp)
        tmp_path = Path(tmp)

        results_file = next(tmp_path.rglob("results.json"), None)
        if results_file is None:
            sys.exit("results.json missing from the zip")
        results = json.loads(results_file.read_text(encoding="utf-8"))

        for folder in ("base", "finetuned"):
            target = out_dir / folder
            target.mkdir(exist_ok=True)
            for wav in sorted((tmp_path / folder).glob("*.wav")):
                shutil.copy2(wav, target / wav.name)

        stats = {}
        for folder in ("base", "finetuned"):
            for wav in sorted((out_dir / folder).glob("*.wav")):
                stats[f"{folder}/{wav.name}"] = wav_stats(wav)

        log = next(tmp_path.rglob("train.log"), None)
        if log:
            (out_dir / "train.log").write_text(log.read_text(encoding="utf-8", errors="replace"), encoding="utf-8")

    lines = [
        "# Egyptian Cairene fine-tune: first run",
        "",
        "Base: Habibi-EGY (card declares Apache-2.0; repo field CC-BY-NC-SA-4.0). Data: NileTTS (Apache-2.0). Same four lines, same held-out reference voice, before and after the fine-tune.",
        "",
        "| metric | value |",
        "|---|---|",
    ]
    for key, value in results.get("mean_cer", {}).items():
        lines.append(f"| mean CER, {key} | {value} |")
    lines += ["", "## Per line", "", "| line | base CER | fine-tuned CER |", "|---|---|---|"]
    base = results["cer"].get("habibi_egy_base", [])
    tuned = results["cer"].get("habibi_egy_finetuned", [])
    for index, text in enumerate(results.get("test_lines", []), start=1):
        b = base[index - 1] if index - 1 < len(base) else None
        t = tuned[index - 1] if index - 1 < len(tuned) else None
        lines.append(f"| {index}. {text[:60]}… | {b} | {t} |")

    lines += ["", "## Audio sanity", "", "| file | seconds | peak | clipped fraction |", "|---|---|---|---|"]
    for name, values in stats.items():
        lines.append(f"| {name} | {values['duration']} | {values['peak']} | {values['clipped']} |")

    lines += [
        "",
        "CER is measured by faster-whisper `small` on the generated audio, against the target line. It is an intelligibility proxy, not a quality verdict: listen to the files in `base/` and `finetuned/` before drawing conclusions.",
    ]
    (out_dir / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[:14]))
    print(f"\nwrote {out_dir / 'README.md'}")


if __name__ == "__main__":
    main()
