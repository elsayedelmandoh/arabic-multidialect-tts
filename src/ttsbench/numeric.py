"""A numeric-aware second reading of the same transcript.

A CER computed on raw ASR text punishes a voice for saying a number correctly: whisper
writes "450 ريالاً" where the reference says "أربعمئة وخمسين ريال", and the character
edit distance counts every letter of the number as an error. The harness normalisation
also deletes digits outright, so a correctly spoken price can score as a total loss. That
is a scoring artefact, not a synthesis fault, and it lands hardest on exactly the lines a
business voice agent speaks most.

`numeric_form` maps both sides to one shape before they are compared: Arabic number words
become their digits, an existing digit run stays as it is, and the percent phrase becomes
a percent sign. It is used beside the strict score, never instead of it, and the strict
score stays the figure that is quoted.
"""
from __future__ import annotations

import re
import unicodedata

DIACRITICS = re.compile(r"[\u064B-\u0652\u0670\u06D6-\u06ED]")
ARABIC_INDIC = str.maketrans("\u0660\u0661\u0662\u0663\u0664\u0665\u0666\u0667\u0668\u0669", "0123456789")
PUNCT = re.compile(r"[،.:؛؟!,;?\"'()\[\]«»]")

ONES = {
    "صفر": 0, "واحد": 1, "واحده": 1, "اثنين": 2, "اثنان": 2, "اثنتين": 2, "ثنتين": 2,
    "ثلاث": 3, "ثلاثه": 3, "اربع": 4, "اربعه": 4, "خمس": 5, "خمسه": 5, "ست": 6, "سته": 6,
    "سبع": 7, "سبعه": 7, "ثماني": 8, "ثمانيه": 8, "تسع": 9, "تسعه": 9,
}
TEENS = {
    "عشره": 10, "عشر": 10, "احدعشر": 11, "اثناعشر": 12, "ثلاثهعشر": 13, "اربعهعشر": 14,
    "خمسهعشر": 15, "ستهعشر": 16, "سبعهعشر": 17, "ثمانيهعشر": 18, "تسعهعشر": 19,
}
TENS = {
    "عشرين": 20, "عشرون": 20, "ثلاثين": 30, "ثلاثون": 30, "اربعين": 40, "اربعون": 40,
    "خمسين": 50, "خمسون": 50, "ستين": 60, "ستون": 60, "سبعين": 70, "سبعون": 70,
    "ثمانين": 80, "ثمانون": 80, "تسعين": 90, "تسعون": 90,
}
HUNDRED_WORDS = ("مئه", "مائه", "مايه", "ميه")
HUNDRED = {"مئه": 100, "مائه": 100, "مايه": 100, "ميه": 100,
           "مئتين": 200, "مائتين": 200, "ميتين": 200, "مئتان": 200}
SCALES = {"الف": 1000, "الاف": 3000, "مليون": 1000000}
PERCENT = {"بالميه", "بالمئه", "بالمائه", "فيالميه", "فيالمئه", "بالمييه"}
DIGITS = re.compile(r"[0-9]+")


def _fold(text: str) -> str:
    """Fold Arabic for comparison without deleting digits, unlike metrics.normalise_arabic."""
    text = unicodedata.normalize("NFC", text).translate(ARABIC_INDIC)
    text = DIACRITICS.sub("", text).replace("\u0640", "")
    text = re.sub(r"[إأآٱ]", "ا", text)
    text = text.replace("ى", "ي").replace("ؤ", "و").replace("ئ", "ي").replace("ة", "ه")
    text = text.replace("%", " % ")
    text = PUNCT.sub(" ", text)
    return re.sub(r"\s+", " ", text).strip()


def _token_value(token: str) -> int | None:
    # A conjunctive waw glues onto the number: وخمسين is "and fifty".
    if token.startswith("و") and len(token) > 2 and _token_value(token[1:]) is not None:
        return _token_value(token[1:])
    if token in ONES:
        return ONES[token]
    if token in TEENS:
        return TEENS[token]
    if token in TENS:
        return TENS[token]
    if token in HUNDRED:
        return HUNDRED[token]
    if token in SCALES:
        return SCALES[token]
    # One joined word: اربعمئه, خمسميه, ثلاثمائه ...
    for word in HUNDRED_WORDS:
        if token.endswith(word) and token[: -len(word)] in ONES:
            return ONES[token[: -len(word)]] * 100
    return None


def numeric_form(text: str) -> str:
    """Map Arabic number words to digits, keep digit runs, turn the percent phrase into %."""
    out: list[str] = []
    total = current = 0
    run = False

    def flush() -> None:
        nonlocal total, current, run
        if run:
            out.append(str(total + current))
        total = current = 0
        run = False

    for token in _fold(text).split(" "):
        if not token:
            continue
        if token in PERCENT:
            flush()
            out.append("%")
            continue
        if DIGITS.fullmatch(token):
            flush()
            out.append(token.lstrip("0") or "0")
            continue
        value = _token_value(token)
        if value is None:
            flush()
            out.append(token)
            continue
        run = True
        if value >= 1000:
            total += (current or 1) * value
            current = 0
        else:
            current += value
    flush()
    return "".join(out)


def cer_numeric(reference: str, hypothesis: str, edit_distance) -> float:
    """CER over the numeric form of both sides; pass ttsbench.metrics._edit_distance."""
    ref = list(numeric_form(reference))
    hyp = list(numeric_form(hypothesis))
    if not ref:
        return 1.0 if hyp else 0.0
    return edit_distance(ref, hyp) / len(ref)
