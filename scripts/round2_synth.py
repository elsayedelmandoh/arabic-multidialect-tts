"""Synthesise one round-2 fixed set with one engine configuration.

The round-2 sets are the 26-line files in data/testset_saudi_26.jsonl and
data/testset_sudanese_26.jsonl. This script runs one configuration over one set and
writes a resumable run directory, so a killed session continues where it stopped:

    runs/round2/<config>/clips.jsonl   one JSON record per line
    runs/round2/<config>/wav/<ID>.wav  24 kHz mono, the audio that was scored

Usage:
    PYTHONPATH=src python3 scripts/round2_synth.py --config tv_saudi_a000 \
        --testset data/testset_saudi_26.jsonl

Every configuration names its engine, the artefact it loads, its licence and the voice
it speaks in, so the results table can never present a non-commercial model as a
client-ready option. CPU only: nothing here needs a GPU.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from ttsbench.letters import count_expanded, expand_isolated_letters  # noqa: E402
from ttsbench.metrics import audio_seconds  # noqa: E402

# Model roots are downloaded once; set them to wherever the snapshot lives.
A000_ROOT = Path(os.environ.get("TV_SAUDI_A000", "/tmp/tv_saudi_a000"))
SACS_ROOT = Path(os.environ.get("TV_SAUDI_SACS", "/tmp/tv_saudi_sacs"))


CONFIGS: dict[str, dict] = {
    # Messam174/tiny-voca-arabic-TTS-saudi: 4.5M parameters, one Saudi male voice (a000),
    # Apache-2.0, continued from tiny-voca-arabic on 2.86 h of one Saudi speaker.
    # The card's release settings are pitch smoothing 5 and case endings off, i.e. the
    # pausal reading a Saudi speaker uses; denoise is the card's post-filter.
    "tv_saudi_a000": {
        "engine": "tiny-voca-arabic-TTS-saudi",
        "model": "Messam174/tiny-voca-arabic-TTS-saudi",
        "licence": "Apache-2.0",
        "voice": "a000 (one Saudi male voice, fine-tuned from tiny-voca-arabic on 2.86 h of one speaker)",
        "settings": {"pitch_smooth": 5, "case_endings": False, "denoise": False},
    },
    "tv_saudi_a000_dn": {
        "engine": "tiny-voca-arabic-TTS-saudi",
        "model": "Messam174/tiny-voca-arabic-TTS-saudi",
        "licence": "Apache-2.0",
        "voice": "a000 (one Saudi male voice)",
        "settings": {"pitch_smooth": 5, "case_endings": False, "denoise": True},
    },
    "tv_saudi_a000_slow": {
        "engine": "tiny-voca-arabic-TTS-saudi",
        "model": "Messam174/tiny-voca-arabic-TTS-saudi",
        "licence": "Apache-2.0",
        "voice": "a000 (one Saudi male voice)",
        "settings": {"pitch_smooth": 5, "case_endings": False, "denoise": False, "speed": 0.9},
    },
    # oddadmix/tiny-voca-neural-saudi-code-switching: 5.73M parameters, two voices,
    # Apache-2.0, trained from scratch on 140 h of synthetic Saudi speech. Its front end
    # has a Saudi layer (no case endings, ق as g in everyday words, Saudi lexicon).
    "tv_saudi_sacs_female": {
        "engine": "tiny-voca-neural-saudi-code-switching",
        "model": "oddadmix/tiny-voca-neural-saudi-code-switching",
        "licence": "Apache-2.0",
        "voice": "sacs_female (synthetic, trained from scratch on synthetic speech)",
        "settings": {},
    },
    "tv_saudi_sacs_male": {
        "engine": "tiny-voca-neural-saudi-code-switching",
        "model": "oddadmix/tiny-voca-neural-saudi-code-switching",
        "licence": "Apache-2.0",
        "voice": "sacs_male (synthetic, trained from scratch on synthetic speech)",
        "settings": {},
    },
    # NAMAA-Space/NAMAA-Saudi-TTS v1: MIT, a T3 fine-tune loaded onto Chatterbox multilingual by
    # the model's own documented recipe. Needs a GPU. v2 of the same project is CC-BY-NC-SA-4.0
    # on the artefact, so it is not here: a non-commercial checkpoint is not a client option.
    "namaa_saudi_v1": {
        "engine": "chatterbox+NAMAA-Saudi-TTS t3",
        "model": "NAMAA-Space/NAMAA-Saudi-TTS",
        "licence": "MIT",
        "voice": "no speaker artefact is published: the timbre is chatterbox's default speaker, the prosody is NAMAA's",
        "settings": {"language_id": "ar", "temperature": 0.8, "cfg_weight": 0.5, "exaggeration": 0.5},
    },
    # MuntasirElagami/sudanese-chatterbox: MIT, T3 fine-tune on 4.7 h of open Sudanese speech.
    # The repo ships four Sudanese reference clips (speakers of Meta FAIR's Omnilingual ASR corpus,
    # CC-BY-4.0). `sudanese_default` is the same model with no clip, i.e. the stock speaker, which
    # is what the six-line Sudanese row was measured on.
    "sudanese_default": {
        "engine": "chatterbox+sudanese-chatterbox t3",
        "model": "MuntasirElagami/sudanese-chatterbox",
        "licence": "MIT",
        "voice": "no reference clip: chatterbox's default speaker",
        "settings": {"language_id": "sd", "prompt": None, "temperature": 0.8, "cfg_weight": 0.5, "exaggeration": 0.5},
    },
}

for _speaker in ("spk05", "spk08", "spk09", "spk12"):
    CONFIGS[f"sudanese_{_speaker}"] = {
        "engine": "chatterbox+sudanese-chatterbox t3",
        "model": "MuntasirElagami/sudanese-chatterbox",
        "licence": "MIT",
        "voice": f"{_speaker}, a Sudanese speaker from the Omnilingual ASR corpus (CC-BY-4.0), shipped in the model repo",
        "settings": {
            "language_id": "sd",
            "prompt": f"demo/voices/{_speaker}.wav",
            "temperature": 0.8,
            "cfg_weight": 0.5,
            "exaggeration": 0.5,
        },
    }


class A000:
    def __init__(self, settings: dict):
        self.settings = settings
        self.model = None
        self.reduce_noise = None

    def load(self) -> None:
        sys.path.insert(0, str(A000_ROOT / "code"))
        from tiny_voca.infer import load_model

        self.model = load_model(str(A000_ROOT / "tiny-voca-arabic-saudi.pt"))
        if self.settings.get("denoise"):
            import noisereduce as nr

            self.reduce_noise = nr

    def synth(self, text: str, out_path: str) -> dict:
        import soundfile as sf

        from tiny_voca.infer import speak_text

        kwargs = dict(
            pitch_smooth=self.settings.get("pitch_smooth", 5),
            case_endings=self.settings.get("case_endings", False),
        )
        if "speed" in self.settings:
            kwargs["speed"] = self.settings["speed"]
        wave, spoken = speak_text(self.model, text, "a000", **kwargs)
        audio = wave.numpy()
        if self.reduce_noise is not None:
            audio = self.reduce_noise.reduce_noise(y=audio, sr=24000, stationary=True, prop_decrease=0.75)
        sf.write(out_path, audio, 24000)
        return {"diacritised": getattr(spoken[0], "diacritized", None)}


class Sacs:
    def __init__(self, settings: dict, voice: str):
        self.settings = settings
        self.voice = voice
        self.model = None

    def load(self) -> None:
        os.environ["DIZIONE_DATA"] = str(SACS_ROOT / "phonemizer")
        sys.path.insert(0, str(SACS_ROOT / "code"))
        import tiny_voca_neural as tvn

        self.tvn = tvn
        self.model = tvn.load(str(SACS_ROOT / "tiny-voca-neural-saudi-code-switching.pt"))

    def synth(self, text: str, out_path: str) -> dict:
        import soundfile as sf

        audio = self.tvn.speak(self.model, text, self.voice)
        sf.write(out_path, audio, 24000)
        return {}


class Chatterbox:
    """Chatterbox multilingual with a dialect T3 checkpoint loaded onto it.

    Both engines here are the same shape: stock `ResembleAI/chatterbox` multilingual, then the
    fine-tune's T3 weights. That is the documented recipe for NAMAA, and it is what the Sudanese
    fine-tune ships (T3 only). Needs a GPU: the T3 weights are 2.14 GB on their own.
    """

    def __init__(self, spec: dict):
        self.spec = spec
        self.settings = spec["settings"]
        self.model = None

    def load(self) -> None:
        import torch

        if not torch.cuda.is_available():
            raise RuntimeError(
                "these two engines need a GPU: the T3 weights are 2.14 GB on their own. "
                "Run this notebook on a Colab GPU runtime, or use the tiny-voca configs on CPU."
            )
        from chatterbox.mtl_tts import ChatterboxMultilingualTTS
        from huggingface_hub import hf_hub_download
        from safetensors.torch import load_file

        device = "cuda"
        model = ChatterboxMultilingualTTS.from_pretrained(device=device)
        weights = hf_hub_download(self.spec["model"], "t3_mtl23ls_v2.safetensors")
        model.t3.load_state_dict(load_file(weights, device=device))
        model.t3.eval()
        self.model = model

    def synth(self, text: str, out_path: str) -> dict:
        import soundfile as sf

        prompt = self.settings.get("prompt")
        audio_prompt = None
        if prompt:
            from huggingface_hub import hf_hub_download

            audio_prompt = hf_hub_download(self.spec["model"], prompt)
        options = dict(
            audio_prompt_path=audio_prompt,
            exaggeration=self.settings.get("exaggeration", 0.5),
            temperature=self.settings.get("temperature", 0.8),
            cfg_weight=self.settings.get("cfg_weight", 0.5),
        )
        language = self.settings.get("language_id", "ar")
        try:
            wav = self.model.generate(text=text, language_id=language, **options)
        except (KeyError, ValueError) as exc:
            print(f"warning: language_id '{language}' rejected ({exc}); falling back to 'ar'")
            language = "ar"
            wav = self.model.generate(text=text, language_id=language, **options)
        sf.write(out_path, wav.squeeze(0).cpu().numpy(), self.model.sr)
        return {"language_id_used": language, "prompt_clip": prompt}


def build(config: str):
    spec = CONFIGS[config]
    if spec["engine"] == "tiny-voca-arabic-TTS-saudi":
        return A000(spec["settings"])
    if spec["engine"] == "tiny-voca-neural-saudi-code-switching":
        return Sacs(spec["settings"], spec["voice"].split(" ")[0])
    if spec["engine"].startswith("chatterbox+"):
        return Chatterbox(spec)
    raise SystemExit(f"unknown config {config}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True, choices=sorted(CONFIGS))
    parser.add_argument("--testset", required=True)
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--out-root", default="runs/round2")
    parser.add_argument("--run-name", default="", help="write to this run directory instead of the config name")
    parser.add_argument("--only", default="", help="comma separated item ids, e.g. SAU-26-19")
    parser.add_argument("--letter-pause", action="store_true", help="put a full stop after each letter name")
    parser.add_argument(
        "--expand-letters",
        action="store_true",
        help="rewrite isolated Arabic letters as their spoken names before synthesis (see ttsbench.letters)",
    )
    args = parser.parse_args()

    spec = CONFIGS[args.config]
    out_dir = Path(args.out_root) / (args.run_name or args.config)
    (out_dir / "wav").mkdir(parents=True, exist_ok=True)
    records = [json.loads(line) for line in Path(args.testset).read_text(encoding="utf-8").splitlines() if line.strip()]
    if args.only:
        wanted = {item.strip() for item in args.only.split(",") if item.strip()}
        records = [r for r in records if r["id"] in wanted]
    if args.limit:
        records = records[: args.limit]

    done: set[str] = set()
    if (out_dir / "clips.jsonl").exists():
        for line in (out_dir / "clips.jsonl").read_text(encoding="utf-8").splitlines():
            if line.strip():
                previous = json.loads(line)
                if not previous.get("error"):
                    done.add(previous["item_id"])
    records = [r for r in records if r["id"] not in done]
    if not records:
        print(f"{args.config}: nothing left to synthesise")
        return

    engine = build(args.config)
    engine.load()
    jsonl = (out_dir / "clips.jsonl").open("a", encoding="utf-8")
    for record in records:
        wav_path = out_dir / "wav" / f"{record['id']}.wav"
        started = time.time()
        error, extra = None, {}
        text_sent = (
            expand_isolated_letters(record["text"], pause=args.letter_pause)
            if args.expand_letters
            else record["text"]
        )
        try:
            extra = engine.synth(text_sent, str(wav_path))
            seconds_audio = audio_seconds(str(wav_path))
        except Exception:
            error = traceback.format_exc(limit=2)
            seconds_audio = 0.0
            print(f"FAILED {record['id']}: {error.splitlines()[-1]}")
        jsonl.write(
            json.dumps(
                {
                    "engine": spec["engine"],
                    "config": args.config,
                    "model": spec["model"],
                    "licence": spec["licence"],
                    "voice": spec["voice"],
                    "settings": spec["settings"],
                    "variety": record["variety"],
                    "item_id": record["id"],
                    "beat": record.get("beat"),
                    "text": record["text"],
                    "text_sent": text_sent,
                    "letters_expanded": count_expanded(record["text"]) if args.expand_letters else 0,
                    "wav": str(wav_path),
                    "seconds_audio": round(seconds_audio, 3),
                    "seconds_compute": round(time.time() - started, 3),
                    "error": error,
                    **extra,
                },
                ensure_ascii=False,
            )
            + "\n"
        )
        jsonl.flush()
    jsonl.close()
    print(f"{args.config}: synthesised {len(records)} clips -> {out_dir}")


if __name__ == "__main__":
    main()
