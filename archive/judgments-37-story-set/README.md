# Judgments: the 37-story set

Six judges, one run each on the 37-story set. These produced the leaderboard that the main `README.md` still shows.

They are **not counted** for the current set. The set has since grown to 39 stories, and a rank out of 37 is not
comparable with a rank out of 39, so these runs were archived rather than merged.

The rest of this page is the judgments README as it stood for the 37-story set.

The judgments for the **37-story** set. The earlier 32-story judgments are in
[archive/judgments-32-story-set](../judgments-32-story-set/) and the 31-story
judgments before them in [archive/judgments-31-story-set](../judgments-31-story-set/).
Neither is counted: they cover different sets, so their ranks are not comparable with these.

## Files

For each judge, named by its slug:

- `<slug>_raw.csv`: the ranking, scores and brief check, as submitted.
- `<slug>_raw_notes.md`: the notes as submitted.
- `<slug>_notes.md`: the same notes with one line per story (Absorbed, Skim, Surprise), used for the quote checks.

## Judges

All six judges have run on the 37-story set. Gemini Neon is a substitute for Gemini Hydrogen; see below.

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

**Opus 5.5** (`opus_5_5_*`)

- Own story: 3PS6, **dropped**. Ranked 7th in its raw ranking.
- Quotes: 106 checked, all 106 match.
- Brief: 25 PASS, 12 FAIL.
- Notes were submitted in the bold-banner layout and are kept that way.

## Agreement

Spearman between judges, over the stories both judges ranked, **with each judge's own story left out**.
Each pair is re-ranked within the shared stories before the correlation is taken.

| | GLM 5.3 | GPT 6.2 Sol | Muse Spark 1.3 | Grok 4.7 | Gemini Neon | Opus 5.5 |
|---|--:|--:|--:|--:|--:|--:|
| **GLM 5.3** | — | 0.75 | 0.81 | 0.80 | 0.81 | 0.84 |
| **GPT 6.2 Sol** | 0.75 | — | 0.79 | 0.78 | 0.88 | 0.86 |
| **Muse Spark 1.3** | 0.81 | 0.79 | — | 0.91 | 0.93 | 0.92 |
| **Grok 4.7** | 0.80 | 0.78 | 0.91 | — | 0.93 | 0.92 |
| **Gemini Neon** | 0.81 | 0.88 | 0.93 | 0.93 | — | 0.93 |
| **Opus 5.5** | 0.84 | 0.86 | 0.92 | 0.92 | 0.93 | — |

For comparison, the archived judges' run-to-run stability on the 32-story set was 0.81 to 0.91.

GLM 5.3 is the least aligned with the rest (0.75 to 0.84). Its largest gaps with GPT 6.2 Sol are GPT-6 Astra
(GLM 28th, Sol 6th), Qwen 4 35B (high reasoning) (GLM 7th, Sol 25th) and GPT 6.1 Sol (GLM 25th, Sol 7th).

## Still needed

Nothing on the judging side. `build_leaderboard.py` now runs over all six judges, drops each judge's own story,
and rebuilds `judging/leaderboard.md`, `category-averages.md`, `leaderboard.csv`, `scores.csv` and the tables in the main `README.md`.

## Bias checks

Over the 37 stories, using each story's median counted rank:

- **Position in the reading pack:** Spearman **+0.06**. Where a story sat in the pack is essentially
  unrelated to how it ranked. The earlier, unshuffled 32-story run showed +0.28. The order every judge
  read is in [../../judging/reading_order_37.txt](../../judging/reading_order_37.txt).
- **Word count:** Spearman **-0.35**. Longer stories rank somewhat better. The brief asked for
  1,700 to 2,300 words and eight stories exceed that ceiling, the longest at 3,670 words. The judge
  prompt tells judges that length is not a quality, so this is worth watching rather than correcting for.

## Open items

- **Judge substitution.** Gemini Neon replaces Gemini Hydrogen. The plan named Gemini Hydrogen before any
  results were in, so this is a change of judge, not a re-run. It is recorded here so the leaderboard can say so.
- **Own-story drops.** GPT 6.2 Sol: CSOR. GLM 5.3: V2QP. Gemini Neon: 3CKN. Opus 5.5: 3PS6. Grok 4.7: none. Each dropped score is removed from the derived outputs, including `scores.csv`. The raw submissions keep it, as submitted.
- **Possible same-family preference.** GPT 6.2 Sol places the nine GPT/Sol/Astra-named stories an average of
  3.2 ranks higher than Muse Spark does. GLM 5.4 (59HU) is ranked 2nd by both GLM 5.3 and Muse Spark, 5th by
  GPT 6.2 Sol and 13th by Grok 4.7. Gemini Neon ranks the two Gemini-named stories (Gemini Argon 15th,
  Gemini Helium High 13th) in the same range as the other judges. Grouping by model name is suggestive only.

## Checks on every judgment

- All 37 codes present, ranks 1 to 37 unique, scores within 1 to 7, brief flags PASS or FAIL.
- Quotes are checked against the story text with quote marks, apostrophes and dashes ignored.
- Notes are kept as submitted. Where a quote differs, the entry above says how.
