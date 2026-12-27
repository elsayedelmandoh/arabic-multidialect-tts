"""Say isolated letters as their names.

A line that spells a name out loud - "ع، ب، د، ا، ل، ل، ه" - is ordinary speech for a voice
agent and it is not what a TTS front end can read: an isolated letter has no vowels, so the
model guesses, and the result is not the letter. The measured case is `SAU-26-19`: the voice
produced something the scorer heard as "إي لأ لأ", 0.2727 CER, and the same voice given
"عين، باء، دال، ألف، لام، لام، هاء" produced the letters.

`expand_isolated_letters` rewrites every single-letter Arabic token as its spoken name, from
the table below, leaving every other token exactly as it is. It runs before synthesis, and the
text that was sent is stored beside the text it came from so a score can always be traced to
what the engine was actually given.
"""
from __future__ import annotations

import re

# The spoken name of each Arabic letter, as a Saudi or Sudanese speaker says it when spelling.
LETTER_NAMES: dict[str, str] = {
    "ا": "ألف", "أ": "ألف", "إ": "ألف", "آ": "ألف", "ٱ": "ألف",
    "ب": "باء", "ت": "تاء", "ث": "ثاء", "ج": "جيم", "ح": "حاء", "خ": "خاء",
    "د": "دال", "ذ": "ذال", "ر": "راء", "ز": "زاي", "س": "سين", "ش": "شين",
    "ص": "صاد", "ض": "ضاد", "ط": "طاء", "ظ": "ظاء", "ع": "عين", "غ": "غين",
    "ف": "فاء", "ق": "قاف", "ك": "كاف", "ل": "لام", "م": "ميم", "ن": "نون",
    "ه": "هاء", "و": "واو", "ي": "ياء", "ى": "ألف مقصورة", "ة": "تاء مربوطة",
    "ء": "همزة", "ئ": "همزة على ياء", "ؤ": "همزة على واو",
}

# A token that is exactly one letter, with any punctuation that was attached to it kept.
TOKEN = re.compile(r"^([^\w\u0621-\u064A]*)([\u0621-\u064A])([^\w\u0621-\u064A]*)$")


def expand_isolated_letters(text: str, pause: bool = False) -> str:
    """Replace every single-letter Arabic token with its spoken name, keeping punctuation.

    With `pause`, the separator after each name becomes a full stop, which the front end reads
    as a sentence break and therefore a short silence: a person spelling a name says the letters
    one at a time, and a comma alone leaves the engine running them together.
    """
    out = []
    for token in text.split(" "):
        match = TOKEN.match(token)
        if match:
            lead, letter, trail = match.groups()
            name = LETTER_NAMES.get(letter)
            if name:
                if pause:
                    out.append(f"{lead}{name}{trail.replace('،', '.') or '.'}")
                else:
                    out.append(f"{lead}{name}{trail}")
                continue
        out.append(token)
    return " ".join(out)


def count_expanded(text: str) -> int:
    """How many tokens `expand_isolated_letters` would rewrite, for a record to carry."""
    return sum(1 for token in text.split(" ") if (m := TOKEN.match(token)) and LETTER_NAMES.get(m.group(2)))
