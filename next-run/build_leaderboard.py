"""Build the next-run leaderboard from next-run/judgments/*_raw.csv.

Each judge's own story is dropped and its ranks are recounted 1..n. Stories are
ordered by median counted rank, then mean counted rank. Stories tied on both share
a rank. Writes next-run/leaderboard.md, next-run/leaderboard.csv, and the table in README.md.
"""
import csv, re, statistics as st
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEY = dict(re.findall(r"^([A-Z0-9]{4})  (.+)$", (ROOT / "source/story_key.txt").read_text(encoding="utf-8"), re.M))
JUDGES = {"Qwen 4 Max": "qwen_4_max", "Opus 5.5": "opus_5_5", "Meta Muse Spark 1.3": "muse_spark_1_3",
          "Gemini Hydrogen": "gemini_hydrogen", "GLM 5.3": "glm_5_3"}
SCORES = ["Attention", "World", "Picture", "Feeling", "Drive", "Suspense", "Progress",
          "Curiosity", "Surprise", "Striking", "Afterglow", "Enjoyment"]

data, own, data_all = {}, {}, {}
for judge, slug in JUDGES.items():
    rows = list(csv.DictReader((ROOT / f"next-run/judgments/{slug}_raw.csv").open(encoding="utf-8"), skipinitialspace=True))
    d = {r["Story"].strip(): {"rank": int(r["Rank"]), "brief": r["Brief"].strip(),
                              "scores": {c: int(r[c]) for c in SCORES}} for r in rows}
    assert len(d) == 31 and set(d) == set(KEY), judge
    data_all[judge] = {c: dict(v) for c, v in d.items()}
    own[judge] = [c for c, n in KEY.items() if n == judge]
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
(ROOT / "next-run/leaderboard.md").write_text(
    "# Next-run leaderboard (preliminary)\n\n"
    "Five judges, one run each, using the research-based prompt. The stories were not shuffled per judge, and the second run "
    "for stability has not been done, so treat this as a first result.\n\n"
    "Ranked by median counted rank. Each judge's own story is left out and its ranks are recounted. Ties on the median go to the "
    f"mean rank. Average agreement between judges (Pearson on ranks, pairwise): {agree:.2f}.\n\n"
    + table + "\n\n[Back to the next-run README](README.md)\n", encoding="utf-8")
root_table = table.replace("](../stories/", "](stories/")
readme = ROOT / "README.md"
text = readme.read_text(encoding="utf-8")
assert text.count("<!-- leaderboard:start -->") == 1 and text.count("<!-- leaderboard:end -->") == 1
text = re.sub(r"<!-- leaderboard:start -->.*?<!-- leaderboard:end -->",
              lambda m: "<!-- leaderboard:start -->\n" + root_table + "\n<!-- leaderboard:end -->", text, flags=re.S)
readme.write_text(text, encoding="utf-8")
with (ROOT / "next-run/leaderboard.csv").open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["rank", "code", "model", "median_rank", "mean_rank", "min_rank", "max_rank", "judges", "brief_pass", "enjoyment_avg"] + names)
    for s in stories:
        w.writerow([s["rank"], s["code"], s["model"], fmt(s["median"]), f"{s['mean']:.2f}", s["lo"], s["hi"], s["n"], s["pass"], f"{s['enjoy']:.2f}"]
                   + [data[j][s["code"]]["counted"] if s["code"] in data[j] else "" for j in names])
# Every score in one long-format file: one row per judge, story and category.
with (ROOT / "next-run/scores.csv").open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["judge", "story_code", "model", "category", "score"])
    for judge in JUDGES:
        for c, r in sorted(data_all[judge].items(), key=lambda kv: KEY[kv[0]]):
            for cat in SCORES:
                w.writerow([judge, c, KEY[c], cat, r["scores"][cat]])
            w.writerow([judge, c, KEY[c], "Brief (PASS/FAIL)", r["brief"]])
            w.writerow([judge, c, KEY[c], "Rank given (all 31)", r["rank"]])
print("own stories dropped:", {j: v for j, v in own.items() if v})
print("agreement:", round(agree, 2))
print(table)
