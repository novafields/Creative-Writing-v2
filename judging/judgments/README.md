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

**Meta Muse Spark 1.3** (`muse_spark_1_3_*`, first run on the 37-story set)

- No own story in the set.
- Checks: 37 codes present, ranks 1 to 37 unique, all scores within 1 to 7, every brief flag PASS or FAIL.
- Quotes: 107 quoted passages checked, all 107 match the story text.
- Brief: 11 PASS, 26 FAIL. It ranked 7GRG first while marking it FAIL on the brief, which the
  protocol allows: the brief check is kept separate from taste and does not affect the rank.
- Notes were submitted in the block layout and are kept that way.

## Agreement so far

Spearman between the two judges, over all 37 stories: **0.80**. For comparison, the archived
judges' run-to-run stability on the 32-story set was 0.81 to 0.91.

Their five largest disagreements, as rank gaps: GPT-6 Astra (6 vs 22), Gemini Neon (23 vs 9),
GPT 6.1 Sol (7 vs 19), Mistral Flash 5 Max (16 vs 28), GPT 5.5 (21 vs 10).

## Still needed

Three more judges have to re-run on the 37-story set before a leaderboard can be built.
Their 32-story runs are archived and cannot be mixed with these.

**`build_leaderboard.py` will fail until then.** Its `JUDGES` list still names the four
archived judges. It has deliberately not been changed: running it against a single judge
would overwrite a five-judge leaderboard with a one-judge one.

## Open items

- **Possible same-family preference.** GPT 6.2 Sol places the nine GPT/Sol/Astra-named stories
  an average of 3.2 ranks higher than Muse Spark does, while placing the other 28 one rank lower.
  With two judges and nine stories this is suggestive only, and the grouping leans on model names
  rather than confirmed vendors. Worth re-checking as more judges report.
- The no-self-judging rule covers a judge's own model, not its family. Only CSOR is dropped for
  GPT 6.2 Sol.

## Checks on every judgment

- All 37 codes present, ranks 1 to 37 unique, scores within 1 to 7, brief flags PASS or FAIL.
- Quotes are checked against the story text with quote marks, apostrophes and dashes ignored.
- Notes are kept as submitted. Where a quote differs, the entry above says how.
