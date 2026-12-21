"""Engine adapters: one class per model, one uniform synth() call.

Every adapter declares its licence and whether commercial use is allowed, so the
results table can never present a non-commercial model as a client-ready option.

Nothing heavy is imported at module import time; each engine imports its stack in
load(), which keeps a broken install from taking the whole benchmark down.
"""
from __future__ import annotations

import os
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

    KemeTone phonemises through espeak-ng, so a build with the Arabic data must be on the
    path: set KEMETONE_ESPEAK_LIB to libespeak-ng.so and KEMETONE_ESPEAK_DATA to its
    espeak-ng-data directory. The text it wants is diacritised; undiacritised text still
    synthesises, with the vowels guessed from MSA patterns.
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
        self.repo_dir = os.environ.get("KEMETONE_ROOT", "/content/kemetone")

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
        self.model = KModel(
            repo_id="Rabe3/kemetone",
            config=f"{self.repo_dir}/config.json",
            model=f"{self.repo_dir}/kemetone.pth",
        ).to(device).eval()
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


class TinyVocaEngine(Engine):
    """oddadmix tiny-voca-neural checkpoints: 5.73M parameters, CPU, Apache-2.0.

    Trained from scratch on synthetic speech, so both voices are synthetic and no real
    speaker's voice is reproduced. The bundled eSpeak NG data is GPL-3.0: that matters if the
    bundle itself is redistributed, not for the audio it produces.
    """

    VARIANTS = {
        "eg": {
            "repo": "oddadmix/tiny-voca-neural-egyptian-code-switching",
            "ckpt": "tiny-voca-neural-egyptian-code-switching.pt",
            "voices": {"female": "arzcs_female", "male": "arzcs_male"},
            "dialects": "Egyptian (Cairene) with English code-switching",
        },
        "lv": {
            "repo": "oddadmix/tiny-voca-neural-levantine-code-switching",
            "ckpt": "tiny-voca-neural-levantine-code-switching.pt",
            "voices": {"female": "lv_female", "male": "lv_male"},
            "dialects": "Levantine (Syrian/Lebanese/Jordanian/Palestinian mix) with English and French code-switching",
        },
    }

    def __init__(self, variant: str, gender: str = "female", root: str | None = None):
        variant = variant.lower()
        if variant not in self.VARIANTS:
            raise SystemExit(f"unknown tiny-voca variant: {variant}")
        spec = self.VARIANTS[variant]
        gender = gender.lower()
        self.info = EngineInfo(
            name=f"tinyvoca_{variant}_{gender}",
            model=spec["repo"],
            licence="Apache-2.0 (bundled eSpeak NG data GPL-3.0)",
            commercial_ok=True,
            dialects=spec["dialects"],
            source=f"https://huggingface.co/{spec['repo']}",
        )
        self.variant = variant
        self.voice_name = spec["voices"][gender]
        self.root = root or os.environ.get("TINYVOCA_ROOT", "/content/tinyvoca")
        self.tts = None
        self._speak = None

    def load(self) -> None:
        import sys

        from huggingface_hub import snapshot_download

        spec = self.VARIANTS[self.variant]
        repo_dir = Path(self.root) / self.variant
        snapshot_download(spec["repo"], local_dir=str(repo_dir))
        if self.variant == "eg" and not os.environ.get("ARZ_ESPEAK_ROOT"):
            raise RuntimeError(
                "the Egyptian checkpoint needs the Cairene espeak-ng fork built first: "
                f"tar xzf {repo_dir}/espeak-ng-arz.tar.gz -C espeak-arz && "
                "cmake -B espeak-arz/build -DCMAKE_BUILD_TYPE=Release ... && "
                "export ARZ_ESPEAK_ROOT=<that build dir>. "
                "The Levantine checkpoint uses the bundled eSpeak NG data and needs no build."
            )
        os.environ["DIZIONE_DATA"] = str(repo_dir / "phonemizer")
        code_dir = str(repo_dir / "code")
        if code_dir not in sys.path:
            sys.path.insert(0, code_dir)
        import tiny_voca_neural as tvn

        self.tts = tvn.load(str(repo_dir / spec["ckpt"]))
        self._speak = tvn.speak

    def synth(self, text: str, out_path: str, ref_audio: str | None = None, ref_text: str | None = None) -> None:
        import soundfile as sf

        audio = self._speak(self.tts, text, self.voice_name)
        sf.write(out_path, audio, 24000)


class EdgeTTSEngine(Engine):
    """Microsoft Edge read-aloud voices, run as a free baseline.

    No weights and no GPU: the audio comes from a Microsoft service, so there is no licence to
    ship it as a product voice. It answers one question only, whether the open models beat a
    free baseline. Not a client option.
    """

    VOICES = {"female": "ar-EG-SalmaNeural", "male": "ar-EG-ShakirNeural"}

    def __init__(self, gender: str = "female"):
        gender = gender.lower()
        self.voice = self.VOICES[gender]
        self.info = EngineInfo(
            name=f"edge_tts_{gender}",
            model=f"Microsoft Edge TTS ({self.voice})",
            licence="Microsoft service terms (baseline only, not a shippable voice)",
            commercial_ok=False,
            dialects="Egyptian (Cairene), service voice",
            source="https://pypi.org/project/edge-tts/",
        )

    def load(self) -> None:
        import edge_tts  # noqa: F401

    def synth(self, text: str, out_path: str, ref_audio: str | None = None, ref_text: str | None = None) -> None:
        import asyncio
        import subprocess

        import edge_tts

        mp3 = str(Path(out_path).with_suffix(".mp3"))

        async def save() -> None:
            await edge_tts.Communicate(text, self.voice).save(mp3)

        asyncio.run(save())
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-i", mp3, "-ar", "24000", "-ac", "1", out_path],
            check=True,
        )


