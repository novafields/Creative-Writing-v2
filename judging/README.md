# Judging: research-based reader rubric

This is the rubric and protocol used for the current leaderboard. The previous prompt is kept in [archive/](../archive/previous_judge_prompt.txt).

## What each score is based on

| Score | What it measures | Research basis |
|---|---|---|
| Attention, World | Absorption: being caught up in the story | Story World Absorption Scale (Kuijpers et al., 2014); Transportation Scale (Green & Brock, 2000; short form, Appel et al., 2015) |
| Picture | Mental imagery | Imagery is a facet of both scales above |
| Feeling | Emotional engagement with the characters | Emotional engagement dimension of the Story World Absorption Scale |
| Drive | A protagonist who wants something and acts, rather than observing | Craft teaching (want versus need, an active viewpoint character). Not yet tested as a reader scale |
| Progress | Signposting: the reader senses where the story is heading and feels it moving | Craft teaching. In version 1, Meandering was one of the few traits that didn't just track the overall score (0.68), so pacing may be a distinct quality |
| Suspense, Curiosity, Surprise | The three reader feelings that make stories entertaining | Structural-affect theory (Brewer & Lichtenstein, 1982) |
| Surprise (scoring rule) | Unexpected, yet following from what came before | Aristotle, *Poetics* |
| Striking | Language that makes a reader slow down and feel | Foregrounding studies (Miall & Kuiken, 1994) |
| Afterglow, Enjoyment | The outcomes absorption predicts: impact and enjoyment | Kuijpers et al. (2014) |

The 1-to-7 scale matches the format the absorption and transportation scales use. The forced ranking stays the headline result. The scores explain the ranking but don't set it.

## Changes from the current prompt

- **Pull** is split into **Attention** and **World**, the two absorption dimensions.
- **Care** becomes **Feeling**: feeling what the characters feel, as the absorption scale measures it.
- **Trust** becomes **Curiosity**: withholding information the reader knows is missing, without confusing them (Brewer & Lichtenstein).
- **New: Suspense**, **Striking** (striking language) **Drive** (an active main character who wants something) and **Progress** (a clear sense of where the story is heading).
- **New: Enjoyment**, an overall score to test the other scores against.
- **New: quotes first.** Judges record the most absorbing moment, the skim point and the surprise before scoring, so each score is tied to a moment in the text.
- **The scale changes** from 1–10 to 1–7, as above.

## How the run should be done

1. **Random order per judge.** Each judge gets the stories in a different shuffled order, recorded with the results. In the 39-story run the stories were shuffled once and every judge read that same order, recorded in [reading_order.txt](reading_order.txt) (the 37-story order is in [reading_order_37.txt](reading_order_37.txt)). Position in the pack and median rank are now essentially unrelated (Spearman -0.12; +0.06 in the 37-story run), against 0.28 in the earlier 32-story run, which was not shuffled at all. A different order per judge is still the goal.
2. **Two runs per judge**, in separate sessions with different orders, to measure how stable each judge is.
3. **No self-judging.** A judge's score for its own story is dropped: the exact model only, not other versions or the same family. So GLM 5.3 does not score GLM 5.3's story but does score GLM 5.4's, and Opus 5.5 does not score its own but does score Opus 5's.
4. **Fix the plan before collecting results.** Commit this prompt and the analysis below before any judge runs, so the commit date shows the plan came first.

## What to report

- **Agreement between judges:** Kendall's W across all judges, plus pairwise Spearman correlations.
- **Stability:** Spearman correlation between each judge's two runs.
- **Uncertainty:** a confidence range for each story's rank, by resampling judges.
- **Bias checks:** how rank relates to position in the reading order and to word count.
- **Whether each score adds anything:** how each score relates to Enjoyment and rank, and whether Attention and World agree (Cronbach's alpha). A score that only repeats the overall impression can be dropped.
- **Human check:** blind head-to-head votes from readers on 10 to 15 pairs, compared with the judges' order.

## Limits

These scales were built and tested on human readers. AI judges can answer the same questions, but nobody has shown that their answers measure the same experience. The human check is how to test that.

## Sources

- Green, M. C., & Brock, T. C. (2000). The role of transportation in the persuasiveness of public narratives. *Journal of Personality and Social Psychology*, 79(5), 701–721.
- Appel, M., Gnambs, T., Richter, T., & Green, M. C. (2015). The Transportation Scale–Short Form (TS–SF). *Media Psychology*, 18(2), 243–266.
- Kuijpers, M. M., Hakemulder, F., Tan, E. S., & Doicaru, M. M. (2014). Exploring absorbing reading experiences. *Scientific Study of Literature*, 4(1), 89–122.
- Brewer, W. F., & Lichtenstein, E. H. (1982). Stories are to entertain: A structural-affect theory of stories. *Journal of Pragmatics*, 6, 473–486.
- Miall, D. S., & Kuiken, D. (1994). Foregrounding, defamiliarization, and affect: Response to literary stories. *Poetics*, 22, 389–407.
- Aristotle, *Poetics*.
