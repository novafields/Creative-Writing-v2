# Judgments

The judgments for the current **37-story** set. The earlier 32-story judgments are in
[archive/judgments-32-story-set](../../archive/judgments-32-story-set/) and the 31-story
judgments before them in [archive/judgments-31-story-set](../../archive/judgments-31-story-set/).
Neither is counted: they cover different sets, so their ranks are not comparable with these.

## Files

For each judge, named by its slug:

- `<slug>_raw.csv`: the ranking, scores and brief check, as submitted.
- `<slug>_raw_notes.md`: the notes as submitted.
- `<slug>_notes.md`: the same notes with one line per story (Absorbed, Skim, Surprise), used for the quote checks.

## Judges collected so far

**GPT 6.2 Sol** (`gpt_6_2_sol_*`, first run on the 37-story set)

- Own story: CSOR, **to be dropped**. It is ranked 4th in its raw ranking.
- Checks: 37 codes present, ranks 1 to 37 unique, all scores within 1 to 7, every brief flag PASS or FAIL.
- Quotes: 90 quoted passages checked, all 90 match the story text.
- Brief: 14 PASS, 23 FAIL. This judge was similarly strict on the previous set (9 PASS of 32).
- The notes were submitted one line per story rather than in the block format, and are kept that way.

## Still needed

Four more judges have to re-run on the 37-story set before a leaderboard can be built.
Their 32-story runs are archived and cannot be mixed with these.

**`build_leaderboard.py` will fail until then.** Its `JUDGES` list still names the four
archived judges. It has deliberately not been changed: running it against a single judge
would overwrite a five-judge leaderboard with a one-judge one.

## Checks on every judgment

- All 37 codes present, ranks 1 to 37 unique, scores within 1 to 7, brief flags PASS or FAIL.
- Quotes are checked against the story text with quote marks, apostrophes and dashes ignored.
- Notes are kept as submitted. Where a quote differs, the entry above says how.
