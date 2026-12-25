"""Build the reader-facing pages from data/: papers/, tables/, results/, resources/, figures/ READMEs and the
numbers block in README.md. Run after scripts/sync_from_paper.py, and after editing any file in data/.

    python3 scripts/build_readme.py
"""
import csv, json, re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
FAMILIES = ["2.1", "2.2", "2.3", "2.4", "2.5", "2.6", "5.1", "5.2", "5.3", "5.4"]  # each task (Section 2), then the approach of its models (Section 5)
# what each animation shows, said under it rather than inside it
GIFS = [("estimate.gif", "**What a learner model does.** A learner's state cannot be seen. A learner model reads the answers and "
                         "makes an estimate, and teachers and learners now read that estimate, so a wrong estimate can mislead them (Section 1)."),
        ("loop.gif", "**The system's actions shape what it observes next.** When the system picks the item, it decides which "
                     "responses exist; when it gives a hint, it changes what a correct answer means; when it teaches, it may change "
                     "the learner, so the record after it can reflect a new state (Section 4.2, Figure 4)."),
        ("hint.gif", "**A hint read as an error.** A learner asks for a hint and then answers correctly. In releases that score a hint "
                     "request as incorrect, such as ASSISTments, the record is correct = 0 with a help field of 1. pyKT drops the help "
                     "field by default, so the model gets the same record as for a wrong answer (Section 4.3)."),
        ("trend.gif", "**Figure 1, year by year.** Yearly counts of works matching the six task queries, 2015 to 22 December 2026, summed; about half of the 2026 count comes from the broad LLM tutoring query.")]
# how to read the marks of each figure, for readers who come without the article
READING = {
    1: "Works per year in OpenAlex, stacked by task; 2026 runs to 22 December. Open learner modeling, at the foot of each bar, has "
       "too few works to show in most years. Counts: [`data/trend-openalex.json`](../data/trend-openalex.json).",
    2: "Read from left to right. The letters on the sides of the triangle are the survey's three questions; the list on the right names "
       "the models for which each has been checked. The dashed arrow says that acting on an estimate shapes later evidence.",
    3: "Diamonds are estimates and squares are the decisions they can support; gray text gives the main modeling assumptions. A robot "
       "marks a computational user of the estimate, a person a human one.",
    4: "Top: one step of the tutoring loop, in the notation of Equation 1. Bottom: five sources of evidence. The square beside each "
       "name says who sets what is observed: white, fixed in advance; half black, partly the system or the tutor as it runs; dashed, the "
       "researcher; black, the running system. Gray lines at the foot say what a check of the estimate would need from each source.",
    5: "Systems and models by year and task, joined along each route.",
    6: "**A** gives AUC minus DKT's under one protocol; the lines join the best result so far. **B** and **C** draw values on a scale from 0 to 1; "
       "κ is agreement corrected for chance, and a two-tone bar gives a range. **D** gives trial effects with intervals: an open circle marks an "
       "interval that includes zero, and red marks a harmful effect. † working paper, preprint, or technical report. * The report does not "
       "state whether the tutor was available during the posttest, and no interval is drawn. Values: [`results/`](../results/README.md).",
    7: "Rows are the tasks. The middle columns give the usual checks, by what they examine; the right columns give direct checks of the "
       "triangle's questions. A blank under those questions means that no example is shown. Further "
       "examples: [the table of examples](../tables/README.md#examples-of-each-check).",
}


def rows(path):
    with open(path) as f:
        return list(csv.DictReader(f))


def authors(s):
    names = [a.strip() for a in s.split(" and ") if a.strip()]
    if len(names) == 1 and "," not in names[0]:
        return names[0]  # an organization, or a single name written in full
    more = any(n.lower() == "others" for n in names)
    group = r"(Association|Council|Team|Education|Eedi)$"  # an organization keeps its full name
    last = [n.split(",")[0].strip() if "," in n else n if re.search(group, n) else n.split()[-1] for n in names if n.lower() != "others"]
    if not last:
        return ""
    if more or len(last) > 3:
        return f"{last[0]} et al."
    return last[0] if len(last) == 1 else " and ".join(last) if len(last) == 2 else f"{last[0]}, {last[1]}, and {last[2]}"