class ChatterboxCheckpointEngine(Engine):
    """A Chatterbox multilingual fine-tune loaded from its own checkpoint folder.

    Both checkpoints used here are MIT: oddadmix/chatterbox-egyptian-v0 and
    oddadmix/lahgtna-chatterbox-v1, the latter trained on Egyptian, Saudi, Moroccan and
    Iraqi material. They clone from a reference clip, so the reference voice's own rights
    are a separate question from the weights licence.
    """

    def __init__(self, repo: str, name: str, dialects: str):
        self.info = EngineInfo(
            name=name,
            model=repo,
            licence="MIT",
            commercial_ok=True,
            dialects=dialects,
            source=f"https://huggingface.co/{repo}",
        )
        self.repo = repo
        self.model = None

    def load(self) -> None:
        import torch
        from chatterbox.mtl_tts import ChatterboxMultilingualTTS
        from huggingface_hub import snapshot_download

        ckpt_dir = snapshot_download(repo_id=self.repo, repo_type="model")
        device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model = ChatterboxMultilingualTTS.from_checkpoint(str(ckpt_dir) + "/", device)
        if hasattr(self.model, "to"):
            self.model.to(device)

    def synth(self, text: str, out_path: str, ref_audio: str | None = None, ref_text: str | None = None) -> None:
        import soundfile as sf

        wav = self.model.generate(
            text=text,
            language_id="ar",
            audio_prompt_path=ref_audio,
            temperature=0.8,
            cfg_weight=0.5,
            exaggeration=0.5,
        )
        sf.write(out_path, wav.squeeze(0).cpu().numpy(), self.model.sr)


class SudaneseChatterboxEngine(Engine):
    """Sudanese Chatterbox v0.1 (MuntasirElagami/sudanese-chatterbox), MIT.

    The repo ships only the T3 weights: it loads on top of stock ResembleAI/chatterbox and
    replaces model.t3, so it does not inherit the lahgtna S3Gen version conflict that blocks
    the other two Chatterbox fine-tunes. It clones from a 6-10 s reference clip; this adapter
    runs with no reference clip by default, so the voice is the base model's own. Any
    reference clip needs the speaker's consent, which is why none is committed here.
    """

    REPO = "MuntasirElagami/sudanese-chatterbox"
    WEIGHTS = "t3_mtl23ls_v2.safetensors"
    LANGUAGE = "sd"

    def __init__(self):
        self.info = EngineInfo(
            name="sudanese_chatterbox",
            model=self.REPO,
            licence="MIT",
            commercial_ok=True,
            dialects="Sudanese Arabic (Khartoum), language_id sd",
            source=f"https://huggingface.co/{self.REPO}",
        )
        self.model = None

    def load(self) -> None:
        import torch
        from chatterbox.mtl_tts import ChatterboxMultilingualTTS
        from huggingface_hub import hf_hub_download
        from safetensors.torch import load_file

        device = "cuda" if torch.cuda.is_available() else "cpu"
        model = ChatterboxMultilingualTTS.from_pretrained(device=device)
        weights = hf_hub_download(self.REPO, self.WEIGHTS)
        model.t3.load_state_dict(load_file(weights, device=device))
        model.t3.eval()
        self.model = model

    def synth(self, text: str, out_path: str, ref_audio: str | None = None, ref_text: str | None = None) -> None:
        import soundfile as sf

        options = dict(
            audio_prompt_path=ref_audio,
            exaggeration=0.5,
            temperature=0.8,
            cfg_weight=0.5,
        )
        try:
            wav = self.model.generate(text=text, language_id=self.LANGUAGE, **options)
        except (KeyError, ValueError) as exc:
            # The stock multilingual model does not know every language id. Say so loudly
            # rather than switching silently, then fall back to Arabic.
            print(f"warning: language_id '{self.LANGUAGE}' rejected ({exc}); falling back to 'ar'")
            wav = self.model.generate(text=text, language_id="ar", **options)
        sf.write(out_path, wav.squeeze(0).cpu().numpy(), self.model.sr)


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
    if name == "chatterbox_egy":
        return ChatterboxCheckpointEngine(
            "oddadmix/chatterbox-egyptian-v0", "chatterbox_egy", "Egyptian (Cairene)"
        )
    if name == "sudanese_chatterbox":
        return SudaneseChatterboxEngine()
    if name == "lahgtna_v1":
        return ChatterboxCheckpointEngine(
            "oddadmix/lahgtna-chatterbox-v1",
            "lahgtna_v1",
    "sudanese_chatterbox",
            "Egyptian, Saudi, Moroccan, Iraqi",
        )
    if name.startswith("tinyvoca_"):
        _, variant, gender = name.split("_", 2)
        return TinyVocaEngine(variant, gender)
    if name.startswith("edge_tts_"):
        return EdgeTTSEngine(name.rsplit("_", 1)[1])
    raise SystemExit(f"unknown engine: {name}")


ENGINE_NAMES = [
    "kemetone",
    "habibi_egy",
    "habibi_msa",
    "silma_v1",
    "chatterbox_v3",
    "chatterbox_egy",
    "lahgtna_v1",
    "tinyvoca_eg_female",
    "tinyvoca_eg_male",
    "tinyvoca_lv_female",
    "tinyvoca_lv_male",
    "edge_tts_female",
    "edge_tts_male",
    "xtts_v2",
    "mms_tts_ara",
]
