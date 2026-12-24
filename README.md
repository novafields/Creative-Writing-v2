# One brief, 39 stories: a reader-ranking comparison

This repo holds the stories and the judging. The earlier 31-story, 32-story and 37-story judgments are archived in [archive/judgments-31-story-set](archive/judgments-31-story-set/), [archive/judgments-32-story-set](archive/judgments-32-story-set/) and [archive/judgments-37-story-set](archive/judgments-37-story-set/), because the rubric and the set have changed. A preliminary leaderboard from six judges on the 39 stories is in [judging/leaderboard.md](judging/leaderboard.md).

The first comparison, with seven judges, 29 stories and a 22-trait rubric, is in [Creative-Writing-V1](https://github.com/novafields/Creative-Writing-V1).

## Status

- **Previous results:** archived in [archive/judgments-31-story-set](archive/judgments-31-story-set/), [archive/judgments-32-story-set](archive/judgments-32-story-set/) and [archive/judgments-37-story-set](archive/judgments-37-story-set/). They covered 31, 32 and 37 stories and are not counted. The earlier prompt is kept in [archive/previous_judge_prompt.txt](archive/previous_judge_prompt.txt).
- **Current rubric:** the [reader rubric](judging/rubric.md), a research-based set of twelve reader traits, with a fixed protocol. Six judges have ranked all 39 stories, one run each. Each judge's own story is left out of its ranking. Qwen 4 Max replaces Gemini Neon, which judged the 37-story set. The leaderboard is preliminary: one run per judge. The stories were shuffled once and every judge read that same order, which is recorded in [judging/reading_order.txt](judging/reading_order.txt). See [judging/leaderboard.md](judging/leaderboard.md).

## Preliminary leaderboard

Six judges, one run each on the 39-story set, using the research-based prompt. Ranked by median rank, with each judge's own story left out. This is a first result: the stories were shuffled once, but every judge read the same order rather than one order each. Full details are in [judging/leaderboard.md](judging/leaderboard.md).

<!-- leaderboard:start -->
| Rank | Model | Story | Median rank | Range | Judges | Brief PASS | Enjoyment avg (/7) |
|--:|---|---|--:|--:|--:|--:|--:|
| 1 | [Opus 5.6](stories/opus-5-6.txt) | 1HF4 | 1 | 1–3 | 6 | 4/6 | 7.0 |
| 2 | [6.3 Astra (medium)](stories/6-3-astra-medium.txt) | 6LYR | 2.5 | 1–14 | 6 | 5/6 | 6.7 |
| 3 | [Sonnet 5.6](stories/sonnet-5-6.txt) | G66Q | 3 | 1–4 | 6 | 5/6 | 7.0 |
| 4 | [Qwen 4 Max](stories/qwen-4-max.txt) | D4DR | 4 | 2–5 | 5 | 5/5 | 6.8 |
| 5 | [Astra 6.2](stories/astra-6-2.txt) | QGGU | 5.5 | 4–12 | 6 | 6/6 | 6.5 |
| 6 | [GLM 5.4](stories/glm-5-4.txt) | 59HU | 6.5 | 4–11 | 6 | 6/6 | 6.3 |
| 7 | [Fable 5.2](stories/fable-5-2.txt) | 7GRG | 8 | 4–17 | 6 | 4/6 | 5.8 |
| 8 | [Fable 5.1](stories/fable-5-1.txt) | CSCE | 9 | 6–12 | 6 | 2/6 | 5.8 |
| 9 | [GLM 5.3](stories/glm-5-3.txt) | V2QP | 9 | 6–13 | 5 | 4/5 | 5.8 |
| 10 | [Opus 5.5](stories/opus-5-5.txt) | 3PS6 | 11 | 2–18 | 5 | 3/5 | 6.2 |
| 11 | [Kimi K3.1 Pro](stories/kimi-k3-1-pro.txt) | KYQJ | 11 | 7–17 | 6 | 6/6 | 5.7 |
| 12 | [Sonnet 5.5](stories/sonnet-5-5.txt) | AFUH | 11.5 | 7–17 | 6 | 4/6 | 5.8 |
| 13 | [Meta Wonder](stories/meta-wonder.txt) | TE8T | 13.5 | 7–21 | 6 | 5/6 | 5.3 |
| 14 | [Opus 5](stories/opus-5.txt) | LD9O | 14.5 | 10–18 | 6 | 3/6 | 5.7 |
| 15 | [Gemini Neon](stories/gemini-neon.txt) | 3CKN | 15 | 6–28 | 6 | 5/6 | 5.3 |
| 16 | [DeepSeek 4.1 Flash](stories/deepseek-4-1-flash.txt) | SL1O | 16 | 8–17 | 6 | 5/6 | 5.7 |
| 17 | [GPT 6.1 Sol](stories/gpt-6-1-sol.txt) | 5864 | 17.5 | 8–25 | 6 | 5/6 | 5.5 |
| 18 | [6.2 Sol](stories/6-2-sol.txt) | CSOR | 19 | 10–20 | 5 | 5/5 | 6.0 |
| 19 | [Gemini Argon](stories/gemini-argon.txt) | C4P6 | 19 | 5–25 | 6 | 4/6 | 5.2 |
| 20 | [GPT-6 Astra](stories/gpt-6-astra.txt) | 3C0G | 19 | 11–22 | 6 | 6/6 | 5.3 |
| 21 | [GPT 5.5](stories/gpt-5-5.txt) | PRFK | 20 | 13–24 | 6 | 4/6 | 5.0 |
| 22 | [GPT 5.6 Sol](stories/gpt-5-6-sol.txt) | R06I | 22 | 15–27 | 6 | 6/6 | 5.0 |
| 23 | [Meta Ember](stories/meta-ember.txt) | IUF5 | 23 | 14–29 | 6 | 3/6 | 4.7 |
| 23 | [Mistral Flash 5 Max](stories/mistral-flash-5-max.txt) | 8KLN | 23 | 13–31 | 6 | 6/6 | 4.8 |
| 25 | [Gemini Helium High](stories/gemini-helium-high.txt) | W76U | 24 | 20–32 | 6 | 5/6 | 4.3 |
| 26 | [Luna 6](stories/luna-6.txt) | KFEB | 25.5 | 22–27 | 6 | 4/6 | 4.2 |
| 27 | [Opus 4.6 Max](stories/opus-4-6-max.txt) | JKSZ | 26.5 | 18–29 | 6 | 3/6 | 4.3 |
| 28 | [Qwen 4 35B (high reasoning)](stories/qwen-4-35b-high-reasoning.txt) | S0YJ | 27 | 8–30 | 6 | 2/6 | 4.3 |
| 29 | [Mistral Nano 5 Max](stories/mistral-nano-5-max.txt) | X4K3 | 27 | 21–31 | 6 | 5/6 | 4.0 |
| 30 | [GPT 6 Sol](stories/gpt-6-sol.txt) | R4C7 | 28.5 | 25–30 | 6 | 4/6 | 4.0 |
| 31 | [Grok 4.2](stories/grok-4-2.txt) | GR42 | 30.5 | 28–35 | 6 | 3/6 | 3.3 |
| 32 | [Hemingway1 AI](stories/hemingway1-ai.txt) | RJYZ | 31 | 22–32 | 6 | 5/6 | 3.5 |
| 33 | [Sonnet 4.5](stories/sonnet-4-5.txt) | CQT8 | 33 | 27–34 | 6 | 2/6 | 3.2 |
| 34 | [Qwen 3.8 27B](stories/qwen-3-8-27b.txt) | ERZS | 33.5 | 31–35 | 6 | 1/6 | 3.0 |
| 35 | [Mistral Large 4](stories/mistral-large-4.txt) | C5JB | 33.5 | 32–36 | 6 | 4/6 | 3.0 |
| 36 | [Qwen 3.8 27B Trained (fiction craft skill)](stories/qwen-3-8-27b-trained-fiction-craft-skill.txt) | OC3L | 36 | 30–37 | 6 | 2/6 | 2.0 |
| 37 | [Mistral Small 4](stories/mistral-small-4.txt) | D278 | 37 | 34–38 | 6 | 1/6 | 2.0 |
| 37 | [GPT-4o (2024-11-20 build)](stories/gpt-4o-2024-11-20-build.txt) | G4O1 | 37 | 35–37 | 6 | 3/6 | 2.2 |
| 39 | [Hemmingway 1.5](stories/hemmingway-1-5.txt) | 3HGA | 38 | 37–39 | 6 | 1/6 | 1.3 |
<!-- leaderboard:end -->

How to read the table:

- **Rank** orders stories by median rank across the judges. Ties on the median go to the mean rank.
- **Median rank** is the middle of the ranks the judges gave, after each judge's own story is left out and its other ranks are recounted. Lower is better.
- **Range** is the best and worst rank any judge gave. A wide range means the judges disagreed.
- **Judges** is how many judges counted: 5 where one of them wrote the story, otherwise 6.
- **Brief PASS** is how many judges said the story includes the brief's required events and details. It doesn't affect the rank.
- **Enjoyment avg** is the judges' average overall enjoyment, from 1 to 7.

Each story's average in every category is in [category averages](judging/category-averages.md). Every individual score is in [judging/scores.csv](judging/scores.csv).

## The twelve reader traits

Each judge scores every story from 1 to 7 on these traits. The scores don't set the rank. The rank comes from the judge's ordering of all 39 stories. Each trait comes from one of three sources: reading-absorption research, reader-feeling research, or craft teaching. The craft-teaching traits haven't been tested as reader scales.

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
- **Afterglow:** how much the ending stayed with the reader. It's a proxy for the impact the absorption research describes, not a validated item. Judges read all 39 stories in one pass, so this measures how strongly the ending registers while reading, not how well it's remembered later.

**Overall**

- **Enjoyment:** how much the reader enjoyed the story overall. Kuijpers et al. (2014) found that absorption predicts enjoyment, so this is the direct check on whether the other traits are measuring something readers care about. A trait that tracks enjoyment almost exactly adds little on its own.

For the full wording the judges see, see [the rubric](judging/rubric.md).

## Reader trait scores

Each judge's score for each of the 12 reader traits (1 to 7), averaged over the judges counted for each story. Trait averages aren't used for the rank. Every individual score is in [judging/scores.csv](judging/scores.csv).

<!-- traits:start -->
| Rank | Model | Attention | World | Picture | Feeling | Drive | Suspense | Progress | Curiosity | Surprise | Striking language | Afterglow | Enjoyment |
|--:|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 1 | [Opus 5.6](stories/opus-5-6.txt) | 7.0 | 6.8 | 6.8 | 6.8 | 6.3 | 6.2 | 6.7 | 6.5 | 6.2 | 6.8 | 7.0 | 7.0 |
| 2 | [6.3 Astra (medium)](stories/6-3-astra-medium.txt) | 6.7 | 6.8 | 6.7 | 6.2 | 5.5 | 5.0 | 5.8 | 5.7 | 5.8 | 6.3 | 6.5 | 6.7 |
| 3 | [Sonnet 5.6](stories/sonnet-5-6.txt) | 7.0 | 6.5 | 6.5 | 6.7 | 6.2 | 6.2 | 6.7 | 6.2 | 6.5 | 6.0 | 6.8 | 7.0 |
| 4 | [Qwen 4 Max](stories/qwen-4-max.txt) | 6.8 | 6.6 | 6.6 | 6.0 | 6.8 | 6.2 | 6.4 | 5.8 | 5.8 | 6.4 | 7.0 | 6.8 |
| 5 | [Astra 6.2](stories/astra-6-2.txt) | 6.5 | 6.7 | 6.7 | 6.2 | 4.8 | 4.8 | 5.5 | 5.7 | 5.2 | 6.5 | 6.0 | 6.5 |
| 6 | [GLM 5.4](stories/glm-5-4.txt) | 6.2 | 6.7 | 6.5 | 6.0 | 6.2 | 5.7 | 6.0 | 5.2 | 5.2 | 6.3 | 6.3 | 6.3 |
| 7 | [Fable 5.2](stories/fable-5-2.txt) | 5.8 | 6.0 | 6.0 | 5.8 | 5.5 | 5.7 | 5.8 | 5.3 | 4.5 | 5.5 | 6.0 | 5.8 |
| 8 | [Fable 5.1](stories/fable-5-1.txt) | 5.8 | 5.8 | 5.7 | 5.8 | 5.7 | 5.2 | 5.8 | 5.2 | 5.2 | 5.5 | 5.8 | 5.8 |
| 9 | [GLM 5.3](stories/glm-5-3.txt) | 5.8 | 6.2 | 6.2 | 5.8 | 5.4 | 5.0 | 5.6 | 5.0 | 5.0 | 5.8 | 5.6 | 5.8 |
| 10 | [Opus 5.5](stories/opus-5-5.txt) | 6.2 | 6.0 | 6.2 | 6.2 | 6.0 | 5.2 | 6.0 | 5.4 | 5.6 | 5.8 | 6.2 | 6.2 |
| 11 | [Kimi K3.1 Pro](stories/kimi-k3-1-pro.txt) | 5.7 | 5.5 | 5.5 | 5.7 | 6.0 | 5.3 | 5.8 | 5.3 | 4.8 | 4.8 | 5.8 | 5.7 |
| 12 | [Sonnet 5.5](stories/sonnet-5-5.txt) | 5.7 | 5.8 | 5.5 | 5.8 | 5.5 | 4.8 | 5.5 | 5.5 | 4.8 | 5.5 | 6.0 | 5.8 |
| 13 | [Meta Wonder](stories/meta-wonder.txt) | 5.3 | 6.2 | 6.0 | 5.5 | 5.5 | 5.0 | 5.2 | 4.8 | 4.2 | 5.2 | 5.3 | 5.3 |
| 14 | [Opus 5](stories/opus-5.txt) | 5.7 | 5.8 | 5.5 | 5.8 | 5.8 | 5.0 | 5.7 | 5.5 | 4.5 | 5.5 | 5.0 | 5.7 |
| 15 | [Gemini Neon](stories/gemini-neon.txt) | 5.2 | 6.0 | 6.3 | 5.5 | 6.0 | 5.3 | 5.3 | 5.0 | 4.2 | 4.8 | 5.5 | 5.3 |
| 16 | [DeepSeek 4.1 Flash](stories/deepseek-4-1-flash.txt) | 5.5 | 5.5 | 5.3 | 5.7 | 5.8 | 4.8 | 5.3 | 4.8 | 5.0 | 5.0 | 5.5 | 5.7 |
| 17 | [GPT 6.1 Sol](stories/gpt-6-1-sol.txt) | 5.5 | 5.3 | 5.3 | 5.7 | 5.3 | 4.8 | 5.5 | 4.8 | 4.2 | 5.0 | 5.3 | 5.5 |
| 18 | [6.2 Sol](stories/6-2-sol.txt) | 5.8 | 5.8 | 6.0 | 5.0 | 4.8 | 4.6 | 4.8 | 5.0 | 4.2 | 5.6 | 4.8 | 6.0 |
| 19 | [Gemini Argon](stories/gemini-argon.txt) | 5.0 | 5.8 | 6.3 | 5.0 | 5.7 | 5.0 | 5.0 | 5.5 | 5.7 | 4.5 | 5.0 | 5.2 |
| 20 | [GPT-6 Astra](stories/gpt-6-astra.txt) | 5.5 | 5.5 | 5.3 | 5.5 | 5.0 | 4.5 | 5.3 | 4.5 | 3.7 | 5.0 | 5.2 | 5.3 |
| 21 | [GPT 5.5](stories/gpt-5-5.txt) | 5.0 | 5.5 | 5.5 | 5.2 | 6.2 | 4.8 | 5.7 | 4.7 | 4.2 | 4.5 | 4.8 | 5.0 |
| 22 | [GPT 5.6 Sol](stories/gpt-5-6-sol.txt) | 5.0 | 5.0 | 5.0 | 5.0 | 5.5 | 4.8 | 5.2 | 4.7 | 3.7 | 4.3 | 4.7 | 5.0 |
| 23 | [Meta Ember](stories/meta-ember.txt) | 4.5 | 5.0 | 4.8 | 4.7 | 4.7 | 4.2 | 4.5 | 4.7 | 4.2 | 4.3 | 4.7 | 4.7 |
| 23 | [Mistral Flash 5 Max](stories/mistral-flash-5-max.txt) | 4.8 | 5.0 | 5.0 | 4.7 | 4.8 | 4.5 | 5.0 | 4.2 | 3.5 | 4.2 | 4.5 | 4.8 |
| 25 | [Gemini Helium High](stories/gemini-helium-high.txt) | 4.3 | 5.7 | 6.0 | 4.5 | 4.5 | 4.5 | 4.3 | 4.3 | 3.8 | 4.0 | 4.3 | 4.3 |
| 26 | [Luna 6](stories/luna-6.txt) | 4.3 | 4.7 | 4.7 | 4.5 | 4.2 | 4.5 | 4.5 | 4.7 | 3.8 | 3.2 | 4.0 | 4.2 |
| 27 | [Opus 4.6 Max](stories/opus-4-6-max.txt) | 4.3 | 4.7 | 4.7 | 4.2 | 4.5 | 4.0 | 4.7 | 3.5 | 2.7 | 3.7 | 4.0 | 4.3 |
| 28 | [Qwen 4 35B (high reasoning)](stories/qwen-4-35b-high-reasoning.txt) | 4.3 | 4.8 | 5.2 | 4.5 | 4.7 | 4.2 | 4.0 | 4.5 | 3.8 | 4.7 | 4.5 | 4.3 |
| 29 | [Mistral Nano 5 Max](stories/mistral-nano-5-max.txt) | 4.0 | 4.2 | 4.5 | 4.3 | 3.7 | 3.5 | 4.0 | 3.7 | 2.8 | 4.5 | 4.3 | 4.0 |
| 30 | [GPT 6 Sol](stories/gpt-6-sol.txt) | 4.0 | 4.5 | 4.7 | 3.8 | 4.0 | 3.7 | 4.5 | 3.5 | 2.2 | 3.3 | 3.5 | 4.0 |
| 31 | [Grok 4.2](stories/grok-4-2.txt) | 3.7 | 3.5 | 4.0 | 3.3 | 4.5 | 4.8 | 4.0 | 3.5 | 3.5 | 2.7 | 3.2 | 3.3 |
| 32 | [Hemingway1 AI](stories/hemingway1-ai.txt) | 3.5 | 3.8 | 4.0 | 3.3 | 4.2 | 3.0 | 3.3 | 3.3 | 2.7 | 3.8 | 3.7 | 3.5 |
| 33 | [Sonnet 4.5](stories/sonnet-4-5.txt) | 3.2 | 3.5 | 3.5 | 3.5 | 3.8 | 3.0 | 3.5 | 2.8 | 2.0 | 2.3 | 2.5 | 3.2 |
| 34 | [Qwen 3.8 27B](stories/qwen-3-8-27b.txt) | 3.0 | 3.7 | 3.8 | 3.2 | 2.7 | 2.5 | 2.5 | 2.7 | 2.0 | 3.2 | 2.5 | 3.0 |
| 35 | [Mistral Large 4](stories/mistral-large-4.txt) | 3.0 | 3.0 | 3.2 | 3.2 | 3.8 | 2.8 | 3.3 | 2.5 | 2.3 | 2.3 | 2.8 | 3.0 |
| 36 | [Qwen 3.8 27B Trained (fiction craft skill)](stories/qwen-3-8-27b-trained-fiction-craft-skill.txt) | 2.3 | 3.2 | 3.3 | 2.5 | 2.2 | 2.2 | 1.7 | 2.3 | 1.5 | 2.7 | 2.0 | 2.0 |
| 37 | [Mistral Small 4](stories/mistral-small-4.txt) | 2.5 | 2.2 | 2.5 | 2.0 | 3.2 | 2.8 | 2.2 | 3.0 | 2.0 | 1.8 | 1.8 | 2.0 |
| 37 | [GPT-4o (2024-11-20 build)](stories/gpt-4o-2024-11-20-build.txt) | 2.2 | 2.5 | 2.8 | 2.2 | 1.8 | 2.0 | 2.2 | 2.0 | 1.5 | 1.8 | 1.7 | 2.2 |
| 39 | [Hemmingway 1.5](stories/hemmingway-1-5.txt) | 1.5 | 1.7 | 1.7 | 1.5 | 3.0 | 1.8 | 2.2 | 1.7 | 1.5 | 1.0 | 1.3 | 1.3 |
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

All 39 stories together come to about 86,000 words, or roughly 113,000 tokens with the prompt. A judge needs a context window of at least 128,000 tokens.

## License

Stories, judge notes and data: [CC BY 4.0](LICENSE-DATA.md). Scripts: [MIT](LICENSE).

## Checking

Run `python3 scripts/check_links.py`.