def labels(refs):
    """key -> (authors, year); works that would read the same get a letter after the year, in order of title."""
    same = defaultdict(list)
    for r in refs:
        same[(authors(r["authors"]).replace(", and ", " and "), r["year"])].append(r)
    return {r["key"]: (who, year + ("abcdefgh"[i] if len(group) > 1 else ""))
            for (who, year), group in same.items() for i, r in enumerate(sorted(group, key=lambda r: r["title"].lower()))}


def href(r):
    u = f"https://doi.org/{r['doi']}" if r.get("doi") else r.get("url", "")
    return u.replace("(", "%28").replace(")", "%29")


def anchor(text):
    return re.sub(r"[^a-z0-9 -]", "", text.lower()).replace(" ", "-")


def order(num):
    if num.startswith("R "):  # repository-only groups after the article's sections
        return [1000, num]
    return [int(x) if x.isdigit() else 100 + ord(x) for x in num.split(".")]


def cites(s, refs, prefix="../"):
    """{{cite:a,b}} -> linked author-year."""
    def one(k):
        r = refs.get(k)
        if not r:
            return k
        lab = r["label"]
        return f"[{lab}]({href(r)})" if href(r) else lab
    return re.sub(r"\{\{cite:([^}]*)\}\}", lambda m: "(" + "; ".join(one(k) for k in m.group(1).split(",")) + ")", s)


def cell(s):
    return s.replace("|", "\\|").replace("\n", " ")


def home(r):
    secs = [s.strip() for s in r["cited_in"].split(",") if s.strip()]
    fam = [s for s in secs if s in FAMILIES]
    if fam:
        return fam[0]
    body = [s for s in secs if s[0].isdigit() and not s.startswith("1")]
    pool = body or [s for s in secs if s[0].isdigit()] or secs
    if pool:
        return Counter(pool).most_common(1)[0][0]
    return "R " + (r.get("listed_in") or "Works read").split(",")[0].strip()  # listed in the repository only


def label(r):
    who, year = r["label"].rsplit(" ", 1)
    return f"{who} ({year})"


def papers(refs, sections, additions):
    groups = defaultdict(list)
    for r in refs:
        groups[home(r)].append(r)
    keys = sorted(groups, key=order)
    n_coll = sum(1 for r in refs if r["in_collection"])
    out = ["# Papers", "",
           f"The {len(refs)} works of the survey, each listed once: {sum(1 for r in refs if r.get('cited_in'))} cited in the article and the rest listed only here. Works cited in the article are under the section that "
           "discusses them most specifically: a task's own subsection (Section 2) or the approach of its models (Section 5) first, otherwise the section of the body that "
           "cites them most. Works that only this repository lists (works read, background reviews, representative systems, "
           f"research resources, methodological background) follow under their own headings. ◆ marks the {n_coll} works read. "
           "Machine-readable: [`data/references.csv`](../data/references.csv), BibTeX: [`data/references.bib`](../data/references.bib).", ""]

    def title(k):
        if k.startswith("R "):
            return "Repository: " + k[2:]
        top = k.split(".")[0]
        return f"{k} {sections.get(k, sections.get(top, ''))}"
    out += ["| Section | Works |", "|---|---|"]
    tops = []
    for k in keys:
        top = k.split(".")[0]
        if "." in k and top not in groups and top not in tops:
            tops.append(top)
            out.append(f"| [{top} {sections.get(top, '')}](#{anchor(top + ' ' + sections.get(top, ''))}) | |")
        sub = "&nbsp;&nbsp;&nbsp;" if "." in k else ""
        out.append(f"| {sub}[{title(k)}](#{anchor(title(k))}) | {len(groups[k])} |")
    if additions:
        out.append(f"| [Community additions](#community-additions) | {len(additions)} |")
    out.append("")
    printed = set()
    for k in keys:
        top = k.split(".")[0]
        if "." in k and top not in groups and top not in printed:
            printed.add(top)
            out += [f"## {top} {sections.get(top, '')}", ""]
        out += [f"{'###' if '.' in k else '##'} {title(k)}", ""]
        for r in sorted(groups[k], key=lambda r: (r["year"], r["authors"])):
            t = r["title"] if r["title"][-1:] in "?!." else r["title"] + "."
            link = f"[link]({href(r)})" if href(r) else ""
            mark = "◆ " if r["in_collection"] else ""
            venue = f" *{r['venue']}*." if r["venue"] else ""
            where = f"cited in {r['cited_in']}" if r["cited_in"] else "listed in the repository"
            out.append(f"- {mark}**{t}** {label(r)}.{venue} {link} · {where}".replace("  ", " "))
        out.append("")
    if additions:
        out += ["## Community additions", "",
                "Works suggested after the current version, not read for the survey; see [CONTRIBUTING](../CONTRIBUTING.md).", ""]
        for r in additions:
            link = f"[link]({href(r)})" if href(r) else ""
            out.append(f"- **{r['title']}** {authors(r['authors'])} ({r['year']}). *{r['venue']}*. {link} · {r['part']}"
                       f"{(' / ' + r['family']) if r['family'] else ''}".replace("  ", " "))
        out.append("")
    (ROOT / "papers").mkdir(exist_ok=True)
    (ROOT / "papers/README.md").write_text("\n".join(out))


