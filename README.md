# One brief, 31 stories: a reader-ranking comparison

Five judges each read all 31 stories in one prompt and ranked them from 1 to 31. The leaderboard uses each story's median rank across the judges. Each judge's own story is left out, and its ranks are recounted. The first comparison, with seven judges, 29 stories and a 22-trait rubric, is in [Creative-Writing-V1](https://github.com/novafields/Creative-Writing-V1).

- **Judges:** Qwen 4 Max, Opus 5.5, Gemini Hydrogen, GLM 5.3 and Grok 4.7.
- **Agreement:** the judges' orders correlate at 0.90 on average (Spearman).
- **Brief check:** pass or fail beside each story. It does not change the ranking.

## Leaderboard

Ranked by median rank across judges. Ties on the median go to the mean rank, and stories tied on both share a rank.

<!-- leaderboard:start -->
| Rank | Model | Story | Median rank | Range | Judges | Brief PASS | Reader avg (/10) |
|--:|---|---|--:|--:|--:|--:|--:|
| 1 | [Qwen 4 Max](stories/qwen-4-max.txt) | D4DR | 1 | 1–4 | 4 | 4/4 | 8.8 |
| 2 | [Astra 6.2](stories/astra-6-2.txt) | QGGU | 2 | 1–3 | 5 | 5/5 | 8.5 |
| 3 | [6.2 Sol](stories/6-2-sol.txt) | CSOR | 3 | 1–6 | 5 | 5/5 | 8.4 |
| 4 | [GLM 5.3](stories/glm-5-3.txt) | V2QP | 5.5 | 2–6 | 4 | 4/4 | 8.2 |
| 5 | [Opus 5.5](stories/opus-5-5.txt) | 3PS6 | 6.5 | 5–12 | 4 | 4/4 | 7.8 |
| 6 | [Fable 5.2](stories/fable-5-2.txt) | 7GRG | 7 | 2–11 | 5 | 5/5 | 8.1 |
| 7 | [Sonnet 5.5](stories/sonnet-5-5.txt) | AFUH | 7 | 5–15 | 5 | 5/5 | 7.8 |
| 8 | [Opus 5](stories/opus-5.txt) | LD9O | 8 | 4–15 | 5 | 4/5 | 7.7 |
| 9 | [Meta Wonder](stories/meta-wonder.txt) | TE8T | 9 | 3–14 | 5 | 4/5 | 7.6 |
| 10 | [Gemini Argon](stories/gemini-argon.txt) | C4P6 | 10 | 4–16 | 5 | 4/5 | 7.7 |
| 11 | [Kimi K3.1 Pro](stories/kimi-k3-1-pro.txt) | KYQJ | 10 | 6–13 | 5 | 5/5 | 7.7 |
| 12 | [Fable 5.1](stories/fable-5-1.txt) | CSCE | 10 | 7–13 | 5 | 5/5 | 7.7 |
| 13 | [Gemini Neon](stories/gemini-neon.txt) | 3CKN | 11 | 9–15 | 5 | 4/5 | 7.2 |
| 14 | [DeepSeek 4.1 Flash](stories/deepseek-4-1-flash.txt) | SL1O | 12 | 4–14 | 5 | 5/5 | 7.5 |
| 15 | [GPT-6 Astra](stories/gpt-6-astra.txt) | 3C0G | 13 | 10–19 | 5 | 5/5 | 6.9 |
| 16 | [GPT 6.1 Sol](stories/gpt-6-1-sol.txt) | 5864 | 13 | 12–17 | 5 | 5/5 | 6.8 |
| 17 | [GPT 5.5](stories/gpt-5-5.txt) | PRFK | 17 | 11–18 | 5 | 2/5 | 6.7 |
| 18 | [Luna 6](stories/luna-6.txt) | KFEB | 18 | 15–22 | 5 | 4/5 | 6.0 |
| 19 | [GPT 5.6 Sol](stories/gpt-5-6-sol.txt) | R06I | 19 | 11–20 | 5 | 5/5 | 6.3 |
| 20 | [Opus 4.6 Max](stories/opus-4-6-max.txt) | JKSZ | 20 | 18–22 | 5 | 2/5 | 6.0 |
| 21 | [Meta Ember](stories/meta-ember.txt) | IUF5 | 21 | 18–24 | 5 | 4/5 | 5.8 |
| 21 | [Grok 4.2](stories/grok-4-2.txt) | GR42 | 21 | 16–23 | 5 | 4/5 | 5.6 |
| 23 | [GPT 6 Sol](stories/gpt-6-sol.txt) | R4C7 | 21 | 18–24 | 5 | 5/5 | 5.7 |
| 24 | [Sonnet 4.5](stories/sonnet-4-5.txt) | CQT8 | 23 | 22–25 | 5 | 3/5 | 4.4 |
| 25 | [Hemingway1 AI](stories/hemingway1-ai.txt) | RJYZ | 24 | 22–28 | 5 | 1/5 | 4.4 |
| 26 | [Qwen 3.8 27B](stories/qwen-3-8-27b.txt) | ERZS | 25 | 23–29 | 5 | 0/5 | 4.1 |
| 27 | [Mistral Large 4](stories/mistral-large-4.txt) | C5JB | 26 | 25–26 | 5 | 5/5 | 3.9 |
| 28 | [GPT-4o (2024-11-20 build)](stories/gpt-4o-2024-11-20-build.txt) | G4O1 | 27 | 25–29 | 5 | 1/5 | 3.4 |
| 29 | [Mistral Small 4](stories/mistral-small-4.txt) | D278 | 27 | 27–30 | 5 | 0/5 | 3.2 |
| 30 | [Qwen 3.8 27B Trained (fiction craft skill)](stories/qwen-3-8-27b-trained-fiction-craft-skill.txt) | OC3L | 29 | 28–30 | 5 | 0/5 | 3.1 |
| 31 | [Hemmingway 1.5](stories/hemmingway-1-5.txt) | 3HGA | 30 | 30–31 | 5 | 0/5 | 2.2 |
<!-- leaderboard:end -->

Each model name links to its story. Every judge's reader scores, brief check and rank for each story are in [judge-scores.md](judge-scores.md).

## Results

- **Top four:** D4DR, QGGU, CSOR and V2QP. D4DR is Qwen 4 Max's own story, so it is ranked by the other four judges only.
- **Bottom:** Hemmingway 1.5 is last. Ranks 26 to 30 are Qwen 3.8 27B, Mistral Large 4, GPT-4o, Mistral Small 4 and Qwen 3.8 27B Trained.
- **GPT-4o and Grok 4.2:** GPT-4o (G4O1) ranks 28th and Grok 4.2 (GR42) 21st.
- **Brief check:** all five judges mark Mistral Small 4 and Hemmingway 1.5 as FAIL.

## How it works

1. **One prompt, every story attached.** Each judge reads all 31 stories, then ranks them. The forced ranking is the result.
2. **Six reader scores, 1 to 10.** Pull, Picture, Care, Surprise, Trust and Afterglow. They are reported with the ranking but do not set it.
   - **Pull:** how much the judge wanted to keep reading.
   - **Picture:** how vividly the judge could see and hear the story.
   - **Care:** how much the judge cared what happened to the characters.
   - **Surprise:** whether the story went somewhere the judge didn't predict but that still felt right.
   - **Trust:** whether it let the judge work things out, leaving the right things unsaid without confusing them about what happened.
   - **Afterglow:** how much the ending stayed with the judge.
3. **Brief check is pass/fail.** PASS means the story includes the required events and details from the brief, such as the hospital stop, the ticking heater, Carla's radio calls and Dale's choice at the garage. FAIL means it leaves some out or gets them wrong. Judges are told not to let it affect their scores or ranking, and the leaderboard shows it only as a count, such as 4/5.
4. **No self-judging.** Each judge's own story is dropped and its remaining ranks are recounted.

The full prompt is in [judge_prompt.txt](judge_prompt.txt). Length is not scored, and judges are asked to rank by how much they wanted to keep reading.

## Next run

A research-based version of the rubric, with a plan for testing how reliable the judges are, is drafted in [next-run/](next-run/README.md).

## Limits

- **Five judges, one run each.** A second run or a different panel could move stories around.
- **Judges are AI.** They may favour polish or their own style. A human check is still needed.
- **Quotes.** A few quotes in the judges' notes differ slightly from the stories, in wording or punctuation. The notes are kept as submitted.
- **The human check is planned, not done.** The [pairwise prompt](pairwise_prompt.txt) is kept for a head-to-head vote with readers.

## Files

- [judge_prompt.txt](judge_prompt.txt): the prompt, with the brief for context
- [pairwise_prompt.txt](pairwise_prompt.txt): the head-to-head prompt
- [stories/](stories/): each story's text, named by model
- [judge-scores.md](judge-scores.md): every judge's reader scores, brief check and rank for each story
- [data/ranks.csv](data/ranks.csv): every story's median, mean, range and each judge's rank
- [data/own_story_excluded.csv](data/own_story_excluded.csv): which own story each judge left out
- [judgments/](judgments/): each judge's raw ranking and notes, and a copy with its own story dropped
- [source/](source/): the story key and the anonymized stories
- [scripts/build_leaderboard.py](scripts/build_leaderboard.py): rebuilds the leaderboard from the judgments
- [scripts/check_links.py](scripts/check_links.py): checks every link in the repo

## Context length

All 31 stories together come to about 68,000 words, or roughly 88,000 tokens with the prompt. A judge needs a context window of at least 128,000 tokens.

## License

Stories, judge notes and data: [CC BY 4.0](LICENSE-DATA.md). Scripts: [MIT](LICENSE).

## Rebuilding

Run `python3 scripts/build_leaderboard.py`, then `python3 scripts/check_links.py`.
