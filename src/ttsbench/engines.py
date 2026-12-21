"""Engine adapters: one class per model, one uniform synth() call.

Every adapter declares its licence and whether commercial use is allowed, so the
results table can never present a non-commercial model as a client-ready option.

Nothing heavy is imported at module import time; each engine imports its stack in
load(), which keeps a broken install from taking the whole benchmark down.
"""
from __future__ import annotations

import time
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class EngineInfo:
    name: str
    model: str
    licence: str
    commercial_ok: bool
    dialects: str
    source: str


@dataclass
class Result:
    engine: str
    variety: str
    item_id: str
    text: str
    wav: str
    seconds_audio: float
    seconds_compute: float
    error: str | None = None
    extra: dict = field(default_factory=dict)


class Engine:
    info: EngineInfo

    def load(self) -> None:  # pragma: no cover - heavy
        raise NotImplementedError

    def synth(self, text: str, out_path: str, ref_audio: str | None = None, ref_text: str | None = None) -> None:
        raise NotImplementedError

    # -- helpers ---------------------------------------------------------
    @staticmethod
    def _timed(fn):
        started = time.time()
        fn()
        return time.time() - started


class HabibiEngine(Engine):
    """Habibi checkpoints (F5-TTS architecture). Every checkpoint declares CC-BY-NC-SA-4.0
    on the weights artefact, despite README prose claiming Apache-2.0 for some."""

    def __init__(self, dialect: str = "EGY"):
        dialect = dialect.upper()
        # The HF licence field for SWivid/Habibi-TTS is cc-by-nc-sa-4.0 for every checkpoint,
        # despite README prose claiming Apache-2.0 for some. Safe reading: non-commercial.
        commercial = False
        self.info = EngineInfo(
            name=f"habibi_{dialect.lower()}",
            model=f"SWivid/Habibi-TTS Specialized/{dialect}/model_100000.safetensors",
            licence="CC-BY-NC-SA-4.0",
            commercial_ok=commercial,
            dialects=dialect,
            source="https://huggingface.co/SWivid/Habibi-TTS",
        )
        self.dialect = dialect
        self.tts = None

    def load(self) -> None:
        from huggingface_hub import hf_hub_download
        from f5_tts.api import F5TTS

        if self.dialect == "UNIFIED":
            folder = "Unified"
            ckpt_name = "model_200000.safetensors"
        elif self.dialect == "MSA":
            folder = "Specialized/MSA"
            ckpt_name = "model_200000.safetensors"
        else:
            folder = f"Specialized/{self.dialect}"
            ckpt_name = "model_100000.safetensors"
        vocab_name = "vocab.txt"
        ckpt = hf_hub_download("SWivid/Habibi-TTS", f"{folder}/{ckpt_name}", local_dir="/content/habibi")
        vocab = hf_hub_download("SWivid/Habibi-TTS", f"{folder}/{vocab_name}", local_dir="/content/habibi")
        self.tts = F5TTS(model="F5TTS_v1_Base", ckpt_file=ckpt, vocab_file=vocab, device="cuda")

    def synth(self, text: str, out_path: str, ref_audio: str | None = None, ref_text: str | None = None) -> None:
        self.tts.infer(
            ref_file=ref_audio,
            ref_text=ref_text,
            gen_text=text,
            file_wave=out_path,
            show_info=lambda *a, **k: None,
            seed=1234,
        )


class SilmaEngine(Engine):
    def __init__(self):
        self.info = EngineInfo(
            name="silma_v1",
            model="silma-ai/silma-tts",
            licence="Apache-2.0",
            commercial_ok=True,
            dialects="MSA",
            source="https://huggingface.co/silma-ai/silma-tts",
        )
        self.tts = None

    def load(self) -> None:
        from silma_tts.api import SilmaTTS

        self.tts = SilmaTTS()

    def synth(self, text: str, out_path: str, ref_audio: str | None = None, ref_text: str | None = None) -> None:
        self.tts.infer(
            ref_file=ref_audio,
            ref_text=ref_text,
            gen_text=text,
            file_wave=out_path,
            seed=1234,
        )


class ChatterboxEngine(Engine):
    def __init__(self):
        self.info = EngineInfo(
            name="chatterbox_v3",
            model="ResembleAI/chatterbox (Multilingual V3)",
            licence="MIT",
            commercial_ok=True,
            dialects="Arabic, no dialect control",
            source="https://huggingface.co/ResembleAI/chatterbox",
        )
        self.model = None

    def load(self) -> None:
        from chatterbox.mtl_tts import ChatterboxMultilingualTTS

        self.model = ChatterboxMultilingualTTS.from_pretrained(device="cuda")

    def synth(self, text: str, out_path: str, ref_audio: str | None = None, ref_text: str | None = None) -> None:
        import torchaudio

        wav = self.model.generate(text, language_id="ar", audio_prompt_path=ref_audio)
        torchaudio.save(out_path, wav.cpu(), self.model.sr)


