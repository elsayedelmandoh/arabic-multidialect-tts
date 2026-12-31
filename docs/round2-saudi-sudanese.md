# Round 2: Najdi Saudi and Sudanese on 26 fixed lines

The six-line business sets in [sample-pack.md](sample-pack.md) answered one question: does an engine run, and does it
fall over. They could not answer the question that came next, which was whether the two candidate alternatives are
real options and what number to put beside each. Six lines is enough to catch a broken model and not enough to rank
two working ones, because one unusual line moves a six-line mean by several points.

So this round built a new, larger, fixed set for the two dialects and ran it. The six-line sets stay exactly as they
were, as history; nothing here rewrites them.

## The set

Two files, 26 lines each, the same beats in both so line N is the same job in both varieties:

| Set | File | Lines | Text licence |
|---|---|---|---|
| Saudi round 2 | `data/testset_saudi_26.jsonl` | 26 | written for this evaluation, no corpus text |
| Sudanese round 2 | `data/testset_sudanese_26.jsonl` | 26 | written for this evaluation, no corpus text |

The beats are the moves a business voice agent actually makes: greeting, offer of help, naming the service, asking for
an order number, confirming a request, a slot, a delivery window, a total with delivery, a discount with a deadline, a
branch with a landmark, an invoice, a diagnostic question, an apology, an escalation with a timeframe, a refund, name
and number, two districts, a name spelled letter by letter, sizes, a return policy, tracking, thanks for waiting, two
closing lines, and one deliberately long complaint sentence as line 26. That long line exists because the six-line
sets' weakest line was always their longest, and a set that never asks for a long sentence is not testing the thing
that breaks.

**What the set does not have: a native speaker's sign-off.** The beats were written in the register of the existing
six-beat sets, and the Saudi and Sudanese word choices are the author's. A Saudi and a Sudanese reviewer have not
checked them. That is the first caveat on every number below, because a line that no native speaker would say is a
line an engine cannot be blamed for failing.

## The engines

| Engine | Parameters | Licence (weights artefact) | Voice | Runs on |
|---|---|---|---|---|
| `Messam174/tiny-voca-arabic-TTS-saudi` | 4.53M | Apache-2.0 | one Saudi male voice (`a000`), continued from tiny-voca-arabic on 2.86 h of one speaker | CPU |
| `oddadmix/tiny-voca-neural-saudi-code-switching` | 5.73M | Apache-2.0 | `sacs_female` / `sacs_male`, trained from scratch on 140 h of synthetic speech | CPU |
| `NAMAA-Space/NAMAA-Saudi-TTS` v1 | chatterbox T3 | MIT | no speaker artefact published: chatterbox's default speaker, NAMAA's prosody | GPU |
| `MuntasirElagami/sudanese-chatterbox` | chatterbox T3 | MIT | clones from a 6-10 s clip; four Sudanese clips ship with the repo | GPU |

**One model is deliberately absent.** `NAMAA-Space/NAMAA-Saudi-TTS-V2` is the newer NAMAA checkpoint, 4.2k downloads,
an F5-TTS fine-tune, and its samples are the best of anything in this file. Its weights artefact is
`cc-by-nc-sa-4.0`. Non-commercial is not a client option, so it is not measured and not recommended, however good it
sounds.

## What was run

Five configurations over the Saudi set, chosen to separate the engine from the settings:

1. `a000` on the card's release settings: pitch smoothing 5, case endings off, no post-filter.
2. `a000` plus the card's denoise post-filter, which exists because the source recordings carried 6-12 kHz hiss the
   model learned.
3. `a000` at speed 0.9, because a business line delivered too fast is a line a caller asks to repeat.
4. and 5. the two `sacs` voices, a different engine family with an explicit Saudi front end: no case endings, ق read
   as g in everyday words, a Saudi lexicon.

Every run is 26 clips, 24 kHz mono, scored in one ASR pass: `faster-whisper small`, Arabic, beam 5, int8 on CPU, the
same scorer as every other row in this repository.

## The numbers

| Configuration | Mean CER (strict) | Mean CER (numeric-aware) | Median | Worst line | Lines over 25% | Audio |
|---|---|---|---|---|---|---|
| `a000`, release settings | 5.17% | 2.39% | 0.00% | 33.33% SAU-26-09 | 2 | 107.0 s |
| `a000` + denoise | 4.94% | 2.87% | 0.00% | 33.33% SAU-26-09 | 2 | 107.0 s |
| `a000`, speed 0.9 | 4.14% | 3.02% | 0.00% | 35.71% SAU-26-09 | 2 | 118.3 s |
| `sacs_female` | 6.09% | 4.35% | 2.70% | 28.57% SAU-26-09 | 2 | 113.4 s |
| `sacs_male` | 9.39% | 7.15% | 7.89% | 33.33% SAU-26-09 | 1 | 119.1 s |

**Which figure to quote: the strict one, and the spread beside it.** Both readings are of the same audio, they
disagree on four of the 26 lines, and the strict one is the one that will not flatter the model. The reason they
disagree is a scoring artefact, not a synthesis difference, and it is worth its own section below.

**The best Saudi result in this round is `a000` at 5.17% strict, 2.39% numeric, worst line 33.33%.** That is a
sentence about one voice on 26 lines, not about the dialect.

## Per line, the two configurations that matter

`a000` on the release settings:

