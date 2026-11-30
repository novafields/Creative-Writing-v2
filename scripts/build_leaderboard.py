"""Build the reader-ranking pages from the judges' rankings.

Reads judgments/*_raw.csv, source/story_key.txt and source/stories_anonymized.txt.
Writes README.md (leaderboard between the markers), judge-scores.md, stories/*.txt,
data/ranks.csv and data/own_story_excluded.csv.

Each judge's own story is left out of its ranking, and its remaining ranks are
recounted 1..n. Stories are ordered by median rank, then mean rank. Stories tied
on both share a rank.
"""
import csv, re, statistics as st
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEY = dict(re.findall(r"^([A-Z0-9]{4})  (.+)$", (ROOT / "source/story_key.txt").read_text(encoding="utf-8"), re.M))
JUDGES = {"Qwen 4 Max": "qwen_4_max", "Opus 5.5": "opus_5_5", "Gemini Hydrogen": "gemini_hydrogen",
          "GLM 5.3": "glm_5_3", "Grok 4.7": "grok_4_7"}


def slugify(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def fmt(x):
    return str(int(x)) if float(x).is_integer() else f"{x:.1f}"


raw, data, own_dropped = {}, {}, {}
for judge, slug in JUDGES.items():
    rows = [[c.strip() for c in r] for r in csv.reader((ROOT / f"judgments/{slug}_raw.csv").open(encoding="utf-8"), skipinitialspace=True) if r]
    d = {r[0]: {"rank": int(r[8]), "brief": r[7], "scores": [int(x) for x in r[1:7]]} for r in rows[1:]}
    assert len(d) == 31 and set(d) == set(KEY), judge
    raw[judge] = dict(d)
    own = [c for c, n in KEY.items() if n == judge]
    own_dropped[judge] = own
    for c in own:
        del d[c]
    for i, c in enumerate(sorted(d, key=lambda c: d[c]["rank"]), 1):
        d[c]["counted"] = i
    assert sorted(x["counted"] for x in d.values()) == list(range(1, len(d) + 1)), judge
    data[judge] = d

stories = []
for c, name in KEY.items():
    js = [j for j in data if c in data[j]]
    ranks = [data[j][c]["counted"] for j in js]
    stories.append({
        "code": c, "model": name, "link": f"stories/{slugify(name)}.txt", "n": len(js),
        "median": st.median(ranks), "mean": sum(ranks) / len(ranks), "lo": min(ranks), "hi": max(ranks),
        "pass": sum(data[j][c]["brief"] == "PASS" for j in js),
        "reader": sum(sum(data[j][c]["scores"]) / 6 for j in js) / len(js),
    })
stories.sort(key=lambda s: (s["median"], s["mean"]))
for s in stories:
    s["rank"] = 1 + sum((t["median"], t["mean"]) < (s["median"], s["mean"]) for t in stories)

# stories/: each story's text, exactly as in source/stories_anonymized.txt
(ROOT / "stories").mkdir(exist_ok=True)
text = (ROOT / "source/stories_anonymized.txt").read_text(encoding="utf-8")
parts = re.split(r"^=+\nSTORY ([A-Z0-9]{4})\n=+\n", text, flags=re.M)
bodies = {parts[i]: parts[i + 1].strip("\n") for i in range(1, len(parts), 2)}
assert set(bodies) == set(KEY)
for s in stories:
    (ROOT / s["link"]).write_text(bodies[s["code"]] + "\n", encoding="utf-8")

# leaderboard table
lb = ["| Rank | Model | Story | Median rank | Range | Judges | Brief PASS | Reader avg (/10) |",
      "|--:|---|---|--:|--:|--:|--:|--:|"]
for s in stories:
    lb.append(f"| {s['rank']} | [{s['model']}]({s['link']}) | {s['code']} | {fmt(s['median'])} | {s['lo']}–{s['hi']} | {s['n']} | {s['pass']}/{s['n']} | {s['reader']:.1f} |")
lb = "\n".join(lb)

# judge scores table: every judge's six reader scores, brief check and rank, for each story
js_rows = ["| Model | Story | Judge | Pull | Picture | Care | Surprise | Trust | Afterglow | Brief | Rank given | Counted rank |",
           "|---|---|---|--:|--:|--:|--:|--:|--:|---|--:|--:|"]
for s in stories:
    for j in JUDGES:
        r = raw[j][s["code"]]
        counted = str(data[j][s["code"]]["counted"]) if s["code"] in data[j] else "own story"
        js_rows.append(f"| [{s['model']}]({s['link']}) | {s['code']} | {j} | " + " | ".join(str(x) for x in r["scores"])
                       + f" | {r['brief']} | {r['rank']} | {counted} |")
(ROOT / "judge-scores.md").write_text(
    "# Judge scores by story\n\n"
    "Each judge's six reader scores (1 to 10), its brief check, and its rank for every story, grouped by story in leaderboard order. "
    "Rank given is the rank the judge gave among all 31 stories. Counted rank is the rank used in the leaderboard, "
    "recounted without the judge's own story, which reads own story.\n\n"
    + "\n".join(js_rows) + "\n\n[Back to the README](README.md)\n", encoding="utf-8")

(ROOT / "data").mkdir(exist_ok=True)
with (ROOT / "data/ranks.csv").open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["rank", "code", "model", "median_rank", "mean_rank", "min_rank", "max_rank", "judges", "brief_pass", "reader_avg"] + list(JUDGES))
    for s in stories:
        w.writerow([s["rank"], s["code"], s["model"], fmt(s["median"]), f"{s['mean']:.2f}", s["lo"], s["hi"], s["n"], s["pass"], f"{s['reader']:.2f}"]
                   + [data[j][s["code"]]["counted"] if s["code"] in data[j] else "" for j in JUDGES])
(ROOT / "data/own_story_excluded.csv").write_text(
    "judge,excluded_story\n" + "".join(f"{j},{c or 'none'}\n" for j, cs in own_dropped.items() for c in (cs or [None])), encoding="utf-8")

readme = ROOT / "README.md"
text = readme.read_text(encoding="utf-8")
assert text.count("<!-- leaderboard:start -->") == 1 and text.count("<!-- leaderboard:end -->") == 1
text = re.sub(r"<!-- leaderboard:start -->.*?<!-- leaderboard:end -->",
              lambda m: "<!-- leaderboard:start -->\n" + lb + "\n<!-- leaderboard:end -->", text, flags=re.S)
readme.write_text(text, encoding="utf-8")
print("stories:", len(stories), "| judge score rows:", len(js_rows) - 1)
