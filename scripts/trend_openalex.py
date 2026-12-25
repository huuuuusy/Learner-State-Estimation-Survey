"""Yearly OpenAlex counts of works on six families of learner models, and the animated version of Figure 1.

    python3 scripts/trend_openalex.py            # fetch the counts behind Figure 1 again, then draw
    python3 scripts/trend_openalex.py --offline  # redraw from data/trend-openalex.json (the survey's counts)
    python3 scripts/trend_openalex.py --latest   # counts as indexed today, to data/trend-openalex-latest.json

Counts are works whose title or abstract matches the family's query (OpenAlex title_and_abstract.search,
grouped by publication year). They are field-level counts, not the works read for the survey
(those are listed in data/works-read.csv). A work that matches two queries is counted in both.
Writes data/trend-openalex.json and figures/gif/trend.gif, drawn like Figure 1 (TeX Gyre Heros if TeX Live is installed).
Needs matplotlib and Pillow.
"""
import json, shutil, subprocess, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QUERIES = {
    "LLM tutors": '(tutor OR tutoring) AND ("large language model" OR "large language models" OR LLM OR ChatGPT OR GPT-4)',
    "knowledge tracing": '"knowledge tracing"',
    "process and multimodal modeling": '"multimodal learning analytics" OR "learning process data" OR "log data" AND "learning analytics"',
    "cognitive diagnosis": '"cognitive diagnosis model" OR "cognitive diagnosis models" OR "cognitive diagnostic model" OR "cognitive diagnostic models" OR "cognitive diagnostic assessment" OR "neural cognitive diagnosis"',
    "adaptive assessment": '"computerized adaptive testing" OR "computerised adaptive testing"',
    "open learner models": '"open learner model" OR "open learner models" OR "open student model"',
}
YEARS = list(range(2015, 2027))  # 2026 counts run to the retrieval date (22 December 2026)
# family colours of the survey, mixed with white as in Figure 1
COLOURS = {"cognitive diagnosis": ("#5BB8A8", .75), "knowledge tracing": ("#3B9FA3", .75), "process and multimodal modeling": ("#2E839C", .75),
           "adaptive assessment": ("#2F6690", .75), "LLM tutors": ("#30497D", .70), "open learner models": ("#2B2E63", 1)}
LLM_FROM = 2023  # first full year after ChatGPT, under the bracket
STACK = ["open learner models", "LLM tutors", "adaptive assessment", "process and multimodal modeling", "knowledge tracing", "cognitive diagnosis"]
LABELS = {"process and multimodal modeling": "process, multimodal", "LLM tutors": "LLM tutoring", "open learner models": "open learner modeling"}
INK, SEC, HAIR = "#262626", "#7A7A7A", "#B5B5B5"


def tint(hex_colour, share):
    rgb = [int(hex_colour[i:i + 2], 16) for i in (1, 3, 5)]
    return tuple((share * c + (1 - share) * 255) / 255 for c in rgb)


def fetch(path, last_year):
    counts = {}
    for key, q in QUERIES.items():
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode(
            {"filter": f"title_and_abstract.search:{q},publication_year:2010-{last_year}", "group_by": "publication_year"})
        for wait in (0, 5, 20, 60):  # OpenAlex answers 429 when called too often; back off and retry
            time.sleep(wait)
            try:
                groups = json.load(urllib.request.urlopen(url, timeout=60))["group_by"]
                break
            except urllib.error.HTTPError as e:
                if e.code != 429 or wait == 60:
                    raise
        counts[key] = {int(g["key"]): g["count"] for g in groups}
        time.sleep(1)
    json.dump({"retrieved": date.today().isoformat(), "source": "OpenAlex works, title_and_abstract.search, group_by publication_year",
               "queries": QUERIES, "counts": counts}, open(path, "w"), indent=1)


def fonts():
    """Register TeX Gyre Heros, the survey's figure font, when TeX Live has it."""
    from matplotlib import font_manager
    if shutil.which("kpsewhich"):
        for name in ("texgyreheros-regular.otf", "texgyreheros-bold.otf"):
            path = subprocess.run(["kpsewhich", name], capture_output=True, text=True).stdout.strip()
            if path:
                font_manager.fontManager.addfont(path)
    names = {f.name for f in font_manager.fontManager.ttflist}
    return next((f for f in ["TeX Gyre Heros", "Helvetica", "Arial"] if f in names), "sans-serif")


