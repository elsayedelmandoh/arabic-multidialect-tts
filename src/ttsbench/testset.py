"""Load the fixed test set and keep its provenance attached."""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path
from typing import Iterable


def load_testset(path: str | Path) -> list[dict]:
    """Read data/testset.jsonl into a list of records."""
    path = Path(path)
    records = []
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if line:
                records.append(json.loads(line))
    return records


def group_by_variety(records: Iterable[dict]) -> dict[str, list[dict]]:
    grouped: dict[str, list[dict]] = defaultdict(list)
    for record in records:
        grouped[record["variety"]].append(record)
    return dict(grouped)


def variety_licences(records: Iterable[dict]) -> dict[str, str]:
    """Variety -> licence of the text source, so the data folder never hides it."""
    licences: dict[str, str] = {}
    for record in records:
        licences[record["variety"]] = record["license"]
    return licences
