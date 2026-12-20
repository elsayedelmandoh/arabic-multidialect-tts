"""Voice-cloning check: one reference voice, several engines, one comparison.

The reference voice is a single swap: pass any 30-60 s recording (the speaker's own
with written consent, or a CC0 corpus voice). If no transcript is supplied the
recording is transcribed with Whisper, and the transcript is written next to the
audio so it can be checked by a human before it is reused.

Outputs:
    <out>/<engine>/<item_id>.wav
    <out>/manifest.json      one row per clip, with the reference used
    <out>/similarity.json    cosine similarity between reference and each clip
"""
from __future__ import annotations

import argparse
import json
import traceback
from pathlib import Path

from .engines import build
from .testset import load_testset


def transcribe_reference(path: str) -> str:
    from faster_whisper import WhisperModel

    model = WhisperModel("small", device="cuda", compute_type="float16")
    segments, info = model.transcribe(path, language="ar", beam_size=5)
    return " ".join(segment.text for segment in segments).strip()


def similarity(reference: str, clips: list[str]) -> dict[str, float]:
    """Cosine similarity of speaker embeddings (Resemblyzer, CPU is fine)."""
    from resemblyzer import VoiceEncoder, preprocess_wav

    encoder = VoiceEncoder()
    ref_embed = encoder.embed_utterance(preprocess_wav(reference))
    scores = {}
    for clip in clips:
        try:
            embed = encoder.embed_utterance(preprocess_wav(clip))
            scores[clip] = round(float(ref_embed @ embed), 4)
        except Exception:
            scores[clip] = None
    return scores


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--ref-audio", required=True)
    parser.add_argument("--ref-text", default="", help="leave empty to transcribe the reference")
    parser.add_argument("--testset", default="data/testset.jsonl")
    parser.add_argument("--variety", default="EGY")
    parser.add_argument("--limit", type=int, default=4)
    parser.add_argument("--engines", default="habibi_egy,chatterbox_v3,silma_v1")
    parser.add_argument("--out", default="runs/cloning")
    args = parser.parse_args()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    ref_text = args.ref_text.strip()
    if not ref_text:
        ref_text = transcribe_reference(args.ref_audio)
        (out_dir / "reference_transcript.txt").write_text(ref_text, encoding="utf-8")
        print(f"transcribed reference: {ref_text}")

    records = [r for r in load_testset(args.testset) if r["variety"] == args.variety][: args.limit]
    manifest = []

    for name in [e.strip() for e in args.engines.split(",") if e.strip()]:
        engine = build(name)
        engine_dir = out_dir / name
        engine_dir.mkdir(parents=True, exist_ok=True)
        try:
            engine.load()
        except Exception:
            manifest.append({"engine": name, "error": traceback.format_exc(limit=2), "status": "load_failed"})
            print(f"{name}: load failed")
            continue
        for record in records:
            wav = engine_dir / f"{record['id']}.wav"
            try:
                engine.synth(record["text"], str(wav), args.ref_audio, ref_text)
                status = "ok"
            except Exception:
                status = traceback.format_exc(limit=2)
            manifest.append(
                {
                    "engine": name,
                    "licence": engine.info.licence,
                    "commercial_ok": engine.info.commercial_ok,
                    "item_id": record["id"],
                    "text": record["text"],
                    "wav": str(wav),
                    "status": status,
                }
            )

    (out_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    clips = [row["wav"] for row in manifest if row.get("status") == "ok"]
    try:
        scores = similarity(args.ref_audio, clips)
        (out_dir / "similarity.json").write_text(json.dumps(scores, indent=2), encoding="utf-8")
        print(json.dumps(scores, indent=2))
    except Exception:
        print("similarity step skipped:", traceback.format_exc(limit=1))

    print(f"done -> {out_dir}")


if __name__ == "__main__":
    main()