| Line | Beat | Strict CER | Numeric CER | What the ASR heard |
|---|---|---|---|---|
| SAU-26-01 | opening/greeting | 0.0000 | 0.0000 | هلّا والله حيّاك الله |
| SAU-26-02 | opening/offer | 0.0000 | 0.0000 | وش أقدر أساعدك فيه اليوم |
| SAU-26-03 | opening/identify | 0.0000 | 0.0000 | مساء الخير، معك خدمة العملاء. |
| SAU-26-04 | intent/order-id | 0.0000 | 0.0000 | عطني رقم طلبك وأنا أشيك عليه الحين |
| SAU-26-05 | confirmation/registered | 0.0000 | 0.0000 | تم سجل تطلبك وبيوصلك تأكيد على الجوال |
| SAU-26-06 | confirmation/received | 0.0000 | 0.0000 | طلبك وصلنا وبنجهزه لك اليوم إن شاء الله |
| SAU-26-07 | scheduling/slot | 0.0000 | 0.0000 | الموعد المتاح بكرة الساعة عشر الصبح يناسبك |
| SAU-26-08 | scheduling/window | 0.0000 | 0.0000 | التوصيل ياخذ من ثلاث إلى خمس أيام عمل |
| SAU-26-09 | money/total | 0.3333 | 0.0312 | المبلغ الإجمالي 450 ريالاً شامل التوصيل |
| SAU-26-10 | money/discount | 0.2391 | 0.0000 | عندنا خصم 20% على الطلب الثاني  ينتهي آخر الشهر |
| SAU-26-11 | place/branch | 0.0000 | 0.0000 | أقرب فرعلنا على طريق الملك عبد الله جنب الصراف |
| SAU-26-12 | admin/invoice | 0.0000 | 0.0000 | الفاتورة تنزل على إيميلك بعد ما نخلص الطلب |
| SAU-26-13 | diagnosis/since-when | 0.0000 | 0.0000 | المشكلة بدت معك من متى أبي أعرف التفاصيل |
| SAU-26-14 | service/apology | 0.0192 | 0.0192 | أعتذر عن التأخير  هذا مول مستوى اللين قدمه  وأنا بشوف لك حل الحين |
| SAU-26-15 | service/escalation | 0.0000 | 0.0000 | ما أقدر أعدل الطلب بنفسي بحوله للمسؤول  وبيرجعلك خلال ساعة |
| SAU-26-16 | money/refund | 0.0222 | 0.0238 | المبلغ يرجع لحسابك خلال خمسة أيام عمل وما تحتاج تسوي شيء. |
| SAU-26-17 | identity/name-phone | 0.0000 | 0.0000 | اسمك الكامل لو سمحت ورقم جوالك عشان نتواصل معك |
| SAU-26-18 | place/districts | 0.0732 | 0.0732 | تقصد حي النرجس والنخيل  الإثنين عندنا في الرياب |
| SAU-26-19 | identity/spelling | 0.2727 | 0.2727 | الاسم ينكتب  إيه لا لا  صح كذا |
| SAU-26-20 | product/sizes | 0.0000 | 0.0000 | المقاسات المتوفرة صغير ووسط وكبير وأنا أشيك لك على الكبير |
| SAU-26-21 | policy/returns | 0.1818 | 0.0000 | تقدر ترجع الطلب خلال 14 يوم بشرط تجيب الفاتورة |
| SAU-26-22 | logistics/tracking | 0.0541 | 0.0541 | طلبوا كان شحن أمس ورقم التتبع بيوصلك على الواتس |
| SAU-26-23 | service/thanks-wait | 0.0526 | 0.0526 | شكرا على امتظارك وأعتذر مرة ثانية على الإزعاد |
| SAU-26-24 | closing/available | 0.0333 | 0.0333 | يوطيك العافية وأي شي تحتاجه أنا حاضر |
| SAU-26-25 | closing/goodbye | 0.0500 | 0.0500 | سلامك الله ونشوفك على خير |
| SAU-26-26 | stress/long | 0.0119 | 0.0119 | أنا طلبت الجهاز يوم الأحد ودفعت المبلغ كامل وإلى الآن ما وصلتني أي رسالة وأبي أعرف الطلب وصل لوين بالضبط |

`sacs_female`:

| Line | Beat | Strict CER | Numeric CER | What the ASR heard |
|---|---|---|---|---|
| SAU-26-01 | opening/greeting | 0.0000 | 0.0000 | هلا والله حياك الله |
| SAU-26-02 | opening/offer | 0.0000 | 0.0000 | وش أقدر أساعدك فيه اليوم |
| SAU-26-03 | opening/identify | 0.0000 | 0.0000 | مساء الخير  معك خدمة العملاء |
| SAU-26-04 | intent/order-id | 0.2143 | 0.2143 | أعطني رجم طلبك ونقشيك عليها الحين |
| SAU-26-05 | confirmation/registered | 0.0323 | 0.0323 | تمسجل طلبك  وبيوصلك تأكيد على الجوال |
| SAU-26-06 | confirmation/received | 0.0625 | 0.0625 | طلبكوا صلنا وبنجهزلك اليوم إن شاء الله |
| SAU-26-07 | scheduling/slot | 0.0278 | 0.0286 | الموعد المتاح بكرة الساعة عشر الصباح  يناسبك |
| SAU-26-08 | scheduling/window | 0.0000 | 0.0000 | التوصيل ياخذ من ثلاث إلى خمس أيام عمل |
| SAU-26-09 | money/total | 0.2857 | 0.0938 | المبلغ الإجمالي 400 و 50 ريال شامل التوصيل |
| SAU-26-10 | money/discount | 0.2391 | 0.0000 | عندنا خصم 20% على الطلب الثاني  ينتهي آخر الشهر |
| SAU-26-11 | place/branch | 0.0000 | 0.0000 | أقرب فرع لنا على طريق الملك عبدالله  جنب الصراف |
| SAU-26-12 | admin/invoice | 0.0000 | 0.0000 | الفاتورة تنزل على إيميلك بعد ما نخلص الطلب |
| SAU-26-13 | diagnosis/since-when | 0.0000 | 0.0000 | المشكلة بدت معك من متى أبي أعرف التفاصيل |
| SAU-26-14 | service/apology | 0.0769 | 0.0769 | أعتذر عن التأخير  هذا ملمستوى اللي نقدمه  ونبشوف لك حل الحين |
| SAU-26-15 | service/escalation | 0.1042 | 0.1042 | ما أقدر عادل الطلب نفسي بحول للمسأول وبيرجعلك خلال ساعة |
| SAU-26-16 | money/refund | 0.0000 | 0.0000 | المبلغ يرجع لحسابك خلال خمسة ايام عمل  وما تحتاج تسوي شي |
| SAU-26-17 | identity/name-phone | 0.0263 | 0.0263 | اسمك الكامل لو سمحت ورجم جوالك عشان نتواصل معك |
| SAU-26-18 | place/districts | 0.0732 | 0.0732 | تكصد حين نرجس ولا النخيل  الأثنين عندنا في الرياض |
| SAU-26-19 | identity/spelling | 0.2727 | 0.2727 | الأاسمين كتباع  الصح كذا |
| SAU-26-20 | product/sizes | 0.0625 | 0.0625 | المجاسات المتوفرة صغير ووسط وكبير  ونأشيكلك على الكبير |
| SAU-26-21 | policy/returns | 0.0227 | 0.0000 | تقدر ترجع الطلب خلال أربع عشر يوم  بشرط تجيب الفاتورة |
| SAU-26-22 | logistics/tracking | 0.0270 | 0.0270 | طلبك ان شحن أمس ورجم التتبع بيوصلك على الواتس |
| SAU-26-23 | service/thanks-wait | 0.0000 | 0.0000 | شكرا على انتظارك  واعتذر مرة ثانية على الإزعاج |
| SAU-26-24 | closing/available | 0.0333 | 0.0333 | يعطيك العافية  و أي شي تحتاج أنا حاضر |
| SAU-26-25 | closing/goodbye | 0.0000 | 0.0000 | سلمك الله ونشوفك على خير |
| SAU-26-26 | stress/long | 0.0238 | 0.0238 | أنا طلبت الجهاز يوم الأحد ودفعت المبلغ كامل  و إلى الآن ما وصلتني أي رسالة  وبأعرف الطلب وصلوين بالضبط |

