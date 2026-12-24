# Judgments

The judgments for the current **39-story** set. The earlier judgments are archived:
[37 stories](../../archive/judgments-37-story-set/), [32 stories](../../archive/judgments-32-story-set/) and
[31 stories](../../archive/judgments-31-story-set/). None of them is counted here: they cover different sets, so
their ranks are not comparable with these.

## Files

For each judge, named by its slug:

- `<slug>_raw.csv`: the ranking, scores and brief check, as submitted.
- `<slug>_raw_notes.md`: the notes as submitted.
- `<slug>_notes.md`: the same notes with one line per story (Absorbed, Skim, Surprise), used for the quote checks.

## Judges collected so far

**GPT 6.2 Sol** (`gpt_6_2_sol_*`)

- Own story: CSOR, **to be dropped**. Ranked 6th in its raw ranking.
- Quotes: 100 checked, all 100 match.
- Brief: 13 PASS, 26 FAIL.

## Still needed

Five more judges have to run on the 39-story set: GLM 5.3, Meta Muse Spark 1.3, Grok 4.7, Gemini Neon and Opus 5.5.

**`build_leaderboard.py` will fail until then.** Its `JUDGES` list names all six judges, so it stops rather than
replacing a six-judge leaderboard with a partial one. The leaderboard still shows the 37-story results.

The order every judge reads is in [../reading_order.txt](../reading_order.txt).

## Checks on every judgment

- All 39 codes present, ranks 1 to 39 unique, scores within 1 to 7, brief flags PASS or FAIL.
- Quotes are checked against the story text with quote marks, apostrophes and dashes ignored.
- Notes are kept as submitted. Where a quote differs, the entry above says how.
