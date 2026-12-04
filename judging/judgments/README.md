# Judgments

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

## GLM 5.3

- `glm_5_3_raw.csv`, `glm_5_3_notes.md`. All 31 codes present, ranks 1 to 31 unique, scores within 1 to 7, brief flags PASS or FAIL.
- Its own story, V2QP, is ranked 4th in the raw ranking and must be dropped before counting.
- Quotes: 89 quoted passages checked, 79 match. Ten do not match exactly:
  - PRFK: "And Varga?" / "Don't hit anything." is correct, but the story has "Yeah." between the two lines, so the check failed on the joined quote.
  - CSCE, 3C0G, 3HGA: correct lines joined across the story's text, or with a word dropped.
  - QGGU, RJYZ, CQT8, ERZS: small changes (a pronoun such as "her" for "his mother's", "he" for "Dale", a dropped phrase, or an added tag).
  - 3CKN: "leaving a wet ring of road salt on the ribbed rubber floor" is a paraphrase stitched from two sentences of the story ("smelling of road salt and exhaust" and "setting the boy down on the ribbed rubber floor"). Treat that Skim line as a paraphrase.
- The notes are kept as submitted.

## Grok 4.7

Not used as a judge.

## GLM 5.3, second run

- `glm_5_3_run2_raw.csv`, `glm_5_3_run2_notes.md`: GLM 5.3's second run, using the 32-story set (including S0YJ). The leaderboard still uses its first run (`glm_5_3_raw.csv`), so this run is only used to check stability.
- Its own story, V2QP, is ranked 8th and is dropped from the counts, as in the first run.
- Quotes: 91 quoted passages checked. Four don't match exactly. D4DR and 3HGA are close, with small punctuation or phrase changes. OC3L's skim line is a composite of two sentences with some words changed. G4O1's skim line changes "Dale" to "He".

## Gemini Hydrogen, second run

- `gemini_hydrogen_run2_raw.csv`, `gemini_hydrogen_run2_notes.md`: the second run on the 32-story set, including S0YJ. The leaderboard still uses the first run (`gemini_hydrogen_raw.csv`).
- No own story in the set, so no rows are dropped.
- Quotes: 72 quoted passages checked, all 72 match the story text, with quote marks and apostrophes ignored.