## The worst lines, and what each one actually is

**Line 09, the total price.** The strict score calls it 33.33% for four of the five configurations and it is not a
synthesis failure. The voice said "أربعمئة وخمسين" correctly; whisper wrote "450 ريالاً"; `normalise_arabic` deletes
digits, so every letter of the number counted as a deletion. Under the numeric-aware reading the same audio scores
0.0312, and what is left is the accusative alef in "ريالاً". Line 10, the discount, is the same story: "عشرين بالمية"
came back as "20%", strict 0.2391, numeric 0.0000.

**Line 21, the return window.** Same artefact, opposite direction: whisper wrote "14" where the reference says
"أربعة عشر", strict 0.1818, numeric 0.0000.

**Line 19, the name spelled letter by letter.** This one is real. Whisper heard "إيه لا لا" where the text says
ع، ب، د، ا، ل، ل، ه, and every configuration lands between 0.2273 and 0.3182 on it. Spelling a name out loud is a
normal thing for a voice agent to be asked to do and none of these four voices survives it. Whether the voice reads
isolated letters badly or the ASR cannot hear isolated letters is not separable from CER alone; a listener has to say,
and that is a listening-round item.

**Line 04 on `sacs`.** "عطني رقم طلبك" came back as "أعطني رجم طلبك". That is not noise: `sacs` reads ق as g, which
is what a Saudi speaker does, and an MSA ASR writes that g as ج. The more authentically Saudi the pronunciation, the
worse this scorer likes it.

## Saying letters as their names

Line 19 asks a voice to spell a name: `ع، ب، د، ا، ل، ل، ه`. An isolated Arabic letter carries no vowel, so a TTS
front end has nothing to read and guesses. The fix is not a better engine, it is the text: spell the letters the way a
person says them out loud.

`src/ttsbench/letters.py` now does that in the normaliser, from a table in the code rather than by hand on one line:
every token that is a single Arabic letter becomes its spoken name (`ع` becomes عين, `ه` becomes هاء) and every other
token is left exactly as it is. `scripts/round2_synth.py --expand-letters` applies it before synthesis and stores the
text it actually sent beside the text it came from, so a score can always be traced to what the engine was given.

Measured on the same voice and the same line, through the normal path:

| Line 19 | Text sent | CER | Numeric-aware | What the ASR heard |
|---|---|---|---|---|
| Before | `الاسم ينكتب: ع، ب، د، ا، ل، ل، ه. صح كذا؟` | **0.2727** | 0.2727 | الاسم ينكتب إيه لا لا صح كذا |
| After | `الاسم ينكتب: عين، باء، دال، ألف، لام، لام، هاء. صح كذا؟` | **0.0833** | 0.0811 | الاسم ينكتب عين بأدال ألف لام لام ه. صح كذا |

A 69.5% cut on the line, and the residual is the recogniser's own slip on "باء دال". The before and after are both in
`docs/results/round2_scores.json`, under `tv_saudi_a000` and `tv_saudi_a000_letternames`, and the after clip is
`docs/results/round2_letternames_SAU-26-19.mp3`. The after row is scored against the text it sent, which is the honest
comparison: "did the voice say what it was asked to say". The original line and its original score stay in the record,
and no other line changed: `expand_isolated_letters` is a no-op on all 25 of them, checked in `tests/test_letters.py`.

### Four ways to say it better, and what each one did

The names rule is the current one and its number stands. These are measured variants of the same line, same scorer,
scored against the text each one sent:

| Variant | What changed | CER | Numeric-aware |
|---|---|---|---|
| Before | isolated letters | 0.2727 | 0.2727 |
| **Names (current rule)** | letters written as names, commas kept | **0.0833** | 0.0811 |
| **Names + pause** | a full stop after each name, so the front end breaks the sentence and inserts a silence | **0.0556** | 0.0541 |
| Names, slower (speed 0.9) | the a000 voice at 0.9 | 0.1667 | 0.1622 |
| Names, other voice | `sacs_female` on the same text | 0.1389 | 0.1351 |
| Names + pause, slower | both changes together | 0.1111 | 0.1081 |

**The pause is the only change that helped**, and it helped a lot: 0.2727 to 0.0556, an 80% cut, with the ASR hearing
all seven letter names. Slowing the rate made it worse (0.1667), the other Saudi voice made it worse (0.1389), and
combining the pause with the slower rate made it worse than the pause alone (0.1111). A short silence between letters
is what a person does when spelling a name; everything else here was noise.

Clips: `docs/results/round2_letternames_pause_SAU-26-19.mp3` and
`docs/results/round2_letternames_SAU-26-19.mp3`. Rows: `letternames_pause`, `tv_saudi_a000_letternames`,
`letternames_slow`, `letternames_sacs_female`, `letternames_pause_slow` in `docs/results/round2_scores.json`.

**What this does not settle.** Whether the voice or the recogniser was at fault on the original line. What it does show
is that the input form was a large part of it, and that a voice agent asked to spell a name should be given the letters
as names.

## The measurement change: a numeric-aware second reading

A CER on raw ASR text punishes a voice for saying a number correctly. It cost 0.08 on the mean here, on two lines
that a client would read as "the price line is broken". So `src/ttsbench/numeric.py` maps both sides to one shape
before comparing: Arabic number words become digits, an existing digit run stays as it is, and the percent phrase
becomes a percent sign. It is used beside the strict score, never instead of it.

**Which figure is published: the strict one**, for the same reason the pack quotes the highest of its four
measurements. The numeric reading travels next to it so a reader can see how much of a given number is the scorer
rather than the voice. Four of 26 lines move between the two readings, and every one of them is a line with a number
in it.

## What improved quality, and what did not

The brief was to aim for the best quality reachable rather than the first thing that runs, so the honest record is
what each change did to the number, including the changes that did nothing:

- **Denoise made the strict score better and the numeric score worse** (0.0494 against 0.0517 strict; 0.0287 against
  0.0239 numeric). The two readings disagree about it, so it is not a win to claim. It stays available as a config and
  is not the recommended one.