def tables(tabs, refs):
    out = ["# Tables", "",
           "The tables of the survey in readable form, with citations linked; machine-readable versions in "
           "[`data/tables/`](../data/tables/). Tables without a number are kept in this repository only. The datasets, "
           "benchmarks, and tools are in [`resources/`](../resources/README.md), and the works read in [`papers/`](../papers/README.md).", ""]
    for t in tabs.values():  # short names from the file names; the full title stands above each table
        name = re.sub(r"^table\d*-", "", t["file"]).replace("-", " ").capitalize()
        t["head"] = f"Table {t['number']}. {name}" if t["number"] else name
        out.append(f"- [{t['head']}](#{anchor(t['head'])})" + ("" if t["number"] else " (this repository only)"))
    out.append("")
    for t in tabs.values():
        out += [f"## {t['head']}", "", f"**{t['title'].rstrip('.')}.** {cites(t['note'], refs)}".strip(), ""]
        grouped = any(r["group"] for r in t["rows"])
        out += ["| " + " | ".join(t["columns"]) + " |", "|" + "---|" * len(t["columns"])]
        last = None
        for r in t["rows"]:
            if grouped and r["group"] != last:
                out.append(f"| **{r['group']}** |" + " |" * (len(t["columns"]) - 1))
                last = r["group"]
            cells = [cell(cites(c, refs)) for c in r["cells"]]
            if t["number"] == "1":  # the task on its own line, above the surveys
                cells = [re.sub(r"\((\[[^\]]+\]\([^)]+\))\)", r"\1", c) for c in cells]
                cells[0] = re.sub(r"^([^:]+): ", r"**\1**<br>", cells[0])
            out.append("| " + " | ".join(cells) + " |")
        out += ["", f"CSV: [`data/tables/{t['file']}.csv`](../data/tables/{t['file']}.csv)", ""]
    (ROOT / "tables").mkdir(exist_ok=True)
    (ROOT / "tables/README.md").write_text("\n".join(out))


