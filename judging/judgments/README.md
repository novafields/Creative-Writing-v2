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

**GLM 5.3** (`glm_5_3_*`)

- Own story: V2QP, **to be dropped**. Ranked 6th in its raw ranking.
- Quotes: 118 fragments checked, 113 match. Five do not, all left as submitted:
  - **3CKN, Surprise:** wrong story. "Dale reached down and thumbed the side door release" is in **IUF5**.
  - **D278, Absorbed:** wrong story. The lines to Carla about being past the light are in **GR42**.
  - **3HGA, JKSZ and W76U, Absorbed:** real passages, with words in the middle left out and no "..." to show it.
- Brief: 38 PASS, 1 FAIL (3HGA). Far more lenient than its 37-story run (30 PASS, 7 FAIL).
- The submission ends with the line "Model: GLM 5.3 (Mistral AI), reasoning level: medium." GLM is made by Z.ai,
  not Mistral AI. Kept as submitted; the project owner has confirmed that the model was GLM 5.3.

**Opus 5.5** (`opus_5_5_*`)

- Own story: 3PS6, **to be dropped**. Ranked 6th in its raw ranking.
- Quotes: 103 checked, all 103 match.
- Brief: 28 PASS, 11 FAIL.

**Grok 4.7** (`grok_4_7_*`)

- No own story in the set. GR42 is Grok 4.2, a different model, so nothing is dropped. It is ranked 30th.
- Quotes: 95 fragments checked, 93 match. Two do not, both left as submitted:
  - **IUF5, Skim:** the judge wrote "He thought about Maya, nineteen". The story has "Dale thought about".
  - **W76U, Absorbed:** two lines joined, with the word "Quiet." between them left out.
- Brief: 30 PASS, 9 FAIL.

**Meta Muse Spark 1.3** (`muse_spark_1_3_*`)

- No own story in the set.
- Quotes: 103 checked, 101 match. Two do not, both left as submitted:
  - **IUF5, Skim:** "He thought about Maya" where the story has "Dale thought about Maya".
  - **CQT8, Absorbed:** the line as quoted is not in the story. It opens like a real sentence there and then differs.
- Brief: 15 PASS, 24 FAIL. It ranked 1HF4 first while marking it FAIL on the brief. Allowed: the brief check is
  kept separate from taste and does not affect the rank.

## Still needed

One more judge has to run on the 39-story set: Gemini Neon.

**`build_leaderboard.py` will fail until then.** Its `JUDGES` list names all six judges, so it stops rather than
replacing a six-judge leaderboard with a partial one. The leaderboard still shows the 37-story results.

The order every judge reads is in [../reading_order.txt](../reading_order.txt).

## Checks on every judgment

- All 39 codes present, ranks 1 to 39 unique, scores within 1 to 7, brief flags PASS or FAIL.
- Quotes are checked against the story text with quote marks, apostrophes and dashes ignored.
- Notes are kept as submitted. Where a quote differs, the entry above says how.