def animate(counts):
    """Figure 1 drawn year by year: stacked bars in the family colours, a legend below, a bracket over the years after LLMs."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from PIL import Image

    plt.rcParams["font.family"] = fonts()
    top = max(sum(counts[k].get(y, 0) for k in STACK) for y in YEARS)
    frames = [(len(YEARS) - 1, 1.0)] + [(i, s / 7) for i in range(len(YEARS)) for s in range(1, 8)]  # finished frame first
    durations = [2400] + [60] * (len(frames) - 1)
    durations[-1] = 3200
    images = []
    for upto, grow in frames:
        fig = plt.figure(figsize=(7.2, 3.9), dpi=110)
        ax = fig.add_axes([0.09, 0.3, 0.88, 0.64])
        for v in (1000, 2000, 3000, 4000):
            ax.axhline(v, color="#E6E6E6", lw=0.7, zorder=0)
        for i, year in enumerate(YEARS[:upto + 1]):
            g = grow if i == upto else 1.0
            base = 0.0
            for k in STACK:
                h = counts[k].get(year, 0) * g
                ax.bar(year, h, bottom=base, width=0.68, color=tint(*COLOURS[k]), edgecolor="white", linewidth=0.5, zorder=2)
                base += h
        if upto == len(YEARS) - 1 and grow == 1.0:  # the bracket once the last bar stands
            y = top * 1.07
            ax.plot([LLM_FROM - 0.34, LLM_FROM - 0.34, YEARS[-1] + 0.34, YEARS[-1] + 0.34], [y - top * .03, y, y, y - top * .03],
                    color="#5C6F93", lw=0.9)
            ax.text((LLM_FROM + YEARS[-1]) / 2, y + top * .015, "after LLMs", ha="center", va="bottom", fontsize=10, color="#5C6F93")
        ax.set_xlim(YEARS[0] - 0.6, YEARS[-1] + 0.6); ax.set_ylim(0, top * 1.2)
        ax.set_xticks([2015, 2020, YEARS[-1]]); ax.set_yticks([1000, 2000, 3000, 4000]); ax.set_yticklabels(["1,000", "2,000", "3,000", "4,000"])
        ax.tick_params(length=0, labelsize=9, colors=SEC)
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
        ax.spines["bottom"].set_color(HAIR)
        for j, k in enumerate(reversed(STACK)):  # two columns, in stacking order from the top
            x, y = 0.1 + (j // 3) * 0.42, 0.175 - (j % 3) * 0.07
            fig.patches.append(plt.Rectangle((x, y - 0.004), 0.022, 0.038, transform=fig.transFigure, color=tint(*COLOURS[k])))
            fig.text(x + 0.035, y, LABELS.get(k, k), fontsize=9.5, color=INK)
        fig.canvas.draw()
        images.append(Image.frombuffer("RGBA", fig.canvas.get_width_height(), fig.canvas.buffer_rgba()).convert("RGB"))
        plt.close(fig)
    out = ROOT / "figures/gif"
    out.mkdir(parents=True, exist_ok=True)
    images = [im.quantize(colors=96, method=Image.Quantize.MEDIANCUT) for im in images]
    images[0].save(out / "trend.gif", save_all=True, append_images=images[1:], duration=durations, loop=0, optimize=True)


def main():
    if "--latest" in sys.argv:  # the counts as indexed today, kept apart from the survey's Figure 1
        fetch(ROOT / "data/trend-openalex-latest.json", date.today().year)
        return
    if "--offline" not in sys.argv:
        fetch(ROOT / "data/trend-openalex.json", YEARS[-1])
    data = json.load(open(ROOT / "data/trend-openalex.json"))
    counts = {k: {int(y): n for y, n in v.items()} for k, v in data["counts"].items()}
    animate(counts)
    for k in reversed(STACK):
        print(f"{k}: {counts[k].get(2015, 0)} -> {counts[k].get(YEARS[-1], 0)}")


if __name__ == "__main__":
    main()
