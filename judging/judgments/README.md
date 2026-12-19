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

**Grok 4.7** (`grok_4_7_*`, first run on the 37-story set)

- No own story in the set. GR42 is Grok 4.2, a different model, so nothing is dropped.
  GR42 is ranked 27th by this judge.
- Checks: 37 codes present, ranks 1 to 37 unique, all scores within 1 to 7, every brief flag PASS or FAIL.
- Quotes: 77 quoted passages checked. 75 matched as submitted. Two did not:
  - **3CKN, Surprise: corrected.** The submitted line, "His hand was on the horn. He took it off",
    is in **59HU** (GLM 5.4), not 3CKN. The judge had used it as 59HU's Absorbed quote too.
    The replacement, "disappeared west over the slight rise toward the city.", is in 3CKN.
    **The project owner chose it from a reading of that story; the judge did not re-submit it.**
    Scores and ranks are unchanged. In `grok_4_7_notes.md` (used for quote checks) the 3CKN line
    now carries the replacement. `grok_4_7_raw_notes.md` keeps the line as submitted.
  - **CSOR, Surprise:** "Not this one." The story reads "Not this one," she said, and sat down
    again. The words match; the judge dropped the comma and the attribution. Left as submitted.
- Brief: 28 PASS, 9 FAIL. The highest PASS count of the three judges on this set.
- Notes were submitted in the block layout and are kept that way.

## Agreement so far

Spearman between the three judges, over all 37 stories:

| | GPT 6.2 Sol | Muse Spark 1.3 | Grok 4.7 |
|---|--:|--:|--:|
| **GPT 6.2 Sol** | — | 0.80 | 0.80 |
| **Muse Spark 1.3** | 0.80 | — | 0.91 |
| **Grok 4.7** | 0.80 | 0.91 | — |

For comparison, the archived judges' run-to-run stability on the 32-story set was 0.81 to 0.91.

The largest disagreement between GPT 6.2 Sol and Muse Spark 1.3 was GPT-6 Astra (6 vs 22).

## Still needed

Two more judges have to run on the 37-story set before a leaderboard can be built:
**GLM 5.3** and **Gemini Hydrogen**. Their 32-story runs are archived and cannot be mixed with these.

**`build_leaderboard.py` will fail until then.** Its `JUDGES` list still names the archived
judges. It has deliberately not been changed: running it against a partial set would overwrite
a full leaderboard with an incomplete one.

## Open items

- **Possible same-family preference.** GPT 6.2 Sol places the nine GPT/Sol/Astra-named stories
  an average of 3.2 ranks higher than Muse Spark does. Grok 4.7 has no such family in the set
  beyond GR42, which it ranks 27th. With two or three judges and nine stories this is suggestive only, and the
  grouping leans on model names rather than confirmed vendors.
- The no-self-judging rule covers a judge's own model, not its family. Only CSOR is dropped for
  GPT 6.2 Sol.

## Checks on every judgment

- All 37 codes present, ranks 1 to 37 unique, scores within 1 to 7, brief flags PASS or FAIL.
- Quotes are checked against the story text with quote marks, apostrophes and dashes ignored.
- Notes are kept as submitted. Where a quote differs, the entry above says how.
