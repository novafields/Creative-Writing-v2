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

## Judges

All five judges have run on the 37-story set. Gemini Neon is a substitute for Gemini Hydrogen; see below.

**GPT 6.2 Sol** (`gpt_6_2_sol_*`)

- Own story: CSOR, **dropped**. Ranked 4th in its raw ranking.
- Quotes: 90 checked, all 90 match.
- Brief: 14 PASS, 23 FAIL.

**Meta Muse Spark 1.3** (`muse_spark_1_3_*`)

- No own story in the set.
- Quotes: 107 checked, all 107 match.
- Brief: 11 PASS, 26 FAIL. It ranked 7GRG first while marking it FAIL on the brief. Allowed: the brief
  check is kept separate from taste and does not affect the rank.

**Grok 4.7** (`grok_4_7_*`)

- No own story in the set. GR42 is Grok 4.2, a different model, so nothing is dropped. This judge
  ranks GR42 27th.
- Quotes: 77 checked. 76 match after correction. One does not: CSOR, where the judge dropped the comma
  and attribution in "Not this one," she said. Left as submitted.
- **3CKN, Surprise: corrected by the project owner, not the judge.** The submitted line, "His hand was on the
  horn. He took it off", is in **59HU** (GLM 5.4), not 3CKN. The replacement, "disappeared west over the
  slight rise toward the city.", is in 3CKN and was chosen by the project owner from a reading of that story.
  The judge did not re-submit it. Scores and ranks are unchanged. `grok_4_7_notes.md` carries the
  replacement; `grok_4_7_raw_notes.md` keeps the line as submitted.
- Brief: 28 PASS, 9 FAIL.

**GLM 5.3** (`glm_5_3_*`)

- Own story: V2QP, **dropped**. Ranked 3rd in its raw ranking.
- Quotes: 107 checked, 105 match. Two do not, both minor, left as submitted:
  - **X4K3, Absorbed:** the quote is "Hi, it's Ana," but the judge wrote "She said," where the story reads
    "Ana said,".
  - **59HU, Surprise:** the judge stopped at "He took it off." with a full stop. The story continues
    "and watched the two red lights go."
- Brief: 30 PASS, 7 FAIL.

**Gemini Neon** (`gemini_neon_*`) — substitute for Gemini Hydrogen

- Own story: 3CKN, **dropped**. Ranked 14th in its raw ranking.
- Quotes: 86 fragments checked, all 86 match. Its notes use longer quotes and "..." to join separate
  passages. Each fragment was checked on its own, so the joins are not verified as continuous text.
- Brief: 21 PASS, 16 FAIL.
- **Why this judge:** Gemini Hydrogen has been retired from the app. The pre-registered plan named it, so
  this is a deviation from that plan. The 32-story Gemini Hydrogen run stays archived and is not counted.

## Agreement

Spearman between judges, over all 37 stories:

| | Gemini Neon | GLM 5.3 | GPT 6.2 Sol | Muse Spark 1.3 | Grok 4.7 |
|---|--:|--:|--:|--:|--:|
| **Gemini Neon** | — | 0.80 | 0.88 | 0.93 | 0.92 |
| **GLM 5.3** | 0.80 | — | 0.73 | 0.80 | 0.79 |
| **GPT 6.2 Sol** | 0.88 | 0.73 | — | 0.80 | 0.80 |
| **Muse Spark 1.3** | 0.93 | 0.80 | 0.80 | — | 0.91 |
| **Grok 4.7** | 0.92 | 0.79 | 0.80 | 0.91 | — |

For comparison, the archived judges' run-to-run stability on the 32-story set was 0.81 to 0.91.

GLM 5.3 is the least aligned with the rest. Its largest gaps with GPT 6.2 Sol are GPT-6 Astra (GLM 28th,
Sol 6th), Qwen 4 35B (high reasoning) (GLM 7th, Sol 25th) and GPT 6.1 Sol (GLM 25th, Sol 7th).

## Still needed

**`build_leaderboard.py` has not been updated.** Its `JUDGES` list still names the archived judges, and the
leaderboard has not been rebuilt. All five judges are now in, so the next step is to update that list, apply
the three own-story drops, build the leaderboard and rewrite the main `README.md`.

## Open items

- **Judge substitution.** Gemini Neon replaces Gemini Hydrogen. The plan named Gemini Hydrogen before any
  results were in, so this is a change of judge, not a re-run. It is recorded here so the leaderboard can say so.
- **Own-story drops.** GPT 6.2 Sol: CSOR. GLM 5.3: V2QP. Gemini Neon: 3CKN. Grok 4.7: none.
- **Possible same-family preference.** GPT 6.2 Sol places the nine GPT/Sol/Astra-named stories an average of
  3.2 ranks higher than Muse Spark does. GLM 5.4 (59HU) is ranked 2nd by both GLM 5.3 and Muse Spark, 5th by
  GPT 6.2 Sol and 13th by Grok 4.7. Gemini Neon ranks the two Gemini-named stories (Gemini Argon 15th,
  Gemini Helium High 13th) in the same range as the other judges. Grouping by model name is suggestive only.

## Checks on every judgment

- All 37 codes present, ranks 1 to 37 unique, scores within 1 to 7, brief flags PASS or FAIL.
- Quotes are checked against the story text with quote marks, apostrophes and dashes ignored.
- Notes are kept as submitted. Where a quote differs, the entry above says how.