- **Slowing to speed 0.9 gave the best strict mean of the five (0.0414) and a worse numeric mean (0.0302), and it
  introduced an error the baseline did not have**: line 04 came back as "حطني رقم طلبك" instead of "عطني". A lower
  mean with a new wrong word in it is not an improvement, and this is exactly why the per-line column is published
  beside the mean.
- **The second engine family did not beat the first** on this ASR: `sacs_female` 6.09% strict against `a000` 5.17%.
  But `sacs` is the one with an explicit Saudi phonology layer, and the ASR penalises it for using it (line 04 above).
  So this comparison says "whisper prefers the MSA-leaning voice", which is not the same statement as "the MSA-leaning
  voice sounds better to a Saudi caller". CER cannot separate those two, and this round does not pretend it can.
- **What did survive every reading**: the plain release configuration of `a000`. No post-filter, no pacing change, no
  second engine. The cheapest configuration in the round is the one that held up.

## What is not established

- **`a000`'s voice.** One Saudi speaker, prepared from public YouTube narration, licence Apache-2.0 on the weights.
  Nothing in the artefact states that the speaker consented to their voice being used as a TTS voice. Licence
  clearance and voice provenance are two different questions, and this one is not answered.
- **`sacs`'s voices.** Trained from scratch on synthetic speech generated with closed-source models, so no real
  person is in the chain and no real person's voice is reproduced. That is the cleanest provenance of anything in this
  round, and it is also the row the ASR likes least.
- **CER is not authenticity.** Every number here is a statement about what one ASR heard. A voice can be perfectly
  intelligible and sound nothing like a Saudi caller; nothing in this file measures that.
- **One ASR, one size.** `faster-whisper small` is the repository's scorer for comparability. The large-v3
  cross-check that bounds it was run later on the 26-line GPU set, not on these CPU lines; there it halves the Saudi
  figure. See the Kaggle cross-check at the end of this file.
- **One voice per engine.** `a000` is a single speaker. Nothing here says anything about other Saudi speakers, and 26
  lines is not a benchmark across a population.
- **The lines are unreviewed** by a native speaker of either variety, as stated above.

## Sudanese: why the CPU round has no number for it

The only permissively licensed Sudanese engine is `MuntasirElagami/sudanese-chatterbox`, MIT, a T3 fine-tune on 4.7 h
of openly licensed Sudanese speech. Its T3 weights are 2.14 GB fp32 before the vocoder, and the machine that ran the
CPU round has 2 GB of RAM and no GPU. It does not fit, and a number invented on a machine that cannot run the engine
would be worse than no number.

The only Sudanese model that does fit on a CPU is `bashiralsuty/speecht5_tts_clartts_ar_sudanese`, and its licence is
**CC-BY-NC-4.0**: non-commercial. A row measured on it would not be a client option, so it was not run either.

So Sudanese goes to a GPU: [notebook 09](../notebooks/09_round2_saudi_sudanese_colab.ipynb) runs the same 26 Sudanese
lines, on the same scorer, with the four Sudanese reference clips the model ships compared against each other on six
lines before the winner runs the full set. That A/B matters because the four clips are four different speakers, and the
dialect you hear is partly the voice you clone.

**What the publisher's own benchmark says in the meantime**, quoted as theirs and not as a measurement of this
project: on 50 Sudanese sentences in 4 real voices, their fine-tune scores 0.264 Whisper CER, and **real Sudanese human
speech scores 0.126 under the same method**. The second figure is the useful one for a client conversation: more than
half of any Sudanese CER under this scorer is the ASR's gap on the dialect, not the voice's.

## The GPU attempt: what ran, what broke, what is not yet known

The Sudanese number needs a GPU, so the round was taken to one: Colab, a free T4 runtime, notebook 09 opened straight
from this branch. What happened, in order:

1. The runtime connected and `nvidia-smi` reported `Tesla T4`. The repository cloned and the scripts were present.
2. `pip install chatterbox-tts faster-whisper soundfile` ran.
3. The first synthesis command, `round2_synth.py --config sudanese_default --testset data/testset_sudanese_26.jsonl
   --limit 6`, exited with status 1, and the notebook stopped there.

The error as the notebook reported it:

```
CalledProcessError: Command '['/usr/bin/python3', 'scripts/round2_synth.py', '--config',
'sudanese_default', '--testset', 'data/testset_sudanese_26.jsonl', '--limit', '6']'
returned non-zero exit status 1.
```

**The cause, once the notebook was made to show it.** The first run's output hid the child's stderr. A second run,
with the install wrapped in a probe that imports `chatterbox` before any synthesis, printed it:

```
RuntimeError: operator torchvision::nms does not exist
    from transformers import LlamaModel, LlamaConfig, GPT2Config, GPT2Model
ModuleNotFoundError: Could not import module 'LlamaModel'. Are this object's requirements defined correctly?
```

Two faults, both from the dependency pins in `chatterbox-tts` 0.1.7:

1. It pins `torch==2.6.0` and `torchaudio==2.6.0` and says nothing about `torchvision`, so the image's torchvision is
   left built against a different torch and every import after it dies on `torchvision::nms`.
2. It pins `transformers==5.2.0`, and in that release `from transformers import LlamaModel` no longer resolves, which
   is the import chatterbox's T3 code does.

**The fix, and it is pinned in the notebook.** The PyPI metadata shows `chatterbox-tts` 0.1.6 is the last release that
pins `transformers==4.46.3`, where that import works. Notebook 09 now installs `torch==2.6.0`, `torchaudio==2.6.0`,
`torchvision==0.21.0` (the torchvision that belongs to that torch) and `chatterbox-tts==0.1.6`, and probes
`from chatterbox.mtl_tts import ChatterboxMultilingualTTS` before any synthesis runs.

**What the fixed run got through, and where it stopped next.** With the pins above, the T4 run cleared the import
probe (`imports ok 2.6.0+cu124 0.21.0+cu124 5.2.0`), synthesised the five Sudanese configurations on six lines each,
and then failed in the scoring step:

```
CalledProcessError: Command '['/usr/bin/python3', 'scripts/round2_score.py', '--no-mp3', '--configs',
'sudanese_default,sudanese_spk05,sudanese_spk08,sudanese_spk09,sudanese_spk12']' returned non-zero exit status 1.
```

So **the synthesis works on a GPU and the scorer does not**, in that image. The scorer's own stderr was again not
captured, so the reason is not established; the pip log of the same run carried `ERROR: Failed to build 'numpy' when
getting requirements to build wheel`, which points at a numpy/ctranslate2 problem in the runtime rather than at the
clips. That is a candidate, not a finding.

