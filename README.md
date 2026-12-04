# One brief, 32 stories: a reader-ranking comparison

This repo holds the stories and the judging. The earlier 31-story judgments are archived in [archive/judgments-31-story-set](archive/judgments-31-story-set/), because the rubric has changed. A first, preliminary leaderboard from five judges on the 32 stories is in [judging/leaderboard.md](judging/leaderboard.md).

The first comparison, with seven judges, 29 stories and a 22-trait rubric, is in [Creative-Writing-V1](https://github.com/novafields/Creative-Writing-V1).

## Status

- **Previous results:** archived in [archive/judgments-31-story-set](archive/judgments-31-story-set/). They covered 31 stories and are not counted. The earlier prompt is kept in [archive/previous_judge_prompt.txt](archive/previous_judge_prompt.txt).
- **Current rubric:** the [reader rubric](judging/rubric.md), a research-based set of twelve reader traits, with a fixed protocol. Five judges have ranked all 32 stories. Qwen 4 Max and Opus 5.5 have not yet ranked the 32-story set, so they are not counted. The leaderboard is preliminary: one run per judge, not shuffled. See [judging/leaderboard.md](judging/leaderboard.md).

## Preliminary leaderboard

Five judges, one run each on the 32-story set, using the research-based prompt. Ranked by median rank, with each judge's own story left out. This is a first result: the stories were not shuffled per judge. Full details are in [judging/leaderboard.md](judging/leaderboard.md).

<!-- leaderboard:start -->
| Rank | Model | Story | Median rank | Range | Judges | Brief PASS | Enjoyment avg (/7) |
|--:|---|---|--:|--:|--:|--:|--:|
| 1 | [Qwen 4 Max](stories/qwen-4-max.txt) | D4DR | 1 | 1–10 | 5 | 5/5 | 6.8 |
| 2 | [Astra 6.2](stories/astra-6-2.txt) | QGGU | 3 | 1–7 | 5 | 5/5 | 6.8 |
| 3 | [GLM 5.3](stories/glm-5-3.txt) | V2QP | 4 | 2–6 | 4 | 3/4 | 6.8 |
| 4 | [Opus 5.5](stories/opus-5-5.txt) | 3PS6 | 4 | 3–14 | 5 | 3/5 | 6.4 |
| 5 | [Fable 5.2](stories/fable-5-2.txt) | 7GRG | 5 | 2–13 | 5 | 3/5 | 6.6 |
| 6 | [Gemini Argon](stories/gemini-argon.txt) | C4P6 | 7 | 5–18 | 5 | 4/5 | 5.4 |
| 7 | [Opus 5](stories/opus-5.txt) | LD9O | 8 | 4–18 | 5 | 1/5 | 5.6 |
| 8 | [6.2 Sol](stories/6-2-sol.txt) | CSOR | 8.5 | 3–14 | 4 | 4/4 | 6.2 |
| 9 | [Sonnet 5.5](stories/sonnet-5-5.txt) | AFUH | 9 | 8–17 | 5 | 2/5 | 5.6 |
| 10 | [Meta Wonder](stories/meta-wonder.txt) | TE8T | 10 | 4–17 | 5 | 4/5 | 5.6 |
| 11 | [Kimi K3.1 Pro](stories/kimi-k3-1-pro.txt) | KYQJ | 10 | 6–15 | 5 | 5/5 | 6.0 |
| 12 | [Gemini Neon](stories/gemini-neon.txt) | 3CKN | 10 | 5–19 | 5 | 4/5 | 5.6 |
| 13 | [GPT 5.5](stories/gpt-5-5.txt) | PRFK | 12 | 10–15 | 5 | 3/5 | 5.4 |
| 14 | [Qwen 4 35B (high reasoning)](stories/qwen-4-35b-high-reasoning.txt) | S0YJ | 12 | 5–23 | 5 | 1/5 | 5.2 |
| 15 | [Fable 5.1](stories/fable-5-1.txt) | CSCE | 14 | 8–17 | 5 | 1/5 | 5.6 |
| 16 | [DeepSeek 4.1 Flash](stories/deepseek-4-1-flash.txt) | SL1O | 15 | 7–20 | 5 | 3/5 | 5.2 |
| 17 | [GPT-6 Astra](stories/gpt-6-astra.txt) | 3C0G | 16 | 7–21 | 5 | 5/5 | 5.4 |
| 18 | [GPT 6.1 Sol](stories/gpt-6-1-sol.txt) | 5864 | 17 | 7–20 | 5 | 3/5 | 5.4 |
| 19 | [Grok 4.2](stories/grok-4-2.txt) | GR42 | 17 | 16–24 | 5 | 2/5 | 4.4 |
| 20 | [GPT 5.6 Sol](stories/gpt-5-6-sol.txt) | R06I | 19 | 12–20 | 5 | 5/5 | 5.0 |
| 21 | [Luna 6](stories/luna-6.txt) | KFEB | 20 | 15–22 | 5 | 3/5 | 4.2 |
| 22 | [Meta Ember](stories/meta-ember.txt) | IUF5 | 22 | 11–27 | 5 | 1/5 | 4.0 |
| 23 | [Opus 4.6 Max](stories/opus-4-6-max.txt) | JKSZ | 22 | 19–24 | 5 | 3/5 | 4.2 |
| 24 | [GPT 6 Sol](stories/gpt-6-sol.txt) | R4C7 | 23 | 19–25 | 5 | 3/5 | 4.0 |
| 25 | [Sonnet 4.5](stories/sonnet-4-5.txt) | CQT8 | 24 | 24–27 | 5 | 1/5 | 3.2 |
| 26 | [Mistral Large 4](stories/mistral-large-4.txt) | C5JB | 26 | 23–28 | 5 | 3/5 | 3.0 |
| 27 | [Hemingway1 AI](stories/hemingway1-ai.txt) | RJYZ | 26 | 25–27 | 5 | 2/5 | 3.0 |
| 28 | [Qwen 3.8 27B](stories/qwen-3-8-27b.txt) | ERZS | 28 | 25–29 | 5 | 1/5 | 2.6 |
| 29 | [Mistral Small 4](stories/mistral-small-4.txt) | D278 | 29 | 29–30 | 5 | 1/5 | 2.2 |
| 30 | [GPT-4o (2024-11-20 build)](stories/gpt-4o-2024-11-20-build.txt) | G4O1 | 30 | 27–31 | 5 | 0/5 | 2.2 |
| 31 | [Qwen 3.8 27B Trained (fiction craft skill)](stories/qwen-3-8-27b-trained-fiction-craft-skill.txt) | OC3L | 30 | 28–31 | 5 | 2/5 | 2.0 |
| 32 | [Hemmingway 1.5](stories/hemmingway-1-5.txt) | 3HGA | 32 | 31–32 | 5 | 0/5 | 1.2 |
<!-- leaderboard:end -->

How to read the table:

- **Rank** orders stories by median rank across the judges. Ties on the median go to the mean rank.
- **Median rank** is the middle of the ranks the judges gave, after each judge's own story is left out and its other ranks are recounted. Lower is better.
- **Range** is the best and worst rank any judge gave. A wide range means the judges disagreed.
- **Judges** is how many judges counted: 4 where one of them wrote the story, otherwise 5.
- **Brief PASS** is how many judges said the story includes the brief's required events and details. It doesn't affect the rank.
- **Enjoyment avg** is the judges' average overall enjoyment, from 1 to 7.

Each story's average in every category is in [category averages](judging/category-averages.md). Every individual score is in [judging/scores.csv](judging/scores.csv).

## The twelve reader traits

Each judge scores every story from 1 to 7 on these traits. The scores don't set the rank. The rank comes from the judge's ordering of all 32 stories. Each trait comes from one of three sources: reading-absorption research, reader-feeling research, or craft teaching. The craft-teaching traits haven't been tested as reader scales.

**Absorption** (Story World Absorption Scale, Kuijpers et al. 2014; Transportation Scale, Green & Brock 2000)

- **Attention:** how completely the story held the reader's attention. Attention is the first thing these scales measure, and it's the base for the rest of the absorption experience.
- **World:** how much the reader felt inside the story's world. The scales treat being drawn into a story's world as its own dimension, separate from attention.
- **Picture:** how vividly the reader could see and hear the story. Mental imagery is one of the four dimensions of the Story World Absorption Scale.
- **Feeling:** how strongly the reader felt what the characters felt. Emotional engagement is another dimension of the same scale.

**Reader feelings** (Brewer & Lichtenstein 1982, structural-affect theory)

- **Suspense:** how much the reader wanted to find out how the story would turn out. The theory says stories entertain through suspense, curiosity and surprise.
- **Curiosity:** how much the story held something back that the reader wanted to work out, without leaving them confused about what happened. The theory separates this kind of withholding from surprise.
- **Surprise:** something unexpected that still followed from what came before. A score of 1 means nothing surprised the reader, or the surprise felt random. Aristotle makes the same point in the *Poetics*: the best surprises feel inevitable in hindsight.

**Language** (foregrounding research, Miall & Kuiken 1994)

- **Striking:** how often the wording made the reader slow down and feel something. In their studies, readers read unusual language more slowly and rated it as more striking and more emotional.

**Story craft** (craft teaching, not yet tested as reader scales)

- **Drive:** whether the main character wanted something and acted on it, so the story turned on their choices instead of the character watching events happen. Viewpoint problems like this are a common failure in new fiction, so we wanted a way to measure it.
- **Progress:** how clearly the reader sensed where the story was heading. In version 1, Meandering was one of the few traits that didn't just track the overall score (correlation 0.68, compared with 0.9 or more for most traits), so direction may be a separate quality.
- **Afterglow:** how much the ending stayed with the reader. It's a proxy for the impact the absorption research describes, not a validated item. Judges read all 32 stories in one pass, so this measures how strongly the ending registers while reading, not how well it's remembered later.

**Overall**

- **Enjoyment:** how much the reader enjoyed the story overall. Kuijpers et al. (2014) found that absorption predicts enjoyment, so this is the direct check on whether the other traits are measuring something readers care about. A trait that tracks enjoyment almost exactly adds little on its own.

For the full wording the judges see, see [the rubric](judging/rubric.md).

## Reader trait scores

Each judge's score for each of the 12 reader traits (1 to 7), averaged over the judges counted for each story. Trait averages aren't used for the rank. Every individual score is in [judging/scores.csv](judging/scores.csv).

<!-- traits:start -->
| Rank | Model | Attention | World | Picture | Feeling | Drive | Suspense | Progress | Curiosity | Surprise | Striking language | Afterglow | Enjoyment |
|--:|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 1 | [Qwen 4 Max](stories/qwen-4-max.txt) | 6.8 | 6.6 | 6.6 | 6.2 | 6.8 | 6.4 | 6.4 | 5.8 | 6.2 | 6.0 | 6.8 | 6.8 |
| 2 | [Astra 6.2](stories/astra-6-2.txt) | 6.6 | 6.8 | 7.0 | 6.2 | 5.6 | 5.4 | 6.2 | 6.2 | 5.4 | 6.8 | 6.4 | 6.8 |
| 3 | [GLM 5.3](stories/glm-5-3.txt) | 6.2 | 6.5 | 6.5 | 6.5 | 6.2 | 5.5 | 6.2 | 5.8 | 5.0 | 6.5 | 6.5 | 6.8 |
| 4 | [Opus 5.5](stories/opus-5-5.txt) | 6.4 | 6.2 | 6.6 | 6.0 | 6.2 | 6.0 | 6.0 | 6.0 | 5.2 | 5.8 | 6.8 | 6.4 |
| 5 | [Fable 5.2](stories/fable-5-2.txt) | 6.4 | 6.2 | 6.0 | 6.4 | 5.6 | 5.6 | 5.8 | 5.6 | 5.2 | 6.0 | 6.6 | 6.6 |
| 6 | [Gemini Argon](stories/gemini-argon.txt) | 5.4 | 6.6 | 6.6 | 5.4 | 5.6 | 5.4 | 5.6 | 6.0 | 5.8 | 5.2 | 5.4 | 5.4 |
| 7 | [Opus 5](stories/opus-5.txt) | 5.6 | 6.0 | 5.6 | 5.4 | 5.4 | 5.0 | 5.4 | 5.4 | 4.4 | 6.2 | 5.4 | 5.6 |
| 8 | [6.2 Sol](stories/6-2-sol.txt) | 6.5 | 6.5 | 6.5 | 5.5 | 5.5 | 5.2 | 5.8 | 6.0 | 5.0 | 6.5 | 5.8 | 6.2 |
| 9 | [Sonnet 5.5](stories/sonnet-5-5.txt) | 5.6 | 5.8 | 6.0 | 5.6 | 5.2 | 4.8 | 5.4 | 5.2 | 4.4 | 5.8 | 5.8 | 5.6 |
| 10 | [Meta Wonder](stories/meta-wonder.txt) | 5.6 | 6.2 | 6.2 | 5.6 | 5.8 | 5.0 | 5.4 | 5.2 | 4.0 | 5.4 | 5.6 | 5.6 |
| 11 | [Kimi K3.1 Pro](stories/kimi-k3-1-pro.txt) | 5.6 | 5.8 | 6.0 | 6.0 | 5.8 | 5.4 | 5.8 | 5.6 | 5.6 | 5.2 | 6.2 | 6.0 |
| 12 | [Gemini Neon](stories/gemini-neon.txt) | 5.6 | 6.4 | 6.4 | 5.4 | 5.8 | 5.2 | 5.8 | 5.2 | 4.2 | 5.2 | 5.6 | 5.6 |
| 13 | [GPT 5.5](stories/gpt-5-5.txt) | 5.4 | 5.6 | 5.6 | 5.4 | 6.4 | 5.4 | 5.6 | 5.0 | 4.4 | 4.8 | 5.2 | 5.4 |
| 14 | [Qwen 4 35B (high reasoning)](stories/qwen-4-35b-high-reasoning.txt) | 5.2 | 5.2 | 5.4 | 5.2 | 5.2 | 4.4 | 4.6 | 5.0 | 4.4 | 5.4 | 4.8 | 5.2 |
| 15 | [Fable 5.1](stories/fable-5-1.txt) | 5.8 | 5.8 | 5.8 | 5.4 | 5.6 | 4.8 | 5.6 | 5.2 | 5.2 | 5.6 | 5.4 | 5.6 |
| 16 | [DeepSeek 4.1 Flash](stories/deepseek-4-1-flash.txt) | 5.2 | 5.4 | 5.4 | 5.2 | 6.0 | 4.6 | 5.0 | 4.8 | 4.8 | 5.0 | 5.2 | 5.2 |
| 17 | [GPT-6 Astra](stories/gpt-6-astra.txt) | 5.4 | 5.8 | 5.8 | 5.2 | 5.0 | 4.6 | 5.4 | 4.6 | 3.8 | 5.4 | 5.2 | 5.4 |
| 18 | [GPT 6.1 Sol](stories/gpt-6-1-sol.txt) | 5.4 | 5.6 | 5.6 | 5.2 | 5.4 | 5.0 | 5.4 | 4.6 | 4.4 | 5.0 | 5.0 | 5.4 |
| 19 | [Grok 4.2](stories/grok-4-2.txt) | 5.2 | 4.6 | 5.0 | 4.2 | 5.2 | 5.8 | 4.8 | 4.8 | 5.4 | 3.6 | 3.8 | 4.4 |
| 20 | [GPT 5.6 Sol](stories/gpt-5-6-sol.txt) | 5.0 | 5.4 | 5.0 | 4.8 | 5.2 | 4.6 | 4.8 | 4.8 | 3.8 | 4.8 | 4.8 | 5.0 |
| 21 | [Luna 6](stories/luna-6.txt) | 4.4 | 5.0 | 4.8 | 4.4 | 4.2 | 4.6 | 4.4 | 5.2 | 4.6 | 3.8 | 4.4 | 4.2 |
| 22 | [Meta Ember](stories/meta-ember.txt) | 4.2 | 4.4 | 4.4 | 4.0 | 4.2 | 3.8 | 4.2 | 3.6 | 2.8 | 4.0 | 4.0 | 4.0 |
| 23 | [Opus 4.6 Max](stories/opus-4-6-max.txt) | 4.2 | 4.8 | 4.8 | 4.2 | 4.2 | 3.8 | 4.4 | 3.6 | 2.6 | 4.2 | 4.0 | 4.2 |
| 24 | [GPT 6 Sol](stories/gpt-6-sol.txt) | 4.0 | 4.8 | 4.8 | 4.0 | 3.8 | 3.6 | 4.0 | 3.8 | 2.0 | 3.6 | 3.4 | 4.0 |
| 25 | [Sonnet 4.5](stories/sonnet-4-5.txt) | 3.8 | 4.0 | 4.2 | 3.4 | 4.2 | 3.4 | 3.8 | 3.0 | 2.2 | 2.8 | 2.8 | 3.2 |
| 26 | [Mistral Large 4](stories/mistral-large-4.txt) | 3.4 | 3.6 | 3.4 | 3.2 | 3.4 | 3.2 | 3.6 | 3.0 | 2.2 | 2.8 | 2.8 | 3.0 |
| 27 | [Hemingway1 AI](stories/hemingway1-ai.txt) | 3.2 | 3.4 | 4.2 | 3.0 | 3.6 | 2.8 | 2.8 | 3.0 | 2.2 | 3.6 | 2.8 | 3.0 |
| 28 | [Qwen 3.8 27B](stories/qwen-3-8-27b.txt) | 3.0 | 3.6 | 3.6 | 2.8 | 2.2 | 2.2 | 2.4 | 2.8 | 1.6 | 2.8 | 2.4 | 2.6 |
| 29 | [Mistral Small 4](stories/mistral-small-4.txt) | 2.4 | 2.4 | 2.8 | 2.4 | 2.8 | 2.8 | 2.2 | 2.4 | 1.6 | 2.0 | 1.6 | 2.2 |
| 30 | [GPT-4o (2024-11-20 build)](stories/gpt-4o-2024-11-20-build.txt) | 2.4 | 2.6 | 2.6 | 2.4 | 2.2 | 2.2 | 2.4 | 2.0 | 1.2 | 1.8 | 1.6 | 2.2 |
| 31 | [Qwen 3.8 27B Trained (fiction craft skill)](stories/qwen-3-8-27b-trained-fiction-craft-skill.txt) | 2.6 | 3.6 | 3.6 | 2.8 | 2.2 | 2.2 | 1.8 | 2.4 | 1.2 | 2.8 | 2.0 | 2.0 |
| 32 | [Hemmingway 1.5](stories/hemmingway-1-5.txt) | 1.4 | 1.4 | 1.4 | 1.4 | 2.4 | 1.8 | 2.0 | 1.4 | 1.4 | 1.0 | 1.0 | 1.2 |
<!-- traits:end -->

## Limits

- **Judges are AI.** They may favour polish or their own style. A human check is still needed.
- **Quotes.** A few quotes in the judges' notes differ slightly from the stories, in wording or punctuation. The notes are kept as submitted.
- **The human check is planned, not done.** The [pairwise prompt](archive/pairwise_prompt.txt) is kept for a head-to-head vote with readers.

## Files

- [judging/rubric.md](judging/rubric.md): the twelve reader traits and the brief check, as the judges see them
- [judging/](judging/README.md): the protocol, the research behind each trait and the judgments collected so far
- [judging/leaderboard.md](judging/leaderboard.md): the preliminary leaderboard, built by [judging/build_leaderboard.py](judging/build_leaderboard.py)
- [archive/previous_judge_prompt.txt](archive/previous_judge_prompt.txt): the previous prompt, kept for reference
- [archive/judgments-31-story-set](archive/judgments-31-story-set/): the earlier 31-story judgments, not counted
- [archive/pairwise_prompt.txt](archive/pairwise_prompt.txt): the head-to-head prompt, for a planned human vote
- [judging/scores.csv](judging/scores.csv): every judge's score in every category for every story
- [judging/category-averages.md](judging/category-averages.md): each story's average in every category
- [stories/](stories/): each story's text, named by model
- [source/](source/): the story key and the anonymized stories
- [scripts/check_links.py](scripts/check_links.py): checks every link in the repo

## Context length

All 32 stories together come to about 70,000 words, or roughly 90,000 tokens with the prompt. A judge needs a context window of at least 128,000 tokens.

## License

Stories, judge notes and data: [CC BY 4.0](LICENSE-DATA.md). Scripts: [MIT](LICENSE).

## Checking

Run `python3 scripts/check_links.py`.
