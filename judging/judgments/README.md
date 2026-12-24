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

## Judges

All six judges have run on the 39-story set. Qwen 4 Max is a substitute for Gemini Neon; see below.

**GPT 6.2 Sol** (`gpt_6_2_sol_*`)

- Own story: CSOR, **dropped**. Ranked 6th in its raw ranking.
- Quotes: 100 checked, all 100 match.
- Brief: 13 PASS, 26 FAIL.

**GLM 5.3** (`glm_5_3_*`)

- Own story: V2QP, **dropped**. Ranked 6th in its raw ranking.
- Quotes: 118 fragments checked, 113 match. Five do not, all left as submitted:
  - **3CKN, Surprise:** wrong story. "Dale reached down and thumbed the side door release" is in **IUF5**.
  - **D278, Absorbed:** wrong story. The lines to Carla about being past the light are in **GR42**.
  - **3HGA, JKSZ and W76U, Absorbed:** real passages, with words in the middle left out and no "..." to show it.
- Brief: 38 PASS, 1 FAIL (3HGA). Far more lenient than its 37-story run (30 PASS, 7 FAIL).
- The submission ends with the line "Model: GLM 5.3 (Mistral AI), reasoning level: medium." GLM is made by Z.ai,
  not Mistral AI. Kept as submitted; the project owner has confirmed that the model was GLM 5.3.

**Opus 5.5** (`opus_5_5_*`)

- Own story: 3PS6, **dropped**. Ranked 6th in its raw ranking.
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
  - **CQT8, Absorbed:** two sentences from different parts of the story, joined into one.
- Brief: 15 PASS, 24 FAIL. It ranked 1HF4 first while marking it FAIL on the brief. Allowed: the brief check is
  kept separate from taste and does not affect the rank.

**Qwen 4 Max** (`qwen_4_max_*`): substitute for Gemini Neon

- Own story: D4DR, **dropped**. Ranked 2nd in its raw ranking.
- Quotes: 108 fragments checked, 105 match. Three do not, all minor and left as submitted:
  - **KFEB, Skim:** "He'd seen" where the story has "He had seen".
  - **D4DR and 1HF4, Absorbed:** a speech tag in the middle ("he said", "Theo said") left out.
- Brief: 35 PASS, 4 FAIL.
- **Change of judge:** Gemini Neon judged the 37-story set and was expected here too. The project owner used
  Qwen 4 Max as the sixth judge instead. The change was made after the other five results were in, and Qwen 4 Max
  is itself one of the top stories, so its own story is counted by five judges rather than six.

## Agreement

Spearman between judges, over the stories both judges ranked, **with each judge's own story left out**.
Each pair is re-ranked within the shared stories before the correlation is taken.

| | GPT 6.2 Sol | GLM 5.3 | Opus 5.5 | Grok 4.7 | Muse Spark 1.3 | Qwen 4 Max |
|---|--:|--:|--:|--:|--:|--:|
| **GPT 6.2 Sol** | — | 0.81 | 0.92 | 0.91 | 0.78 | 0.87 |
| **GLM 5.3** | 0.81 | — | 0.86 | 0.84 | 0.71 | 0.85 |
| **Opus 5.5** | 0.92 | 0.86 | — | 0.97 | 0.90 | 0.91 |
| **Grok 4.7** | 0.91 | 0.84 | 0.97 | — | 0.89 | 0.88 |
| **Muse Spark 1.3** | 0.78 | 0.71 | 0.90 | 0.89 | — | 0.80 |
| **Qwen 4 Max** | 0.87 | 0.85 | 0.91 | 0.88 | 0.80 | — |

## Bias checks

Over the 39 stories, using each story's median counted rank:

- **Position in the reading pack:** Spearman **-0.12**, a weak relationship. The order every judge read is in
  [../reading_order.txt](../reading_order.txt).
- **Word count:** Spearman **-0.30**. Longer stories rank somewhat better.
- **Same family:** Opus 5.5 gives the eight other Claude stories an average rank of 13.0, against 13.5 across the five
  non-Claude judges (12.0 to 14.9). GPT 6.2 Sol and GLM 5.3 both place them higher than Opus 5.5 does.

## Checks on every judgment

- All 39 codes present, ranks 1 to 39 unique, scores within 1 to 7, brief flags PASS or FAIL.
- Quotes are checked against the story text with quote marks, apostrophes and dashes ignored.
- Notes are kept as submitted. Where a quote differs, the entry above says how.