def results(refs):
    kt = rows(DATA / "results/knowledge-tracing-pykt.csv")
    tr = rows(DATA / "results/trials.csv")
    best, out = 0.0, ["# Results", "",
                      "What the usual checks find (Section 6.1, Figure 6). Values are copied from the cited tables and papers; "
                      "rows differ in outcome, standardizer, and design.", "",
                      '<p align="center"><img src="../figures/png/fig6-checks-in-use.png" width="820" alt="Figure 6"></p>', "",
                      "## Knowledge tracing under one protocol", "",
                      "AUC (five-fold mean ± standard deviation) under the pyKT protocol "
                      f"({cites('{{cite:liuPyKT}}', refs)[1:-1]}), on Eedi (the NeurIPS 2020 Education Challenge data, tasks 3 and 4, question level; NIPS34 in pyKT) and ASSISTments 2015 (one level of IDs only). "
                      "Later papers count as the same protocol only when they use pyKT's partitions and report pyKT's baselines "
                      "cell by cell. **Bold**: best so far on Eedi. Empty: not reported or not applicable (see note).", "",
                      "| Model | Year | Venue | Eedi AUC | ASSISTments 2015 AUC | Source | Note |", "|---|---|---|---|---|---|---|"]
    for r in sorted(kt, key=lambda r: (int(r["year"]), r["model"])):
        v = float(r["eedi_auc"])
        nips = f"{r['eedi_auc']} ± {r['eedi_sd']}"
        if v > best:
            best, nips = v, f"**{nips}**"
        as15 = f"{r['assistments2015_auc']} ± {r['assistments2015_sd']}" if r["assistments2015_auc"] else ""
        out.append(f"| {r['model']} | {r['year']} | {r['venue']} | {nips} | {as15} | {r['source']} | {cell(r['note'])} |")
    out += ["", "On Eedi, AKT, LPKT, IEKT, simpleKT, QIKT, and Q-MCKT lie within "
            "0.0012 AUC of each other. CSV: [`data/results/knowledge-tracing-pykt.csv`](../data/results/knowledge-tracing-pykt.csv)", "",
            "## Randomized trials of AI tutors and tutor aids", "",
            "Each row in its own unit. Intervals marked approximated are computed from the reported standard error; "
            "the physics row gives a range of quantile-regression estimates, not an interval.", "",
            "| Trial | Study | Outcome | Estimate | Interval or range | Compared with | Note |", "|---|---|---|---|---|---|---|"]
    for r in tr:
        ref = refs.get(r["key"])
        study = f"[{r['study']}]({href(ref)})" if ref and href(ref) else r["study"]
        unit = "SD" if r["unit"].startswith("standard") else "pp"
        out.append(f"| {r['row']} | {study} | {r['outcome']} | {r['estimate']} {unit} | {r['low']} to {r['high']} ({r['interval']}) "
                   f"| {r['comparison']} | {r['note']} |")
    out += ["", "CSV: [`data/results/trials.csv`](../data/results/trials.csv)", ""]

    def study(r):
        ref = refs.get(r["key"])
        return f"[{r['study']}]({href(ref)})" if ref and href(ref) else r["study"]
    out += ["## Estimates and judgments against outside tests", "",
            "Figure 6B. Correlations describe differences across learners; they do not show that one learner's estimate is right.", "",
            "| Estimate | Study | Outside measure | Correlation | Sample | Where reported | Note |", "|---|---|---|---|---|---|---|"]
    for r in rows(DATA / "results/outside-tests.csv"):
        out.append(f"| {r['estimate_from']} | {study(r)} | {r['outside_measure']} | {r['value']} | {r['sample']} | {r['source_location']} | {r['note']} |")
    out += ["", "CSV: [`data/results/outside-tests.csv`](../data/results/outside-tests.csv)", "",
            "## What tutoring responses convey, and agreement on diagnoses", "",
            "Figure 6C. Naming a mistake is what a response shows; it is not a measure of what the tutor knows about the learner. "
            "κ is agreement corrected for chance.", "",
            "| Who | Study | Measure | Value | Sample | Where reported | Note |", "|---|---|---|---|---|---|---|"]
    for r in rows(DATA / "results/tutoring-responses.csv"):
        value = r["low"] if r["low"] == r["high"] else f"{r['low']} to {r['high']}"
        value = value + "%" if r["unit"] == "percent" else "κ " + value
        out.append(f"| {r['row']} | {study(r)} | {r['measure']} | {value} | {r['sample']} | {r['source_location']} | {r['note']} |")
    out += ["", "CSV: [`data/results/tutoring-responses.csv`](../data/results/tutoring-responses.csv)", ""]
    ab = rows(DATA / "results/algebra-tutor.csv")
    out += ["## One algebra tutor, three models", "",
            f"A case the survey introduces in Section 1: {cites('{{cite:rollinson2015}}', refs)[1:-1]} fitted three models to the same logs. "
            "They forecast about equally well, yet the same stopping rule would skip practice on very different numbers of skills.", "",
            "| Model | Forecast error (RMSE) | Skills given no practice, of about 500 |", "|---|---|---|"]
    for m in ("BKT", "PFA", "AFM"):
        v = {r["measure"]: r["value"] for r in ab if r["item"] == m}
        out.append(f"| {m} | {v['forecast error (RMSE)']} | {v['skills given no practice by a stopping policy']} |")
    out += ["", "CSV: [`data/results/algebra-tutor.csv`](../data/results/algebra-tutor.csv)", ""]
    (ROOT / "results").mkdir(exist_ok=True)
    (ROOT / "results/README.md").write_text("\n".join(out))


