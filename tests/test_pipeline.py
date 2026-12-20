"""End-to-end smoke test: run the dummy engine, score nothing, build the table.

No GPU and no model downloads: the dummy engine writes a tone, so this test proves
the plumbing (test set -> run -> clips.jsonl -> report -> results.csv) works.
"""
import json
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def write_tone(path: Path, rate: int = 16000) -> None:
    import math
    import struct

    with wave.open(str(path), "wb") as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(rate)
        handle.writeframes(
            b"".join(struct.pack("<h", int(2000 * math.sin(2 * math.pi * 180 * t / rate))) for t in range(rate))
        )


class PipelineTest(unittest.TestCase):
    def test_run_and_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            lines = [json.loads(line) for line in (ROOT / "data" / "testset.jsonl").open(encoding="utf-8")]
            subset = [line for line in lines if line["variety"] == "EGY"][:2]
            (tmp / "testset.jsonl").write_text(
                "\n".join(json.dumps(line, ensure_ascii=False) for line in subset), encoding="utf-8"
            )
            write_tone(tmp / "ref.wav")
            (tmp / "ref.txt").write_text(subset[0]["text"], encoding="utf-8")

            env = {"PYTHONPATH": str(ROOT / "src"), "PATH": "/usr/bin:/bin"}
            subprocess.run(
                [
                    sys.executable, "-m", "ttsbench.run", "--engine", "dummy_tone",
                    "--testset", str(tmp / "testset.jsonl"), "--out", str(tmp / "runs" / "dummy"),
                    "--ref-audio", str(tmp / "ref.wav"), "--ref-text", str(tmp / "ref.txt"),
                ],
                check=True, env=env, capture_output=True,
            )
            subprocess.run(
                [
                    sys.executable, "-m", "ttsbench.report", "--runs", str(tmp / "runs"),
                    "--out", str(tmp / "results"), "--skip-asr",
                ],
                check=True, env=env, capture_output=True,
            )

            clips = [json.loads(line) for line in (tmp / "runs" / "dummy" / "clips.jsonl").read_text(encoding="utf-8").splitlines()]
            self.assertEqual(len(clips), 2)
            self.assertTrue(all(clip["error"] is None for clip in clips))
            self.assertTrue(all(clip["seconds_audio"] > 0 for clip in clips))
            csv_text = (tmp / "results" / "results.csv").read_text(encoding="utf-8")
            self.assertIn("dummy_tone", csv_text)
            self.assertIn("0,", csv_text)  # zero failures


if __name__ == "__main__":
    unittest.main()