Two things are now true in the notebook and the repo: the scoring call can no longer abort the run (a scorer failure
prints and the notebook continues), and the run writes `round2_gpu_report.txt` with the per-config means so the numbers
can be read as text instead of being downloaded as JSON.

**Still outstanding.** Reading the A/B table, running the two full 26-line sets, scoring them, and getting the audio and
the numbers into this repository. Until that happens there is no Sudanese number of ours, and the publisher's 0.264
remains the only figure, labelled as theirs.

**What this does not change.** At this point in the record there was no Sudanese number of ours, in this file or
anywhere else in the repository. **The figure is given later in this file**: the 26-line GPU round below records it,
and the Kaggle `large-v3` cross-check after that re-scores it. The publisher's 0.264 was the only figure at that point,
and it is labelled as theirs. The CPU round is unaffected, and every Saudi number above stands as measured.

## Reproduce

```bash
# the Saudi round, CPU only, about two minutes a configuration
PYTHONPATH=src python3 scripts/round2_synth.py --config tv_saudi_a000 --testset data/testset_saudi_26.jsonl
PYTHONPATH=src python3 scripts/round2_score.py --run-root runs/round2 --out docs/results

# the configurations compared above
for c in tv_saudi_a000_dn tv_saudi_a000_slow tv_saudi_sacs_female tv_saudi_sacs_male; do
  PYTHONPATH=src python3 scripts/round2_synth.py --config $c --testset data/testset_saudi_26.jsonl
done
```

The model snapshots are not in the repository. `TV_SAUDI_A000` and `TV_SAUDI_SACS` point at their local directories;
both are public Hugging Face repos named in the engines table.

## What comes next

1. Run notebook 09: the Sudanese 26 lines and NAMAA v1 on the Saudi 26, same scorer, so the two dialects finally sit
   on one set.
2. A listening round on the 26 lines, blind, at least one Saudi and one Sudanese listener. CER cannot say whether a
   voice sounds like the dialect it claims, and line 19 shows a real failure that only listening can attribute.
3. A native review of the lines themselves, so a failure can be pinned on the engine rather than the sentence.
4. A larger-ASR cross-check on the winning CPU configuration, `a000`, to bound the scorer the way the pack does. Both
   are done, at the end of this file.

## GPU round (T4 Colab runtime) — failure recorded, no numbers

Attempted 2026-12-26/27 on a Colab T4. Synthesis works: the chatterbox stack loads with
torch 2.6.0 / torchaudio 2.6.0 / torchvision 0.21.0 and produces audio for every config.
Scoring does not run in that runtime, and the reason is a library mismatch, not the clips:

```
TypeError: open() got an unexpected keyword argument 'metadata_errors'
```

raised by faster-whisper's decode path on `av.open(input_file, mode="r", metadata_errors="ignore")`.
`metadata_errors` only exists in newer PyAV, so the runtime's `av` is too old for the
faster-whisper that resolves there. It fails on every config and every clip, so all five
Sudanese runs died with the same trace and nothing was scored. The `ValueError: min() iterable
argument is empty` that appears one level up in the notebook is the same failure: no hypotheses,
so the mean over an empty list blew up.

Fix carried in `notebooks/09_round2_saudi_sudanese_colab.ipynb`: build a venv at `/tmp/sv`,
install `faster-whisper` plus `av>=12` into it, and run

```
PYTHONPATH=src /tmp/sv/bin/python scripts/round2_score.py --no-mp3 \
  --configs sudanese_default,sudanese_spk05,sudanese_spk08,sudanese_spk09,sudanese_spk12
```

so the scorer never touches the TTS stack's numpy or its old `av`. That cell has not produced a
readable output pane in the session it was launched from, so there is still no Sudanese number
and no large-v3 cross-check. Those rows stay empty; the CPU-round figures above are unchanged.

### Second cause, found after the first fix

The venv the fix depends on never gets built in this runtime:

```
!python3 -m venv /tmp/sv
Error: Command '['/tmp/sv/bin/python3', '-m', 'ensurepip', '--upgrade', '--default-pip']'
returned non-zero exit status 1
```

so `/tmp/sv/bin/pip` does not exist and the scoring cell stops at
`/bin/bash: line 1: /tmp/sv/bin/pip: No such file or directory` before it reaches the scorer.
Synthesis on the T4 is fine; only the measurement is stuck.

What a fresh session needs, in order:
1. `pip install -U "av>=12"` in the runtime's own environment, then run the notebook's own
   `score()` — the scorer's only dependency on the venv was a newer PyAV.
2. If a venv is still wanted, `python3 -m venv --without-pip /tmp/sv`, symlink the runtime's
   `python3` and `pip` into `/tmp/sv/bin/`, and install `av>=12` through the symlinked pip.
3. Keep the result out of the cell pane: redirect to `/tmp/score.log` and `/tmp/score.err`, and
   print the tails from a separate cell.

Still no Sudanese number and no large-v3 cross-check. Those rows stay empty.

### What finally scored: decode the audio ourselves

Three more environment faults stood between the venv failure and a number, and none of them was the
clips or the CER code:

