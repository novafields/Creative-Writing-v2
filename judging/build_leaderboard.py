"""Build the leaderboard from judging/judgments/*_raw.csv.

Each judge's own story is dropped and its ranks are recounted 1..n. Stories are
ordered by median counted rank, then mean counted rank. Stories tied on both share
a rank. Writes judging/leaderboard.md, judging/leaderboard.csv, judging/scores.csv, and the table in README.md.
"""
import csv, re, statistics as st
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEY = dict(re.findall(r"^([A-Z0-9]{4})  (.+)$", (ROOT / "source/story_key.txt").read_text(encoding="utf-8"), re.M))
JUDGES = {"GLM 5.3": "glm_5_3", "GPT 6.2 Sol": "gpt_6_2_sol", "Meta Muse Spark 1.3": "muse_spark_1_3",
          "Grok 4.7": "grok_4_7", "Gemini Neon": "gemini_neon", "Opus 5.5": "opus_5_5"}
# A judge's own story is the key entry with the judge's name, or with the name given here when the two differ.
OWN_NAME = {"GPT 6.2 Sol": "6.2 Sol"}
SCORES = ["Attention", "World", "Picture", "Feeling", "Drive", "Suspense", "Progress",
          "Curiosity", "Surprise", "Striking", "Afterglow", "Enjoyment"]

# Stories that no judge has scored yet (for example, one added after the others were judged) are left out.
judged_codes = None
for judge, slug in JUDGES.items():
    codes = {r["Story"].strip() for r in csv.DictReader((ROOT / f"judging/judgments/{slug}_raw.csv").open(encoding="utf-8"), skipinitialspace=True)}
    judged_codes = codes if judged_codes is None else judged_codes & codes
KEY = {c: n for c, n in KEY.items() if c in judged_codes}

data, own, data_all = {}, {}, {}
for judge, slug in JUDGES.items():
    rows = list(csv.DictReader((ROOT / f"judging/judgments/{slug}_raw.csv").open(encoding="utf-8"), skipinitialspace=True))
    d = {r["Story"].strip(): {"rank": int(r["Rank"]), "brief": r["Brief"].strip(),
                              "scores": {c: int(r[c]) for c in SCORES}} for r in rows}
    assert len(d) == len(KEY) and set(d) == set(KEY), judge
    data_all[judge] = {c: dict(v) for c, v in d.items()}
    own[judge] = [c for c, n in KEY.items() if n in (judge, OWN_NAME.get(judge, judge))]
    for c in own[judge]:
        del d[c]
    for i, c in enumerate(sorted(d, key=lambda c: d[c]["rank"]), 1):
        d[c]["counted"] = i
    assert sorted(x["counted"] for x in d.values()) == list(range(1, len(d) + 1)), judge
    data[judge] = d

stories = []
for c, name in KEY.items():
    js = [j for j in data if c in data[j]]
    ranks = [data[j][c]["counted"] for j in js]
    stories.append({"code": c, "model": name, "judges": js, "median": st.median(ranks),
                    "mean": sum(ranks) / len(ranks), "lo": min(ranks), "hi": max(ranks),
                    "pass": sum(data[j][c]["brief"] == "PASS" for j in js), "n": len(js),
                    "enjoy": sum(data[j][c]["scores"]["Enjoyment"] for j in js) / len(js)})
stories.sort(key=lambda s: (s["median"], s["mean"]))
for s in stories:
    s["rank"] = 1 + sum((t["median"], t["mean"]) < (s["median"], s["mean"]) for t in stories)

