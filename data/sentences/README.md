# Per-dialect demo sentences

Four beats, the same four in every dialect, so a listener comparing two files is comparing the same kind of sentence rather than two different tasks:

1. **Greeting** - hello, how are you, what is going on with you.
2. **Work and a plan for the day** - where I am, what is happening, what you need to do.
3. **Weather and the evening** - what the day is like, what to expect later.
4. **Thanks and goodbye** - thank you, see you, goodbye.

Rules:

- **The dialect, not MSA.** A sentence that any Arabic speaker would read as fusha proves nothing about a dialect model. Use the words people actually say in that city.
- 5 to 20 words, Arabic script only, no digits and no Latin.
- Written by hand for these evaluations, not copied from a corpus, so there is no licence question about the text.
- One line per beat, no numbering in the file itself.

Files:

- `sudanese.txt` - Sudanese Arabic (Khartoum), written for the `MuntasirElagami/sudanese-chatterbox` evaluation.
- `../testset_sudanese.jsonl` - the same four lines in the harness record shape, so a run needs no special case.
- `msa_business.txt`, `levantine_business.txt`, `emirati_business.txt` - the six-beat business pack for those dialects, committed before generation with their CER fields empty.