- `av` 19.1.0 (the only version pip will install on this runtime's Python 3.13) no longer accepts
  `metadata_errors`, which faster-whisper still passes to `av.open`. Pinning `"av>=11,<15"` cannot
  help: `ERROR: Failed to build 'av' when getting requirements to build wheel` — no wheel for 3.13.
- The transformers fallback (`scripts/round2_score_hf.py`) dies earlier still, in torchcodec:
  `OSError: .../libtorchcodec_image.so: undefined symbol: aoti_torch_abi_version`, because
  transformers now routes audio through torchcodec and that binary was built for a newer torch
  than the 2.6.0 this runtime is pinned to for chatterbox.

The fix that works: do not let faster-whisper open the file at all. Read the wav with `soundfile`,
hand the model a float32 16 kHz array, and `decode_audio` is never called, so neither PyAV nor
torchcodec is in the path:

```python
import numpy as np, soundfile as sf
import faster_whisper.audio as A, faster_whisper.transcribe as T
def dec(f, sampling_rate=16000):
    d, sr = sf.read(str(f), dtype="float32", always_2d=True)
    d = d.mean(axis=1)
    return d.astype("float32")
A.decode_audio = dec; T.decode_audio = dec
```

### Sudanese, six lines (GPU runtime, faster-whisper small)

Scored on the six-line A/B set, not the 26: the full-26 synthesis cell never ran, because it
stopped on `best_sudanese` before it synthesized anything.

| config | CER | numeric-aware | worst line |
|---|---|---|---|
| sudanese_spk08 | 0.1120 | 0.1120 | SUD-26-06 0.2647 |
| sudanese_spk05 | 0.1268 | 0.1268 | SUD-26-02 0.2857 |
| sudanese_spk12 | 0.2245 | 0.2245 | SUD-26-01 0.4545 |
| sudanese_spk09 | 0.2994 | 0.2994 | SUD-26-03 0.4583 |
| sudanese_default | 0.3380 | 0.3835 | SUD-26-03 0.6250 |

`sudanese_spk08` wins on the six lines. There was no 26-line Sudanese figure and no large-v3 cross-check at that point;
both are recorded later in this file, in the 26-line GPU round and the cross-check after it.

## 26-line GPU round

Runtime: Colab T4. Synthesis ran there; scoring ran on the same runtime with faster-whisper
small (int8, beam 5, CPU) and the soundfile decode patch above, so PyAV and torchcodec stay out
of the path. Clip counts were checked in the runtime before scoring: 26 clips in
`runs/round2/namaa_saudi_v1` and 26 in `runs/round2/sudanese_spk08`.

| dialect | engine | licence | lines | strict CER | numeric-aware | worst line |
|---|---|---|---|---|---|---|
| Saudi | NAMAA-Saudi-TTS v1 | MIT | 26 | 0.1818 | 0.1709 | SAU-26-01 0.6875 |
| Sudanese | MuntasirElagami/sudanese-chatterbox, voice spk08 | MIT | 26 | 0.2245 | 0.2255 | SUD-26-07 0.5676 |

What this says: NAMAA is not an improvement on this set. On the same 26 Saudi lines the CPU-round
engine (tiny-voca a000) scored 5.17% strict, and NAMAA scores 18.18%, so a000 stays the Saudi
recommendation and NAMAA is recorded as tried and worse. The Sudanese 22.45% sits close to the
publisher's own 26.4% benchmark on their 50-sentence set, which is a fair sign the harness is
measuring the voice rather than the plumbing.

Six-line A/B table (kept separate, not the set): spk08 0.1120, spk05 0.1268, spk12 0.2245,
spk09 0.2994, default 0.3380.

Not done, and not pretended otherwise: the audio itself lives in the Colab runtime and was not
copied back into the repository. The large-v3 cross-check was run later, on a Kaggle T4 x2, and is
recorded at the end of this file.

### Large-v3 cross-check, attempt 1: not done

The cross-check was started on the same 52 clips (`--asr large-v3`, CPU inside the T4 runtime) and
had produced no output after 25 minutes when the browser lease was released for another task. Its
only results page was that session, so the check ended with it. There is no large-v3 row in this
record, and the audio from this round was not copied out of the runtime either: both would need a
fresh runtime. Neither gap changes the 26-line figures above.

### Large-v3 attempt 2: blocked by the Colab GPU quota

Tried again on 2026-12-27 with the whole round reduced to one script, `scripts/round2_gpu_round.sh`.
Everything except the GPU worked:

- A fresh runtime on this account cannot get a GPU today. Colab's own dialog says
  "Cannot connect to GPU backend — You cannot currently connect to a GPU due to usage limits in
  Colab", with only a "Connect without GPU" button. The same account did get a T4 earlier the same
  day for the 26-line round, so the allowance was spent, not misconfigured.
- `chatterbox-tts` installs again. Its `numpy<1.26` pin cannot be satisfied on this runtime's
  Python, so the script installs it `--no-deps` and adds `transformers==4.46.3`, `librosa`,
  `s3tokenizer`, `conformer`, `diffusers`, `resemble-perth`, `pykakasi`. The runtime printed
  `STEP chatterbox ok`.
- Synthesis then refuses on CPU by design: "requires a GPU: the T3 weights are 2.14 GB on their
  own". There is no CPU path for the Sudanese voice.

So the large-v3 row stays empty, and the clips have to be re-synthesized when a GPU is available:
the audio from the first GPU round was never copied out of that session. The script writes its
result lines to `/tmp/round2_summary.txt` so a short `cat` of that file can be read even when Colab
truncates a long output pane, which is what defeated the earlier attempts.

### Large-v3 cross-check, attempt 3: run on a Kaggle T4 x2

Colab's GPU quota stayed shut, so the cross-check ran where a GPU was free: a Kaggle notebook on
this account, accelerator GPU T4 x2, internet on, one cell that clones this branch and runs
`scripts/round2_gpu_round.sh` unchanged. The session ran for about two hours against a weekly
allowance of 30 GPU hours.

Nothing in the script needed changing. It installed `torch` 2.6.0, `torchaudio` 2.6.0 and
`torchvision` 0.21.0 binary-only, then `faster-whisper` and `soundfile`, and it took the `--no-deps`
branch for `chatterbox-tts` 0.1.6, because that release's `numpy<1.26` pin cannot be satisfied on
the runtime's Python 3.13, adding `transformers==4.46.3`, `librosa`, `s3tokenizer`, `conformer`,
`diffusers`, `resemble-perth` and `pykakasi` by hand. The runtime printed `STEP chatterbox ok`, and
both sets synthesized: 26 Saudi clips and 26 Sudanese clips.

Scoring is the repository's own `scripts/round2_score.py`, run twice on the same clips: once with
`--asr large-v3` and once with the default `small`, both Arabic, beam 5, int8 on CPU, with the
soundfile decode patch so PyAV and torchcodec stay out of the path.

| dialect | engine | licence | lines | scorer | strict CER | numeric-aware | worst line |
|---|---|---|---|---|---|---|---|
| Saudi | NAMAA-Saudi-TTS v1 | MIT | 26 | faster-whisper large-v3 | 0.0937 | 0.0623 | SAU-26-09 0.3571 |
| Saudi | NAMAA-Saudi-TTS v1 | MIT | 26 | faster-whisper small | 0.1947 | 0.1754 | SAU-26-09 0.4286 |
| Sudanese | MuntasirElagami/sudanese-chatterbox, voice spk08 | MIT | 22 | faster-whisper large-v3 | 0.2319 | 0.2062 | SUD-26-21 1.5111 |
| Sudanese | MuntasirElagami/sudanese-chatterbox, voice spk08 | MIT | 22 | faster-whisper small | 0.3222 | 0.3050 | SUD-26-21 1.5111 |

**The Saudi reading changes by a factor of two.** On identical audio and identical texts, `small`
calls NAMAA 19.47% and `large-v3` calls it 9.37%. The smaller recogniser is charging the voice for
its own errors on Gulf speech, which is the direction the pack already found. The worst line is the
same under both scorers, SAU-26-09, the total with delivery, so it is the digits artefact described
above rather than a new failure.

**The Saudi numbers moved between the two GPU rounds.** The Colab round scored the same 26 lines at
18.18% with `small`; this run scores them at 19.47% with the same scorer on freshly synthesized
clips. That spread is synthesis sampling plus the ASR pass, not a code change, and it is the reason
the per-line column matters more than the second decimal.

**The Sudanese row is 22 lines, not 26.** Four clips, SUD-26-23 to SUD-26-26, die during synthesis
with a CUDA device-side assert inside `indexSelectLargeIndex`:

```
/pytorch/aten/src/ATen/native/cuda/Indexing.cu:1422: indexSelectLargeIndex: block: [25,0,0],
thread: [125,0,0] Assertion `srcIndex < srcSelectDimSize` failed.
```

The failure is reproducible: the same four lines failed again on a retry in the same runtime, and
the other 22 synthesized both times. The Colab round did produce all 26, so this belongs to the
stack (torch 2.6.0 on Python 3.13) rather than to the texts. The 22 that synthesize score 0.2319
strict and 0.2062 numeric-aware under `large-v3`.

**One scored line is a recogniser hallucination.** SUD-26-21, the return window, comes back from
both scorers as fluent, unrelated Arabic prose, and its CER of 1.5111 is above 1 because the
hypothesis is longer than the reference. With that line excluded the means are 0.1710 strict under
`large-v3` and 0.2656 under `small`. The line stays in the table because removing it would be
choosing the better-looking number; what it costs is written here instead.

**What the missing clips do to the number.** The four that fail are the last closing lines and the
long complaint sentence, which is the line the set exists to test. So the 22-line mean is measured
on the easier part of the set, and a full 26-line Sudanese figure would more likely be worse than
0.2319 than better. The direction of the gap is stated because it cuts against the voice, not for
it.

**What this record does not carry.** The clips were not copied out of the runtime, and the session
was recycled after the run, so the audio behind these rows is gone as it was after the Colab round.
A re-synthesis of the four failed lines plus SUD-26-21 was started and the runtime recycled before
the rescore finished, so the row above is the first synthesis of that session, hallucinated line
included.


## Large-v3 cross-check on the CPU winner, `a000`

The 26-line Saudi round scored every configuration with `faster-whisper small`, and `a000`'s 5.17% came from that
same scorer. Once the NAMAA cross-check above showed `small` overstating a Gulf voice by about a factor of two, the
figure that decides the Saudi recommendation needed the same treatment. So: one synthesis of the fixed set with the
engine's card settings (pitch smoothing 5, case endings off, no post-filter), then the repository's own
`scripts/round2_score.py` run twice over those same clips, once `--asr large-v3` and once `--asr small`, Arabic,
beam 5, int8 on CPU. The run is `scripts/round2_a000_crosscheck.sh`, driven by
[notebook 11](../notebooks/11_round2_a000_crosscheck.ipynb), on a Kaggle CPU session with no accelerator, as a
saved run rather than an interactive one.

All 26 lines synthesized, none failed, and no line scores above 1 under either scorer, so every figure below covers
26 of 26 lines.

| dialect | engine | licence | lines | scorer | strict CER | numeric-aware | worst line |
|---|---|---|---|---|---|---|---|
| Saudi | `tiny-voca-arabic-TTS-saudi`, voice `a000` | Apache-2.0 | 26 | faster-whisper large-v3 | 0.0609 | 0.0329 | SAU-26-19 0.3182 |
| Saudi | the same clips | Apache-2.0 | 26 | faster-whisper small | 0.0684 | 0.0687 | SAU-26-19 0.2727 |

Median per-line CER is 0.0222 under `large-v3` and 0.0500 under `small`; two lines sit above 25% under both and
none above 40% under either.

**On the strict reading the two scorers agree to within a point.** 6.09% against 6.84% on identical audio, so
`small` does not inflate this voice the way it inflated NAMAA: there is no factor of two to correct here, and the
5.17% the CPU round quoted was not overstated by the recogniser.

**On the numeric-aware reading they part by a factor of two, and the per-line transcripts say why.** `large-v3`
writes numbers as numerals and `small` writes them as words. The strict normalisation deletes digits, so the numeral
writing is charged to `large-v3` and the word writing is charged to `small`, and the numeric-aware reading reverses
the charge. Both readings are below, with what each pass actually heard on the eight lines where the two differ:

| line | what it is | large-v3 heard | strict | numeric | small heard | strict | numeric |
|---|---|---|---|---|---|---|---|
| SAU-26-05 | confirmation/registered | تم سجلت طلبك وبيوصلك تأكيد عن الجوال | 0.0645 | 0.0645 | تم سجل تطلب وبيوصنك تأكيد عن الجوان | 0.1613 | 0.1613 |
| SAU-26-09 | total with delivery | المبلغ الإجمالي 450 ريال شامل التوصيل | 0.3095 | 0.0000 | المبلغ الإجمالي أربع مئة و حمسين ريالاً شامل التوصيل | 0.0476 | 0.2812 |
| SAU-26-18 | two districts | تقصد حي النرجس وللنخيل الاثنين عندنا في الرياض | 0.0488 | 0.0488 | تقصد حين نرجس والنخيل الإثنين عندنا في الرياب | 0.1220 | 0.1220 |
| SAU-26-21 | return window | تقدر ترجع الطلب خلال 14 يوم بشرط تجيب الفاتورة | 0.1818 | 0.0000 | تقبر ترجع الطلب خلال أربعة عشر يوم بشرت تجيب الفاتورة | 0.0455 | 0.0526 |
| SAU-26-22 | tracking | طلبك انشحن الامس ورقم التتبع بيوصلك على الواتس | 0.0541 | 0.0541 | طلبوا كان شحن الأمس ورقم التتبوع بيوصلك على الوقتس | 0.1622 | 0.1622 |
| SAU-26-24 | thanks for waiting | يعطيك العافية وأي شي تحتاجه أنا حاضر | 0.0000 | 0.0000 | يوطيك العافية و أي شي تحتاجه أنا حابر | 0.0667 | 0.0667 |
| SAU-26-26 | long complaint, line 26 | أنا طلبت الجهاز يوم الأحد ودفعت المبلغ كامل وإلى الآن ما وصلتني أي رسالة وأبي أعرف الطلب وصل لوين بالضبط | 0.0119 | 0.0119 | أنا طلبت الجهاز يوم الأحد ودفعت المبله كامل وإلى الآن ما وصلتني أي رسالة وأبي أعرف الطلب وصل لوين بطب | 0.0714 | 0.0714 |

SAU-26-10, the discount with a deadline, has the same shape as the number lines from its scores alone, 0.2391 strict
and 0.0000 numeric-aware under `large-v3` against 0.2609 and 0.0263 under `small`. Its transcripts are not printed
here because the two strict scores sit within five points of each other, which is the threshold the run uses to print
them.

Read the table two ways. On the number lines (09 and 21) the two scorers disagree about nothing but the writing
convention: each one's strict figure punishes the other's numerals, and the numeric-aware column puts both at or near
zero for `large-v3`. On the word lines (05, 18, 22, 24, 26) there is no convention to appeal to and `large-v3` is
simply the better hearer, several of them perfect or near perfect against a `small` reading that loses consonants
(24: two consonants; 22: four words reshaped). Line 26 is the set's long complaint sentence and the shape a weak recogniser has
on it: the two hard words collapse (`المبلغ` to `المبله`, `بالضبط` to `بطب`) while the easy run of the sentence
survives, which is why its strict score moves less than the shorter lines do.

**Both scorers put the same line at the top.** SAU-26-19, the line that says a name letter by letter, is the worst
for both, 0.3182 and 0.2727. The CPU round flagged the same line, so that failure belongs to the voice and the
letter-name convention rather than to either recogniser.

**The 5.17% does not reproduce on this machine, and the difference is in the ASR pass.** The fresh synthesis
reproduces the CPU round's audio duration exactly, line for line: SAU-26-01 2.251 s, SAU-26-02 2.091 s, SAU-26-03
2.581 s, and 106.95 s in total in both, which is what a deterministic duration predictor gives for the same text.
Two runs of this script on the same machine then give the same figures to four decimals, per line included. The
`small` pass on Kaggle's CPU reads those clips at 6.84% where the CPU round read 5.17%, so the 1.7-point movement is
machine to machine in the int8 transcription, not run to run. The repository already records the same behaviour for
KemeTone, where identical clips scored 0.1398, 0.1428 and 0.1505 across three passes.

**What that means for the number to quote.** `a000` on these 26 lines is a band of roughly 5% to 7% under `small`,
depending on the machine that transcribes, and 6.09% strict and 3.29% numeric-aware under `large-v3` on this one.
The strict 6.09% is what the numeral convention costs `large-v3`; the numeric-aware 3.29% is the fairer reading of
the same audio. Either way `a000` stays the Saudi recommendation, and NAMAA at 9.37% strict is behind it.

**What this record does not carry.** The clips were not copied out of the Kaggle session, so the audio behind these
rows is gone as it was after the NAMAA round. Whether the waveform itself differs between the two machines, or only
the transcription does, is not separated here: the durations match exactly and the synthesis is deterministic on one
machine, but the CPU round and this run never shared hardware, so the split between "the audio moved" and "the
recogniser moved" is a judgement rather than a measurement. What is measured is the pair of figures above, one
machine, one set of clips, both scorers.

## Third pass: the audio the repository kept, scored again

Neither pass above can be re-derived from this repository: the clips behind both were written in a session that was
recycled, and they were never committed. What the repository does keep is
`docs/results/round2_tv_saudi_a000.mp3`, the 26 lines of this configuration back to back, written by
`scripts/round2_score.py` for listening. It runs 106.944 s against a recorded per-line total of 106.945 s in
`docs/results/round2_scores.json`, so it splits back into the same 26 lines at the recorded durations.
`scripts/rescore_from_mp3.py` does that split and one ASR pass, which makes the Saudi figure re-derivable from the
repository itself instead of only from a session that no longer exists.

Scored on a third machine, a single-core CPU box with no accelerator, with the scorer the CPU round used,
`faster-whisper small`, Arabic, beam 5, int8:

| pass | audio | scorer | lines | strict CER | numeric-aware | worst line | median |
|---|---|---|---|---|---|---|---|
| CPU round, December | per-line wavs, original machine | `small` int8 | 26 | 5.17% | 2.39% | SAU-26-09 33.33% | 0.00% |
| Kaggle CPU, 28 December | per-line wavs, that session | `small` int8 | 26 | 6.84% | 6.87% | SAU-26-19 27.27% | 5.00% |
| Kaggle CPU, 28 December | the same clips | `large-v3` int8 | 26 | 6.09% | 3.29% | SAU-26-19 31.82% | 2.22% |
| third pass, 31 December | `round2_tv_saudi_a000.mp3` | `small` int8 | 26 | 5.50% | 2.76% | SAU-26-09 35.71% | 0.00% |

Per line the third pass reads 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.3571, 0.2391, 0.0000,
0.0000, 0.0000, 0.0192, 0.0000, 0.0222, 0.0000, 0.1220, 0.2273, 0.0000, 0.1818, 0.0541, 0.0789, 0.0667, 0.0500,
0.0119. Five lines carry the mean: SAU-26-09 35.71%, SAU-26-10 23.91%, SAU-26-19 22.73%, SAU-26-21 18.18% and
SAU-26-18 12.20%. No line is above 1 under it and none is above 40%. The rows are in
`docs/results/round2_a000_mp3_rescore.json`.

**What the third pass settles.** The shipped 5.17% reproduces on hardware that never saw the original run: 5.50% with
the same scorer, on the same audio. The strict readings across the four passes run 5.17%, 5.50%, 6.09% and 6.84%, so
the honest figure for this voice on these 26 lines is a band of 5.2% to 6.8% strict, with 6.84% as the ceiling, and
the numeric-aware readings of the three passes that compare numbers as numbers sit at 2.39%, 2.76% and 3.29% (the
`small` pass on the Kaggle machine reads 6.87% numeric-aware because it writes numbers as words, which is the same
convention problem from the other side). The scorer is not inflating this voice: `large-v3` reads it higher than
either `small` pass on the strict reading, and lower once numbers are compared as numbers.

**What it does not settle.** The third pass hears the audio through a 64 kbps mp3 decoded at 16 kHz rather than the
24 kHz wavs the other passes read, so part of the 0.33-point gap from 5.17% may be the encoding rather than the
machine, and the two are not separated here. A third `large-v3` pass was attempted and not produced: the only box
available for it has 2 GB of memory, `faster-whisper large-v3` is killed at model load there, and `whisper.cpp` with
the q5_0 weights never finished initialising. The `large-v3` row above therefore remains the single session of 28
December, with its per-line transcripts in the table earlier in this document.