def resources(groups, res):
    by = defaultdict(list)
    for r in res:
        by[(r["table"], r["group"])].append(r)
    tabs = []
    for g in groups:
        if g["table"] not in [t for t, _ in tabs]:
            tabs.append((g["table"], g["table_title"]))
    out = ["# Datasets, benchmarks, and tools", "",
           f"The {len(res)} datasets, benchmarks, and tools used or discussed in the survey, in {len(groups)} groups and three tables (R1–R3). Each "
           "group notes what comparison the resources make possible and what they leave open; for each resource, "
           "what it records, what it can be used for, and its limits, checked against the official page on the date given. "
           "The core releases with their scale and what they record about the system's actions are among the "
           "[repository tables](../tables/README.md). Machine-readable: [`data/resource-groups.csv`](../data/resource-groups.csv) and "
           "[`data/resources.csv`](../data/resources.csv).", ""]
    for t, title in tabs:
        n = sum(len(by[(t, g['group'])]) for g in groups if g["table"] == t)
        out.append(f"- [{t}. {title} ({n})](#{anchor(f'{t} {title} {n}')})")
    out.append("")
    for t, title in tabs:
        n = sum(len(by[(t, g['group'])]) for g in groups if g["table"] == t)
        out += [f"## {t}. {title} ({n})", ""]
        for g in (g for g in groups if g["table"] == t):
            out += [f"### {g['group']}", "", f"**Comparison possible.** {g['comparison_possible']}", "",
                    f"**What they leave open.** {g['left_open']}", "",
                    "| Resource | What it records | Use it to | Limits | Checked |", "|---|---|---|---|---|"]
            for r in by[(t, g["group"])]:
                cells = [f"[{r['name']}]({r['url']})", r["material"], r["use"], r["boundary"], r["checked"]]
                out.append("| " + " | ".join(cell(c) for c in cells) + " |")
            out.append("")
    (ROOT / "resources").mkdir(exist_ok=True)
    (ROOT / "resources/README.md").write_text("\n".join(out))


