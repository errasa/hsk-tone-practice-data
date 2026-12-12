# HSK Tone Practice Data

A small, reusable dataset of 120 Mandarin tone-practice prompts, organized by the level tags used in the source practice tool. It is intended for learners, teachers, and developers building flashcards, listening drills, or classroom activities.

This is an **original practice set**, not official HSK test content, not a past paper, and not an official statement of level requirements. A level tag identifies how an item is grouped in the source tool; it does not claim that an item appears on an exam.

## Files

- `data/items.csv` — 120 rows with Hanzi, pinyin, English gloss, spoken text, the source tool's normalized target-contour samples, a coaching hint, and a link to the matching audio file.
- `tools/select_level.py` — standard-library command-line filter for selecting a level or returning the full dataset as JSON.
- `data/sources.md` — provenance, field definitions, and scope notes.

## Use the selector

```sh
python tools/select_level.py --level 3
python tools/select_level.py --level 3 --format json
python tools/select_level.py --all
```

The script writes the selected rows to standard output; redirect it to a file if needed.

## Try the browser practice tool

The companion interactive tool records locally in the browser for live pitch feedback and does not upload recordings. It is available at [HSK Tone Practice](https://hsktestguide.com/tone-gate/). For candidate-facing registration, test-day, score, and study guides, see [HSK Exam Guide](https://hsktestguide.com/).

## Audio

Audio is linked from the companion website rather than copied into this repository. Availability and file paths are controlled by that site.

## Attribution

If you reuse the dataset, credit **HSK Exam Guide** and link to the source page: <https://hsktestguide.com/tone-gate/>. Dataset terms are in `LICENSE-DATA`; code terms are in `LICENSE-CODE`.