class XttsEngine(Engine):
    def __init__(self):
        self.info = EngineInfo(
            name="xtts_v2",
            model="coqui/XTTS-v2",
            licence="CPML 1.0.0 (non-commercial)",
            commercial_ok=False,
            dialects="Arabic (MSA in practice)",
            source="https://huggingface.co/coqui/XTTS-v2",
        )
        self.tts = None

    def load(self) -> None:
        from TTS.api import TTS

        self.tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to("cuda")

    def synth(self, text: str, out_path: str, ref_audio: str | None = None, ref_text: str | None = None) -> None:
        self.tts.tts_to_file(text=text, language="ar", speaker_wav=ref_audio, file_path=out_path)


class MmsEngine(Engine):
    def __init__(self):
        self.info = EngineInfo(
            name="mms_tts_ara",
            model="facebook/mms-tts-ara",
            licence="CC-BY-NC-4.0",
            commercial_ok=False,
            dialects="MSA, single speaker",
            source="https://huggingface.co/facebook/mms-tts-ara",
        )
        self.model = None
        self.tokenizer = None

    def load(self) -> None:
        from transformers import VitsModel, AutoTokenizer

        self.model = VitsModel.from_pretrained("facebook/mms-tts-ara").to("cuda")
        self.tokenizer = AutoTokenizer.from_pretrained("facebook/mms-tts-ara")

    def synth(self, text: str, out_path: str, ref_audio: str | None = None, ref_text: str | None = None) -> None:
        import torch
        import soundfile as sf

        inputs = self.tokenizer(text, return_tensors="pt").to("cuda")
        with torch.no_grad():
            output = self.model(**inputs).waveform
        sf.write(out_path, output.cpu().numpy().squeeze(), self.model.config.sampling_rate)


class KemeToneEngine(Engine):
    """KemeTone: Apache-2.0 Egyptian Cairene, Kokoro architecture, single voice.

    The voice is modelled on a real person; the weights licence and the voice rights
    are separate questions (see docs/licence-review.md).
    """

    def __init__(self):
        self.info = EngineInfo(
            name="kemetone",
            model="Rabe3/kemetone",
            licence="Apache-2.0",
            commercial_ok=True,
            dialects="Egyptian (Cairene)",
            source="https://huggingface.co/Rabe3/kemetone",
        )
        self.model = None
        self.voice = None
        self.g2p = None
        self.repo_dir = "/content/kemetone"

    def load(self) -> None:
        import sys

        from huggingface_hub import snapshot_download

        snapshot_download("Rabe3/kemetone", local_dir=self.repo_dir)
        if self.repo_dir not in sys.path:
            sys.path.insert(0, self.repo_dir)
        import torch
        from kokoro import KModel
        from kemetone import EgyptianG2P

        device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model = KModel(repo_id="Rabe3/kemetone", config="config.json", model="kemetone.pth").to(device).eval()
        self.voice = torch.load(f"{self.repo_dir}/voices/kemetone.pt", map_location=device)
        self.g2p = EgyptianG2P()
        self.device = device

    def synth(self, text: str, out_path: str, ref_audio: str | None = None, ref_text: str | None = None) -> None:
        import soundfile as sf
        import torch

        ipa = self.g2p(text)
        with torch.no_grad():
            audio = self.model(ipa, self.voice[len(ipa) - 1])
        sf.write(out_path, audio.cpu().numpy(), 24000)


class DummyEngine(Engine):
    """Test double: writes a short tone. Used by the smoke test, never in results."""

    def __init__(self):
        self.info = EngineInfo(
            name="dummy_tone",
            model="none (test double)",
            licence="test double",
            commercial_ok=False,
            dialects="none",
            source="",
        )

    def load(self) -> None:
        return None

    def synth(self, text: str, out_path: str, ref_audio: str | None = None, ref_text: str | None = None) -> None:
        import math
        import struct
        import wave

        rate = 16000
        frames = b"".join(
            struct.pack("<h", int(3000 * math.sin(2 * math.pi * 220 * t / rate))) for t in range(rate)
        )
        with wave.open(out_path, "wb") as handle:
            handle.setnchannels(1)
            handle.setsampwidth(2)
            handle.setframerate(rate)
            handle.writeframes(frames)


def build(name: str) -> Engine:
    if name == "dummy_tone":
        return DummyEngine()
    if name.startswith("habibi_"):
        return HabibiEngine(name.split("_", 1)[1])
    if name == "kemetone":
        return KemeToneEngine()
    if name == "silma_v1":
        return SilmaEngine()
    if name == "chatterbox_v3":
        return ChatterboxEngine()
    if name == "xtts_v2":
        return XttsEngine()
    if name == "mms_tts_ara":
        return MmsEngine()
    raise SystemExit(f"unknown engine: {name}")


ENGINE_NAMES = ["kemetone", "habibi_egy", "habibi_msa", "silma_v1", "chatterbox_v3", "xtts_v2", "mms_tts_ara"]
