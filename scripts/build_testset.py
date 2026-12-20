#!/usr/bin/env python3
"""Build the fixed multi-dialect Arabic test set for the benchmark.

Source of record: SWivid/Habibi (the open multi-dialect Arabic TTS benchmark
released with arXiv 2601.13802). We only keep the text side: every model in the
benchmark synthesises exactly these lines, so scores are comparable.

Rows are pulled from the Hugging Face datasets-server (no audio download), then
filtered for TTS suitability and de-duplicated.

Output: data/testset.jsonl, one JSON object per line:
    id, variety, variety_name, text, source_dataset, source_config,
    source_row, license, n_words, n_chars

Usage:
    python3 scripts/build_testset.py --per-variety 12 --out data/testset.jsonl
"""
from __future__ import annotations

import argparse
import json
import re
import unicodedata
import urllib.request
from pathlib import Path

DATASET = "SWivid/Habibi"
SPLIT = "test"
API = "https://datasets-server.huggingface.co/rows"

VARIETIES = {
    "MSA": ("Modern Standard Arabic", "Apache-2.0"),
    "EGY": ("Egyptian Arabic (Cairene)", "Apache-2.0"),
    "SAU": ("Saudi Arabic", "CC-BY-NC-SA-4.0"),  # SADA subset
    "UAE": ("Emirati Arabic", "Apache-2.0"),
    "ALG": ("Algerian Arabic", "Apache-2.0"),
    "IRQ": ("Iraqi Arabic", "Apache-2.0"),
    "MAR": ("Moroccan Arabic", "Apache-2.0"),
}

ARABIC = re.compile(r"[\u0600-\u06FF]")
LATIN = re.compile(r"[A-Za-z]")
DIGITS = re.compile(r"[0-9\u0660-\u0669\u06F0-\u06F9]")
ALLOWED = re.compile(r"^[\u0600-\u06FF\s،؟!.:؛\-]+$")
STUTTER = re.compile(r"\b(\S+)\s+\1\b")  # same word twice in a row, an ASR stutter


def normalise(text: str) -> str:
    text = unicodedata.normalize("NFC", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def usable(text: str) -> bool:
    text = normalise(text)
    if not text or not ARABIC.search(text):
        return False
    if LATIN.search(text) or DIGITS.search(text):
        return False
    if not ALLOWED.match(text):
        return False
    words = text.split()
    if not (5 <= len(words) <= 20):
        return False
    if not (30 <= len(text) <= 140):
        return False
    # ASR-style stutter: same character three or more times in a row.
    if re.search(r"(.)\1{2,}", text):
        return False
    # Same word repeated immediately ("ايه ايه", "و و"), a stutter or a false start.
    if STUTTER.search(text):
        return False
    # Filler markers and cut-off words (tatweel) that the ASR left behind.
    if "آآ" in text or "ـ" in text:
        return False
    # A lone letter other than the conjunction waw usually means a truncated word.
    if any(len(word) == 1 and word not in {"و", "ف", "ب", "ل"} for word in words):
        return False
    # Dangling endings: a line that stops on a connector is a cut-off transcript.
    if text.rstrip(".!؟، ").split()[-1] in {"اللي", "و", "في", "من", "على", "إلى", "أن", "ال", "عن", "مع"}:
        return False
    # One token dominating the line (e.g. "ااا ااا ااا").
    if len(set(words)) <= max(2, len(words) // 3):
        return False
    return True


def fetch_rows(config: str, want: int) -> list[dict]:
    rows: list[dict] = []
    offset = 0
    page = 100
    while len(rows) < want and offset < 3000:
        url = f"{API}?dataset={DATASET}&config={config}&split={SPLIT}&offset={offset}&length={page}"
        with urllib.request.urlopen(url, timeout=60) as response:
            payload = json.load(response)
        batch = payload.get("rows", [])
        if not batch:
            break
        rows.extend(batch)
        offset += page
        if len(payload.get("rows", [])) < page:
            break
    return rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--per-variety", type=int, default=12)
    parser.add_argument("--out", default="data/testset.jsonl")
    parser.add_argument("--raw-dir", default="data/raw", help="cache raw API pages here")
    parser.add_argument("--offline", action="store_true", help="rebuild from the cached raw rows, no network")
    args = parser.parse_args()

    raw_dir = Path(args.raw_dir)
    raw_dir.mkdir(parents=True, exist_ok=True)
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    items: list[dict] = []
    for config, (name, licence) in VARIETIES.items():
        cache = raw_dir / f"habibi_{config}.json"
        if args.offline and cache.exists():
            rows = json.loads(cache.read_text(encoding="utf-8"))
        else:
            try:
                rows = fetch_rows(config, want=args.per_variety * 20)
            except Exception as exc:  # rate limits, transient network errors
                if not cache.exists():
                    raise
                print(f"{config}: fetch failed ({exc}); using cached rows")
                rows = json.loads(cache.read_text(encoding="utf-8"))
            cache.write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
        seen: set[str] = set()
        seen_prefixes: set[tuple[str, ...]] = set()
        seen_token_sets: list[set[str]] = []
        picked = 0
        for row in rows:
            record = row.get("row", {})
            text = normalise(record.get("text", ""))
            if not usable(text):
                continue
            key = re.sub(r"[^\u0600-\u06FF ]", "", text)
            prefix = tuple(key.split()[:3])
            tokens = set(key.split())
            near_duplicate = any(
                len(tokens & other) / max(len(tokens | other), 1) > 0.7 for other in seen_token_sets
            )
            if key in seen or prefix in seen_prefixes or near_duplicate:
                continue
            seen.add(key)
            seen_prefixes.add(prefix)
            seen_token_sets.append(tokens)
            picked += 1
            items.append(
                {
                    "id": f"{config}-{picked:02d}",
                    "variety": config,
                    "variety_name": name,
                    "text": text,
                    "source_dataset": DATASET,
                    "source_config": config,
                    "source_row": row.get("row_idx"),
                    "license": licence,
                    "n_words": len(text.split()),
                    "n_chars": len(text),
                }
            )
            if picked >= args.per_variety:
                break
        print(f"{config}: kept {picked}/{len(rows)} rows")

    with out_path.open("w", encoding="utf-8") as handle:
        for item in items:
            handle.write(json.dumps(item, ensure_ascii=False) + "\n")
    print(f"wrote {len(items)} lines to {out_path}")


if __name__ == "__main__":
    main()
