"""Arabic multi-dialect TTS benchmark: shared helpers."""
from .testset import load_testset, group_by_variety
from .metrics import normalise_arabic, cer, wer, audio_seconds

__all__ = ["load_testset", "group_by_variety", "normalise_arabic", "cer", "wer", "audio_seconds"]
