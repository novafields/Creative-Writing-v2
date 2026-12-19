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

Four of the five judges have run on the 37-story set. Gemini Hydrogen has not.

**GPT 6.2 Sol** (`gpt_6_2_sol_*`)

- Own story: CSOR, **dropped**. Ranked 4th in its raw ranking.
- Checks: all pass.
- Quotes: 90 checked, all 90 match the story text.
- Brief: 14 PASS, 23 FAIL. This judge was similarly strict on the previous set (9 PASS of 32).
- Notes were submitted one line per story rather than in the block format, and are kept that way.

**Meta Muse Spark 1.3** (`muse_spark_1_3_*`)

- No own story in the set.
- Checks: all pass.
- Quotes: 107 checked, all 107 match the story text.
- Brief: 11 PASS, 26 FAIL. It ranked 7GRG first while marking it FAIL on the brief. That is allowed:
  the brief check is kept separate from taste and does not affect the rank.
- Notes were submitted in the block layout and are kept that way.

**Grok 4.7** (`grok_4_7_*`)

- No own story in the set. GR42 is Grok 4.2, a different model, so nothing is dropped. This judge ranks GR42 27th.
- Checks: all pass.
- Quotes: 77 checked, 76 match in the normalised notes after correction. One does not: CSOR, where the judge
  dropped the comma and attribution in "Not this one," she said. Left as submitted.
- **3CKN, Surprise: corrected by the project owner, not the judge.** The submitted line, "His hand was on the
  horn. He took it off", is in **59HU** (GLM 5.4), not 3CKN. The replacement, "disappeared west over the
  slight rise toward the city.", is in 3CKN and was chosen by the project owner from a reading of that story.
  The judge did not re-submit it. Scores and ranks are unchanged. `grok_4_7_notes.md` carries the
  replacement; `grok_4_7_raw_notes.md` keeps the line as submitted.
- Brief: 28 PASS, 9 FAIL. The highest PASS count of the four judges on this set.
- Notes were submitted in the block layout and are kept that way.

**GLM 5.3** (`glm_5_3_*`)

- Own story: V2QP, **dropped**. Ranked 3rd in its raw ranking.
- Checks: all pass.
- Quotes: 107 checked, 105 match. Two do not, both minor:
  - **X4K3, Absorbed:** the quote is "Hi, it's Ana," but the judge wrote "She said," where the story reads
    "Ana said,". The quoted words match.
  - **59HU, Surprise:** the judge stopped at "He took it off." with a full stop. The story continues
    "and watched the two red lights go." The words match up to the stop.
  Both left as submitted.
- Brief: 30 PASS, 7 FAIL. The FAILs are V2QP, 3HGA, S0YJ, JKSZ, D278, G4O1 and ERZS.
  V2QP and S0YJ are FAIL on the brief but rank 3rd and 7th on reading experience. Taste and brief stay separate.
- Notes were submitted in the one-line format and are kept that way.

## Agreement

Spearman between judges, over all 37 stories:

| | GLM 5.3 | GPT 6.2 Sol | Muse Spark 1.3 | Grok 4.7 |
|---|--:|--:|--:|--:|
| **GLM 5.3** | — | 0.73 | 0.80 | 0.79 |
| **GPT 6.2 Sol** | 0.73 | — | 0.80 | 0.80 |
| **Muse Spark 1.3** | 0.80 | 0.80 | — | 0.91 |
| **Grok 4.7** | 0.79 | 0.80 | 0.91 | — |

For comparison, the archived judges' run-to-run stability on the 32-story set was 0.81 to 0.91.

GPT 6.2 Sol is the least aligned with GLM 5.3 (0.73). Their largest gaps are GPT-6 Astra (GLM 28th,
Sol 6th), Qwen 4 35B (high reasoning) (GLM 7th, Sol 25th) and GPT 6.1 Sol (GLM 25th, Sol 7th). The GPT-family
gap is the same direction seen earlier: Sol ranks GPT-family stories high, and GLM ranks them low.

## Still needed

One judge has to run on the 37-story set before a leaderboard can be built: **Gemini Hydrogen**.
Its 32-story run is archived and cannot be mixed with these.

**`build_leaderboard.py` will fail until then.** Its `JUDGES` list still names the archived
judges. It has deliberately not been changed: running it against a partial set would overwrite
a full leaderboard with an incomplete one.

## Open items

- **Possible same-family preference, GPT 6.2 Sol.** It places the nine GPT/Sol/Astra-named stories an
  average of 3.2 ranks higher than Muse Spark does. The GLM family does not show the same pattern: GLM 5.4
  (59HU) is ranked 2nd by GLM 5.3 and by Muse Spark, 5th by GPT 6.2 Sol and 13th by Grok 4.7. With
  four judges and this grouping relying on model names rather than confirmed vendors, the family
  question stays suggestive only.
- **Own-story drops.** GPT 6.2 Sol: CSOR. GLM 5.3: V2QP. The protocol drops a judge's own story, and the
  build step must apply both.

## Checks on every judgment

- All 37 codes present, ranks 1 to 37 unique, scores within 1 to 7, brief flags PASS or FAIL.
- Quotes are checked against the story text with quote marks, apostrophes and dashes ignored.
- Notes are kept as submitted. Where a quote differs, the entry above says how.
