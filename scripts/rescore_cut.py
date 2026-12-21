"""Isolate what makes the two scorer passes differ: the cutting, or the model.

Pass 1 scored each line on its own audio. Pass 2 took the concatenated file, made
one transcript and split it by text. Those differ in two ways at once, so this
script holds the model fixed and changes only the cutting:

- `stream`: one transcription of the whole file, split by best-fit text alignment
  (the pass 2 method, rerun here so the model is provably the same object)
- `cut`: the same file cut into six pieces at the boundaries that split implies,
  then each piece transcribed on its own (the pass 1 geometry, on shipped audio)

Same model, same settings, same file. If `cut` lands near pass 1, the difference
was how the audio was cut. If it lands near `stream`, the difference was the
model or the run environment.

Run from the repository root:  python scripts/rescore_cut.py
Results go to /tmp/rescore_cut.json. Nothing in this script touches the repo.
"""
import json
import os
import subprocess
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

OUT = "/tmp/rescore_cut.json"
results = json.load(open(OUT)) if os.path.exists(OUT) else {}
todo = [f for f in FILES if f[0] not in results]

if todo:
    model = WhisperModel("small", device="cpu", compute_type="int8")

    for name, audio, setf in todo:
        refs = [json.loads(line)["text"] for line in open(setf, encoding="utf-8")]

        segments, _ = model.transcribe(audio, language="ar", beam_size=5, word_timestamps=True)
        words = [(w.word.strip(), w.start, w.end) for s in segments for w in (s.words or []) if w.word.strip()]
        tokens = [w[0] for w in words]

        n, k = len(tokens), len(refs)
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
                    cost = best[kk - 1][j] + cer(ref, " ".join(tokens[j:i]))
                    if cost < candidate:
                        candidate, split_at = cost, j
                best[kk][i], back[kk][i] = candidate, split_at

        bounds, i = [n], n
        for kk in range(k, 0, -1):
            j = back[kk][i]
            bounds.append(j)
            i = j
        bounds.reverse()

        stream_per = [round(cer(refs[t], " ".join(tokens[bounds[t]:bounds[t + 1]])), 4) for t in range(k)]

        # cut points: midway through the silence between the last word of one beat
        # and the first word of the next
        cuts = []
        for t in range(1, k):
            left_end = words[bounds[t] - 1][2]
            right_start = words[bounds[t]][1]
            cuts.append(round((left_end + right_start) / 2, 3))
        edges = [0.0] + cuts + [None]

        cut_per = []
        for t in range(k):
            start = edges[t]
            end = edges[t + 1]
            seg_path = f"/tmp/seg_{name}_{t}.wav"
            cmd = ["ffmpeg", "-y", "-v", "error", "-i", audio, "-ss", str(start)]
            if end is not None:
                cmd += ["-to", str(end)]
            cmd += ["-ac", "1", "-ar", "16000", seg_path]
            subprocess.run(cmd, check=True)
            seg_segments, _ = model.transcribe(seg_path, language="ar", beam_size=5)
            hyp = " ".join(s.text.strip() for s in seg_segments).strip()
            cut_per.append(round(cer(refs[t], hyp), 4))

        results[name] = {
            "stream_per": stream_per,
            "stream_mean": round(sum(stream_per) / k, 4),
            "cut_per": cut_per,
            "cut_mean": round(sum(cut_per) / k, 4),
            "cuts": cuts,
        }
        json.dump(results, open(OUT, "w"), ensure_ascii=False)

for name in [f[0] for f in FILES]:
    r = results[name]
    print(name, "stream", r["stream_mean"], "cut", r["cut_mean"], "| cut per", r["cut_per"], flush=True)
