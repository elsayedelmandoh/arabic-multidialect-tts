"""Objective metrics for synthesised Arabic speech.

CER/WER come from an ASR transcript, so they measure intelligibility as heard by
that ASR model, not quality. The report always says which ASR model produced them.
"""
from __future__ import annotations

import re
import unicodedata

DIACRITICS = re.compile(r"[\u064B-\u0652\u0670\u06D6-\u06ED]")
TATWEEL = "\u0640"
ARABIC_LETTERS = re.compile(r"[^\u0621-\u064A\s]")


def normalise_arabic(text: str) -> str:
    """Lower-case the things that should not count as errors for Arabic ASR scoring."""
    text = unicodedata.normalize("NFC", text)
    text = DIACRITICS.sub("", text)
    text = text.replace(TATWEEL, "")
    text = ARABIC_LETTERS.sub(" ", text)
    text = re.sub(r"[إأآٱ]", "ا", text)
    text = text.replace("ى", "ي").replace("ؤ", "و").replace("ئ", "ي").replace("ة", "ه")
    return re.sub(r"\s+", " ", text).strip()


def _edit_distance(ref: list[str], hyp: list[str]) -> int:
    if not ref:
        return len(hyp)
    previous = list(range(len(hyp) + 1))
    for i, ref_item in enumerate(ref, start=1):
        current = [i]
        for j, hyp_item in enumerate(hyp, start=1):
            cost = 0 if ref_item == hyp_item else 1
            current.append(min(previous[j] + 1, current[j - 1] + 1, previous[j - 1] + cost))
        previous = current
    return previous[-1]


def cer(reference: str, hypothesis: str) -> float:
    ref = list(normalise_arabic(reference).replace(" ", ""))
    hyp = list(normalise_arabic(hypothesis).replace(" ", ""))
    if not ref:
        return 1.0 if hyp else 0.0
    return _edit_distance(ref, hyp) / len(ref)


def wer(reference: str, hypothesis: str) -> float:
    ref = normalise_arabic(reference).split()
    hyp = normalise_arabic(hypothesis).split()
    if not ref:
        return 1.0 if hyp else 0.0
    return _edit_distance(ref, hyp) / len(ref)


def audio_seconds(path: str) -> float:
    """Duration of a wav file, using the standard library so the harness runs without extras."""
    import wave

    try:
        with wave.open(path, "rb") as handle:
            return handle.getnframes() / float(handle.getframerate())
    except Exception:
        import soundfile as sf  # flac/mp3 and other formats

        info = sf.info(path)
        return float(info.frames) / float(info.samplerate)
