# Data provenance and schema

## Provenance

The 120 rows were extracted on 2026-12-12 from the public practice-item data embedded in the HSK Exam Guide tone tool: <https://hsktestguide.com/tone-gate/>. The source tool groups prompts with HSK 1–6 labels. The Hanzi, pinyin, glosses, spoken strings, contour samples, and coaching hints are practice material for this tool; they are not copied from an official HSK question bank.

The audio links point to the companion site's public audio files. This repository does not redistribute those files.

## Fields

| Field | Meaning |
| --- | --- |
| `item_id` | Stable audio/item key from the source tool (for example `n01` or `m60`). |
| `level` | The source tool's HSK 1–6 grouping label; not an official exam mapping claim. |
| `hanzi` | Chinese prompt shown to the learner. |
| `pinyin` | Pinyin with tone marks as shown by the source tool. |
| `meaning` | Short English gloss. |
| `spoken_text` | Text string played by the companion tool. |
| `target_contour_norm01` | Ordered normalized samples used by the tool to draw a target pitch contour. These are tool-specific display values, not calibrated frequency measurements. |
| `coach_hint` | Short practice cue from the source tool. |
| `sample_audio_url` | Public audio URL served by the companion website. |
| `source_page` | Public page from which the item was extracted. |

## Scope

This dataset is for practice and software reuse. It does not define scoring criteria, exam weighting, official vocabulary requirements, or candidate eligibility. Check current official test-center notices for exam rules.
