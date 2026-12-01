# Next-run judgments

Each judge's ranking and notes for the research-based prompt, as submitted.

- `qwen_4_max_raw.csv`, `qwen_4_max_notes.md`: Qwen 4 Max. Its own story (D4DR) is included in the raw ranking and must be dropped before counting.

## Checks on each judgment

- All 31 codes present and ranks 1 to 31 unique. Scores within 1 to 7. Brief flags PASS or FAIL.
- Quotes checked against the story text with quote marks ignored, since judges wrap dialogue in single quotes. Qwen 4 Max: 73 quoted passages, 72 verbatim. One paraphrase: IUF5's "He thought about Maya" (the story says "Dale thought about Maya").
- Order: the protocol calls for a separate shuffled order per judge. This judgment was not confirmed as shuffled; check how the stories were sent before counting it as a protocol run.

## Opus 5.5

- `opus_5_5_raw.csv`, `opus_5_5_notes.md`. All 31 codes present, ranks 1 to 31 unique, scores within 1 to 7, brief flags PASS or FAIL.
- Its own story, 3PS6, is ranked 2nd in the raw ranking and must be dropped before counting.
- Quotes: 83 quoted passages checked with quote marks ignored; all 83 match the story text.

## Meta Muse Spark 1.3

- `muse_spark_1_3_raw.csv`, `muse_spark_1_3_notes.md`. All 31 codes present, ranks 1 to 31 unique, scores within 1 to 7, brief flags PASS or FAIL.
- No own story in the set, so no rows are dropped.
- Quotes: 81 quoted passages checked with quote marks ignored; all 81 match the story text.

## Gemini Hydrogen

- `gemini_hydrogen_raw.csv`, `gemini_hydrogen_raw_notes.md` (as submitted, STORY-block format) and `gemini_hydrogen_notes.md` (converted to the one-line format the other judges use). All 31 codes present, ranks 1 to 31 unique, scores within 1 to 7, brief flags PASS or FAIL.
- No own story in the set, so no rows are dropped.
- Quotes: 76 quoted passages checked with quote marks and apostrophes ignored; all 76 match the story text.
- Weak evidence: for CSCE, 7GRG and C4P6 the Surprise line repeats the Absorbed quote, and for 3HGA the Surprise line repeats the Skim line. Those Surprise scores have less support in the notes.
