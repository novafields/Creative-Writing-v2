# One brief, 31 stories: a reader-ranking comparison

This repo holds the stories and the judging for the next round. The previous reader-ranking results have been removed, because the rubric has changed. Those results included Grok 4.7's judgments. A first, preliminary leaderboard from the five new judgments is in [next-run/leaderboard.md](next-run/leaderboard.md).

The first comparison, with seven judges, 29 stories and a 22-trait rubric, is in [Creative-Writing-V1](https://github.com/novafields/Creative-Writing-V1).

## Status

- **Previous results:** removed. The old judgments were scored with the previous prompt, [judge_prompt.txt](judge_prompt.txt), which this repo no longer uses for ranking.
- **Next run:** a research-based rubric, with a fixed protocol. Five judges have ranked the stories so far. The leaderboard is preliminary: one run per judge, not shuffled, and no second run yet. See [next-run/leaderboard.md](next-run/leaderboard.md).

## Stories

Each model's story, from [stories/](stories/):

- [6.2 Sol](stories/6-2-sol.txt)
- [Astra 6.2](stories/astra-6-2.txt)
- [DeepSeek 4.1 Flash](stories/deepseek-4-1-flash.txt)
- [Fable 5.1](stories/fable-5-1.txt)
- [Fable 5.2](stories/fable-5-2.txt)
- [Gemini Argon](stories/gemini-argon.txt)
- [Gemini Neon](stories/gemini-neon.txt)
- [GLM 5.3](stories/glm-5-3.txt)
- [GPT 5.5](stories/gpt-5-5.txt)
- [GPT 5.6 Sol](stories/gpt-5-6-sol.txt)
- [GPT 6 Sol](stories/gpt-6-sol.txt)
- [GPT 6.1 Sol](stories/gpt-6-1-sol.txt)
- [GPT-4o (2024-11-20 build)](stories/gpt-4o-2024-11-20-build.txt)
- [GPT-6 Astra](stories/gpt-6-astra.txt)
- [Grok 4.2](stories/grok-4-2.txt)
- [Hemingway1 AI](stories/hemingway1-ai.txt)
- [Hemmingway 1.5](stories/hemmingway-1-5.txt)
- [Kimi K3.1 Pro](stories/kimi-k3-1-pro.txt)
- [Luna 6](stories/luna-6.txt)
- [Meta Ember](stories/meta-ember.txt)
- [Meta Wonder](stories/meta-wonder.txt)
- [Mistral Large 4](stories/mistral-large-4.txt)
- [Mistral Small 4](stories/mistral-small-4.txt)
- [Opus 4.6 Max](stories/opus-4-6-max.txt)
- [Opus 5](stories/opus-5.txt)
- [Opus 5.5](stories/opus-5-5.txt)
- [Qwen 3.8 27B](stories/qwen-3-8-27b.txt)
- [Qwen 3.8 27B Trained (fiction craft skill)](stories/qwen-3-8-27b-trained-fiction-craft-skill.txt)
- [Qwen 4 Max](stories/qwen-4-max.txt)
- [Sonnet 4.5](stories/sonnet-4-5.txt)
- [Sonnet 5.5](stories/sonnet-5-5.txt)

## Limits

- **Judges are AI.** They may favour polish or their own style. A human check is still needed.
- **Quotes.** A few quotes in the judges' notes differ slightly from the stories, in wording or punctuation. The notes are kept as submitted.
- **The human check is planned, not done.** The [pairwise prompt](pairwise_prompt.txt) is kept for a head-to-head vote with readers.

## Files

- [next-run/](next-run/README.md): the research-based rubric, its protocol and the judgments collected so far
- [next-run/leaderboard.md](next-run/leaderboard.md): the preliminary leaderboard, built by [next-run/build_leaderboard.py](next-run/build_leaderboard.py)
- [judge_prompt.txt](judge_prompt.txt): the previous prompt, kept for reference
- [pairwise_prompt.txt](pairwise_prompt.txt): the head-to-head prompt
- [stories/](stories/): each story's text, named by model
- [source/](source/): the story key and the anonymized stories
- [scripts/check_links.py](scripts/check_links.py): checks every link in the repo

## Context length

All 31 stories together come to about 68,000 words, or roughly 88,000 tokens with the prompt. A judge needs a context window of at least 128,000 tokens.

## License

Stories, judge notes and data: [CC BY 4.0](LICENSE-DATA.md). Scripts: [MIT](LICENSE).

## Checking

Run `python3 scripts/check_links.py`.