def pearson(a, b):
    n = len(a); ma = sum(a) / n; mb = sum(b) / n
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    return num / ((sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** 0.5)
names = list(data); pairs = []
for i in range(len(names)):
    for k in range(i + 1, len(names)):
        common = [c for c in KEY if c in data[names[i]] and c in data[names[k]]]
        pairs.append(pearson([data[names[i]][c]["counted"] for c in common],
                             [data[names[k]][c]["counted"] for c in common]))
agree = sum(pairs) / len(pairs)

def fmt(x):
    return str(int(x)) if float(x).is_integer() else f"{x:.1f}"

lines = ["| Rank | Model | Story | Median rank | Range | Judges | Brief PASS | Enjoyment avg (/7) |",
         "|--:|---|---|--:|--:|--:|--:|--:|"]
for s in stories:
    lines.append(f"| {s['rank']} | [{s['model']}](../stories/{re.sub(r'[^a-z0-9]+', '-', s['model'].lower()).strip('-')}.txt) | {s['code']} | {fmt(s['median'])} | {s['lo']}–{s['hi']} | {s['n']} | {s['pass']}/{s['n']} | {s['enjoy']:.1f} |")
table = "\n".join(lines)
(ROOT / "judging/leaderboard.md").write_text(
    "# Leaderboard (preliminary)\n\n"
    "Six judges, one run each on the 37-story set, using the research-based prompt. Gemini Neon replaces Gemini Hydrogen, which has been retired from the app. "
    "Earlier 32-story and 31-story runs are archived and not counted. A judge's own story is left out of its ranking: the exact model only, not other versions or the same family. "
    "The stories were shuffled once and every judge read that same order, recorded in [reading_order_37.txt](reading_order_37.txt), rather than a different order each.\n\n"
    "Ranked by median counted rank. Each judge's own story is left out and its ranks are recounted. Ties on the median go to the "
    f"mean rank. Average agreement between judges (Pearson on ranks, pairwise): {agree:.2f}.\n\n"
    + table + "\n\n[Back to the judging README](README.md)\n", encoding="utf-8")
root_table = table.replace("](../stories/", "](stories/")
readme = ROOT / "README.md"
text = readme.read_text(encoding="utf-8")
assert text.count("<!-- leaderboard:start -->") == 1 and text.count("<!-- leaderboard:end -->") == 1
text = re.sub(r"<!-- leaderboard:start -->.*?<!-- leaderboard:end -->",
              lambda m: "<!-- leaderboard:start -->\n" + root_table + "\n<!-- leaderboard:end -->", text, flags=re.S)
FULL = ["Attention", "World", "Picture", "Feeling", "Drive", "Suspense", "Progress",
        "Curiosity", "Surprise", "Striking language", "Afterglow", "Enjoyment"]
trait_lines = ["| Rank | Model | " + " | ".join(FULL) + " |", "|--:|---|" + "--:|" * len(FULL)]
for s_ in stories:
    js = [j for j in data if s_["code"] in data[j]]
    avgs = [sum(data[j][s_["code"]]["scores"][c] for j in js) / len(js) for c in SCORES]
    slug = re.sub(r"[^a-z0-9]+", "-", s_["model"].lower()).strip("-")
    trait_lines.append(f"| {s_['rank']} | [{s_['model']}](stories/{slug}.txt) | " + " | ".join(f"{a:.1f}" for a in avgs) + " |")
trait_table = "\n".join(trait_lines)
text = re.sub(r"<!-- traits:start -->.*?<!-- traits:end -->",
              lambda m: "<!-- traits:start -->\n" + trait_table + "\n<!-- traits:end -->", text, flags=re.S)
readme.write_text(text, encoding="utf-8")
with (ROOT / "judging/leaderboard.csv").open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["rank", "code", "model", "median_rank", "mean_rank", "min_rank", "max_rank", "judges", "brief_pass", "enjoyment_avg"] + names)
    for s in stories:
        w.writerow([s["rank"], s["code"], s["model"], fmt(s["median"]), f"{s['mean']:.2f}", s["lo"], s["hi"], s["n"], s["pass"], f"{s['enjoy']:.2f}"]
                   + [data[j][s["code"]]["counted"] if s["code"] in data[j] else "" for j in names])
# Category averages: each story's mean score per category, over the judges counted in the leaderboard.
short = {"Attention": "Attn", "World": "World", "Picture": "Pic", "Feeling": "Feel", "Drive": "Drive", "Suspense": "Susp",
         "Progress": "Prog", "Curiosity": "Cur", "Surprise": "Surp", "Striking": "Strk", "Afterglow": "Glow", "Enjoyment": "Enjoy"}
cat_lines = ["| Rank | Model | " + " | ".join(short[c] for c in SCORES) + " |", "|--:|---|" + "--:|" * len(SCORES)]
for s_ in stories:
    js = [j for j in data if s_["code"] in data[j]]
    avgs = [sum(data[j][s_["code"]]["scores"][c] for j in js) / len(js) for c in SCORES]
    slug = re.sub(r"[^a-z0-9]+", "-", s_["model"].lower()).strip("-")
    cat_lines.append(f"| {s_['rank']} | [{s_['model']}](../stories/{slug}.txt) | " + " | ".join(f"{a:.1f}" for a in avgs) + " |")
(ROOT / "judging/category-averages.md").write_text(
    "# Category averages\n\n"
    "Each story's average score in each category, from 1 to 7, over the judges counted in the [leaderboard](leaderboard.md). "
    "A judge's score for its own story is left out. Stories are in leaderboard order.\n\n"
    "Key: Attn = Attention, Pic = Picture, Feel = Feeling, Susp = Suspense, Prog = Progress, Cur = Curiosity, "
    "Surp = Surprise, Strk = Striking, Glow = Afterglow, Enjoy = Enjoyment. What each category asks is in the [judge prompt](judge_prompt.txt).\n\n"
    + "\n".join(cat_lines) + "\n\n[Back to the README](../README.md)\n", encoding="utf-8")

# Every score in one long-format file: one row per judge, story and category.
with (ROOT / "judging/scores.csv").open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["judge", "story_code", "model", "category", "score"])
    for judge in JUDGES:
        for c, r in sorted(data_all[judge].items(), key=lambda kv: KEY[kv[0]]):
            if c in own[judge]:
                continue  # a judge's own story is left out of every derived output, including this one
            for cat in SCORES:
                w.writerow([judge, c, KEY[c], cat, r["scores"][cat]])
            w.writerow([judge, c, KEY[c], "Brief (PASS/FAIL)", r["brief"]])
            w.writerow([judge, c, KEY[c], "Rank given (all stories)", r["rank"]])
print("own stories dropped:", {j: [KEY[c] + " (" + c + ")" for c in v] for j, v in own.items()})
print("agreement:", round(agree, 2))
print(table)
