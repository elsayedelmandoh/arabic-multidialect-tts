#!/usr/bin/env python3
"""Generate notebook 08: the two MIT Chatterbox fine-tunes on the Egyptian lines."""
import json
import pathlib

REPO_URL = "https://github.com/elsayedelmandoh/arabic-multidialect-tts"


def md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": text.splitlines(keepends=True)}


def code(text):
    return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": text.splitlines(keepends=True)}


cells = [
    md(
        """# The two MIT Chatterbox fine-tunes on the Egyptian lines

Two Egyptian-capable models whose weights licence is MIT, so a client deliverable is allowed:
`oddadmix/chatterbox-egyptian-v0` (Egyptian) and `oddadmix/lahgtna-chatterbox-v1` (Egyptian, Saudi, Moroccan, Iraqi).

Both are Chatterbox multilingual fine-tunes, so they can clone a reference clip. This run uses **no reference clip**, which means each model speaks in its own default voice. That keeps the comparison about the model, not about a voice, and it avoids shipping a reference recording whose rights would need their own answer. A later run can pass a reference and compare.

Runtime: T4 GPU, `Runtime > Run all`, about 15 minutes including two model downloads."""
    ),
    md("## 1. Setup"),
    code(
        """!pip -q install chatterbox-tts faster-whisper soundfile 2>&1 | tail -2
!git clone -q https://github.com/elsayedelmandoh/arabic-multidialect-tts.git repo 2>/dev/null || (cd repo && git pull -q)
%cd repo
!ls data/testset.jsonl && python -c "import chatterbox, faster_whisper; print('deps ok')"
"""
    ),
    md(
        """## 2. Generate: chatterbox-egyptian-v0

12 Egyptian lines, one wav each, results appended after every clip so a dropped session keeps its work."""
    ),
    code(
        """!PYTHONPATH=src python -m ttsbench.run --engine chatterbox_egy --out runs/chatterbox_egy --varieties EGY
"""
    ),
    md("## 3. Generate: lahgtna-chatterbox-v1"),
    code(
        """!PYTHONPATH=src python -m ttsbench.run --engine lahgtna_v1 --out runs/lahgtna_v1 --varieties EGY
"""
    ),
    md(
        """## 4. Score both with the benchmark ASR

Same scorer as every other row: `faster-whisper small`, Arabic, diacritics and punctuation normalised. On a GPU the pass is `float16`; the CPU rows in the README used `int8`, and that difference is worth a footnote, not a different table."""
    ),
    code(
        """!PYTHONPATH=src python -m ttsbench.report --runs runs --out results --asr small --device cuda --compute-type float16
from pathlib import Path
print(Path("results/results.md").read_text())
"""
    ),
    md(
        """## 5. Listen before quoting a number

CER measures intelligibility as heard by an ASR model, not whether a voice is pleasant or actually Egyptian. Download `runs/*/wav/EGY-01.wav` and listen to one line from each before any of these numbers go near a client."""
    ),
    code(
        """import shutil
from pathlib import Path
for engine in ("chatterbox_egy", "lahgtna_v1"):
    src = Path("runs") / engine / "wav" / "EGY-01.wav"
    if src.exists():
        shutil.copy(src, f"/content/{engine}_EGY-01.wav")
        print("saved", f"/content/{engine}_EGY-01.wav")
"""
    ),
    md(
        f"""## 6. Put the numbers back

Send `results/results.md` and the two wav files back to the repository owner. The README table gains two rows, `docs/findings.md` gains one entry, and the caveat stays the same: twelve lines is not a benchmark. Repository: {REPO_URL}"""
    ),
]

notebook = {
    "cells": cells,
    "metadata": {
        "kernelspec": {"display_name": "Python 3", "name": "python3"},
        "language_info": {"name": "python"},
        "colab": {"provenance": [], "toc_visible": True},
    },
    "nbformat": 4,
    "nbformat_minor": 0,
}

out = pathlib.Path("notebooks/08_chatterbox_egyptian_colab.ipynb")
out.write_text(json.dumps(notebook, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", out)
