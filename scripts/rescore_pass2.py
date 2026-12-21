"""Second scorer pass over the six files that ship in the sample pack.

The first pass was per line, scored on each line's own audio as the engine
produced it. This pass takes the concatenated file that ships, transcribes it
once with `faster-whisper small` (Arabic, beam 5, int8 on CPU, the same model the
harness uses) and recovers the six beats by a best-fit contiguous split of the
transcript against the six reference lines, minimising the total CER over the
split. It reports three things per file:

- `per`: CER per beat after that split
- `mean`: the mean of those six values
- `whole`: CER of the whole file against the six lines concatenated, which needs
  no split at all and is the segmentation-free figure

The split is inferred from the text, not from the audio, so a mis-split would
show up as wildly unequal word counts per line. Run it from the repository root.

    python scripts/rescore_pass2.py

Results are written to /tmp/rescore.json and printed. Nothing in this script
touches the repository.
"""
import json
import os
import sys

sys.path.insert(0, "src")
from ttsbench.metrics import cer
from faster_whisper import WhisperModel

FILES = [
    ("MSA", "docs/results/msa_nabra.mp3", "data/testset_msa_business.jsonl"),
    ("EGY", "docs/results/egyptian_kemetone6.mp3", "data/testset_egyptian_business.jsonl"),
    ("SAU", "docs/results/saudi_namaa.mp3", "data/testset_saudi_business.jsonl"),
    ("EMI", "docs/results/emirati.mp3", "data/testset_emirati_business.jsonl"),
    ("LEV", "docs/results/levantine.mp3", "data/testset_levantine_business.jsonl"),
    ("SUD", "docs/results/sudanese6.mp3", "data/testset_sudanese_business.jsonl"),
]

OUT = "/tmp/rescore.json"
results = json.load(open(OUT)) if os.path.exists(OUT) else {}
todo = [f for f in FILES if f[0] not in results]

if todo:
    model = WhisperModel("small", device="cpu", compute_type="int8")
    for name, audio, setf in todo:
        refs = [json.loads(line)["text"] for line in open(setf, encoding="utf-8")]
        segments, _ = model.transcribe(audio, language="ar", beam_size=5, word_timestamps=True)
        words = [w.word.strip() for s in segments for w in (s.words or []) if w.word.strip()]
        whole = cer(" ".join(refs), " ".join(words))

        n, k = len(words), len(refs)
        inf = float("inf")
        best = [[inf] * (n + 1) for _ in range(k + 1)]
        back = [[0] * (n + 1) for _ in range(k + 1)]
        best[0][0] = 0.0
        for kk in range(1, k + 1):
            ref = refs[kk - 1]
            for i in range(1, n + 1):
                candidate, split_at = inf, 0
                for j in range(kk - 1, i):
                    if best[kk - 1][j] == inf:
                        continue
                    cost = best[kk - 1][j] + cer(ref, " ".join(words[j:i]))
                    if cost < candidate:
                        candidate, split_at = cost, j
                best[kk][i], back[kk][i] = candidate, split_at

        bounds, i = [n], n
        for kk in range(k, 0, -1):
            j = back[kk][i]
            bounds.append(j)
            i = j
        bounds.reverse()

        per = [round(cer(refs[t], " ".join(words[bounds[t]:bounds[t + 1]])), 4) for t in range(k)]
        results[name] = {
            "per": per,
            "mean": round(sum(per) / k, 4),
            "whole": round(whole, 4),
            "words": n,
            "bounds": bounds,
            "transcript": " ".join(words),
        }
        json.dump(results, open(OUT, "w"), ensure_ascii=False)

for name in [f[0] for f in FILES]:
    r = results[name]
    print(name, "per", r["per"], "mean", r["mean"], "whole", r["whole"], "words", r["words"])