def figures(titles, figure_refs, refs):
    names = defaultdict(list)  # a figure split into panels has several files
    for p in sorted((ROOT / "figures/png").glob("fig*.png")):
        names[re.match(r"fig\d+", p.stem).group(0)].append(p.stem)
    out = ["# Figures", "",
           "The figures of the survey, cropped from the compiled manuscript: vector PDF in [`pdf/`](pdf/), PNG previews in "
           "[`png/`](png/). Short animations in [`gif/`](gif/) show Figure 1 and three ideas of the survey; each opens on "
           "its finished frame. Each figure title states the point the figure makes.", "", "## Animations", ""]
    for f, cap in GIFS:
        if (ROOT / "figures/gif" / f).exists():
            alt = cap.split("**")[1].rstrip(".")
            out += [f'<p align="center"><img src="gif/{f}" width="760" alt="{alt}"></p>', "", cap, ""]
    latest = DATA / "trend-openalex-latest.json"
    if latest.exists():
        paper, now = json.load(open(DATA / "trend-openalex.json")), json.load(open(latest))
        years = sorted({int(y) for v in now["counts"].values() for y in v if int(y) >= 2015})[-3:]
        out += ["## Latest counts", "",
                f"Works per year on the six tasks together as OpenAlex indexes them now (retrieved {now['retrieved']}"
                f"), beside the counts behind Figure 1 (retrieved {paper['retrieved']}). Counts for recent years "
                "rise as indexing catches up.", "",
                "| | " + " | ".join(str(y) for y in years) + " |", "|---|" + "---|" * len(years),
                "| Now | " + " | ".join(f"{sum(v.get(str(y), 0) for v in now['counts'].values()):,}" for y in years) + " |",
                "| Figure 1 | " + " | ".join(f"{sum(v.get(str(y), 0) for v in paper['counts'].values()):,}" for y in years) + " |", ""]
    for n in sorted(titles, key=int):
        stems = names[f"fig{n}"]
        out += [f"## Figure {n}", "", f"**{titles[n]}**", "", READING[int(n)], ""]
        if len(stems) == 1:
            stem = stems[0]
            out += [f'<p align="center"><img src="png/{stem}.png" width="820" alt="Figure {n}"></p>', "",
                    f"[PDF](pdf/{stem}.pdf) · [PNG](png/{stem}.png)", ""]
        else:
            out += ['<p align="center">' + " ".join(f'<img src="png/{s}.png" width="400" alt="Figure {s[3:].split("-")[0]}">'
                                                   for s in stems) + "</p>", "",
                    " · ".join(f"{s[3:].split('-')[0]}: [PDF](pdf/{s}.pdf), [PNG](png/{s}.png)" for s in stems), ""]
        if n in figure_refs:
            out += ["Numbers in the figure: " + "; ".join(f"[{num}] {cites('{{cite:' + k + '}}', refs)[1:-1]}" for num, k in figure_refs[n]) + ".", ""]
    (ROOT / "figures/README.md").write_text("\n".join(out))


def main():
    meta = json.load(open(DATA / "survey.json"))
    refs = rows(DATA / "references.csv")
    for k, (who, year) in labels(refs).items():
        next(r for r in refs if r["key"] == k)["label"] = f"{who} {year}"
    rmap = {r["key"]: r for r in refs}
    tabs = json.load(open(DATA / "tables.json"))
    groups, res = rows(DATA / "resource-groups.csv"), rows(DATA / "resources.csv")
    additions = rows(DATA / "additions.csv")
    papers(refs, meta["sections"], additions)
    tables(tabs, rmap)
    results(rmap)
    resources(groups, res)
    figures(meta["figures"], meta["figure_refs"], rmap)
    coll = sum(1 for r in refs if r["in_collection"])
    kt = len(rows(DATA / "results/knowledge-tracing-pykt.csv"))
    trials = len(rows(DATA / "results/trials.csv"))
    other = sum(len(rows(DATA / f"results/{f}.csv")) for f in ("outside-tests", "tutoring-responses"))
    block = ["<!-- NUMBERS:START -->",
             "| Works listed (cited + repository only) | Works read | Tables | Resources | Results | Figures |", "|---|---|---|---|---|---|",
             f"| {len(refs)} ({sum(1 for r in refs if r.get('cited_in'))} + {len(refs) - sum(1 for r in refs if r.get('cited_in'))}) | {coll} | {len(tabs)} | {len(res)} in {len(groups)} groups | {kt} models, {trials} trials, {other} other comparisons | "
             f"{len(meta['figures'])} + {len(list((ROOT / 'figures/gif').glob('*.gif')))} animations |",
             "<!-- NUMBERS:END -->"]
    readme = (ROOT / "README.md").read_text()
    readme = re.sub(r"<!-- NUMBERS:START -->.*<!-- NUMBERS:END -->", "\n".join(block), readme, flags=re.S)
    (ROOT / "README.md").write_text(readme)
    print(f"papers {len(refs)} ({coll} in the collection), tables {len(tabs)}, resources {len(res)}, results {kt}+{trials}")


if __name__ == "__main__":
    main()
