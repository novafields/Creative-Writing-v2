# Judgments

The judgments the leaderboard counts: five judges, each ranking the 32 stories with the research-based prompt. The earlier 31-story judgments are in [archive/judgments-31-story-set](../../archive/judgments-31-story-set/) and are not counted.

## Files

For each judge, named by its slug:

- `<slug>_raw.csv`: the ranking, scores and brief check, as submitted.
- `<slug>_raw_notes.md`: the notes as submitted, where the judge used the block format.
- `<slug>_notes.md`: the same notes with one line per story (Absorbed, Skim, Surprise), used for the quote checks.

## Judges counted

**GLM 5.3** (`glm_5_3_*`, second run on the 32 stories)

- Own story: V2QP, dropped. It is ranked 8th in its raw ranking.
- Quotes: 91 quoted passages checked. Four don't match exactly. D4DR and 3HGA are close, with small punctuation or phrase changes. OC3L's skim line is a composite of two sentences with some words changed. G4O1's skim line changes "Dale" to "He".
- Stability: Spearman 0.91 between its first and second runs, over the 31 shared stories. The first run is archived.

**Gemini Hydrogen** (`gemini_hydrogen_*`, second run on the 32 stories)

- No own story in the set.
- Quotes: 72 quoted passages checked, all 72 match the story text.
- Stability: Spearman 0.81 between its first and second runs. The first run is archived.

**GPT 6.2 Sol** (`gpt_6_2_sol_*`, one run)

- Own story: CSOR, dropped. The key names it "6.2 Sol", the same name as this judge with the "GPT" prefix. This is an assumption, not yet confirmed. CSOR is ranked 2nd in its raw ranking.
- Quotes: 78 quoted passages checked, all 78 match the story text.
- Surprise repeats Absorbed for KFEB, 5864, PRFK, AFUH and GR42. Those Surprise scores have less support in the notes.

**Meta Muse Spark 1.3** (`muse_spark_1_3_*`, second run on the 32 stories)

- No own story in the set.
- Quotes: 90 quoted passages checked, all 90 match the story text.
- Stability: Spearman 0.82 between its first and second runs, over the 31 shared stories. The first run is archived.

**Grok 4.7** (`grok_4_7_*`, one run)

- No own story. The key's GR42 is Grok 4.2, a different model.
- Quotes: 71 quoted passages checked, 69 match. Two do not:
  - IUF5: "He thought about Maya, nineteen". The story says "Dale thought about Maya".
  - RJYZ: the judge dropped "he said" from a dialogue line.
- Surprise repeats Absorbed for KFEB and GR42.
- Its preamble says it read "all 31 stories". Its ranking covers all 32.

## Not counted

- **Qwen 4 Max** and **Opus 5.5**: their 31-story judgments are archived. They need a 32-story run before they can join the leaderboard.

## Checks on every judgment

- All 32 codes present, ranks 1 to 32 unique, scores within 1 to 7, brief flags PASS or FAIL.
- Quotes are checked against the story text with quote marks, apostrophes and dashes ignored. Judges often wrap dialogue in single quotes, and the stories use curly double quotes.
- Notes are kept as submitted. Where a quote differs, the entry above says how.

## Open items

- `judge_prompt.txt` and `rubric.md` still say 31 stories, but the set has 32. Check which prompt each judge received before the next run.
- The GPT 6.2 Sol own-story call is an assumption (see above).
- Stories were not shuffled per judge, as the leaderboard page says.
