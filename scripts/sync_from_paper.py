"""Refresh the repository from a build of the survey: figures, works read, resources, references, section titles.

    python3 scripts/sync_from_paper.py --tex-dir PATH/TO/MANUSCRIPT --build-dir PATH/TO/JOURNAL/BUILD \
        --resource-notes PATH/TO/resource-directory.csv

--tex-dir      the LaTeX source (main-V3.tex, references.bib, tables/tab-map.tex, figures/trend-openalex.json)
--build-dir    a compiled main-V3.tex (main.pdf and main.aux)
--resource-notes  per-resource notes (material, use, boundary, date checked), matched to the appendix tables by name
Then run scripts/build_readme.py.
"""
import argparse, csv, json, re, shutil, unicodedata
from collections import defaultdict
from pathlib import Path

import fitz  # PyMuPDF

from build_readme import labels

ROOT = Path(__file__).resolve().parents[1]
FIGURES = {1: "trend", 2: "framework", 3: "six-tasks", 4: "evidence-sources", 5: "timeline",
           6: "checks-in-use", 7: "where-checks-apply"}
TABLES = {"tab:resources-data": "R1", "tab:resources-bench": "R2", "tab:resources-tool": "R3"}  # resource tables
# Material kept outside the article, untypeset, in the manuscript repository: each file and how the
# works it cites are listed here when the article itself does not cite them
SIDE = {"tables/tab-map.tex": "Works read", "tables/tab-reviews.tex": "Background reviews and conceptual papers",
        "tables/tab-methods.tex": "Representative systems", "tables/tab-resources.tex": "Research resources",
        "tables/tab-related-work.tex": "Methodological background", "tables/tab-works-read-note.tex": "Works read",
        # tables kept outside the article
        "tables/tab-comparisons.tex": "Selected comparisons", "tables/tab-comparisons2.tex": "Further comparisons",
        "tables/tab-check-examples.tex": "Examples of each kind of evidence",
        # the releases table, kept outside the article
        "tables/tab-datasets.tex": "Core releases"}
ACC = {"'": "\u0301", "`": "\u0300", "^": "\u0302", '"': "\u0308", "~": "\u0303", "c": "\u0327", "v": "\u030c",
       "=": "\u0304", "u": "\u0306", "H": "\u030b", ".": "\u0307"}


def clean(s):
    """LaTeX text to plain Unicode."""
    s = re.sub(r"~?\\cite[pt]?\{[^}]*\}", "", s)
    s = re.sub(r"\\addlinespace(\[[^\]]*\])?", "", s)
    s = re.sub(r"\\([`'^\"~=.]|[cvuH](?=[\s{]))\s*\{?\\?([A-Za-z])\}?",
               lambda m: unicodedata.normalize("NFC", m.group(2) + ACC[m.group(1)]), s)
    s = s.replace("``", "\u201c").replace("''", "\u201d").replace("~", " ")
    s = s.replace("\\ss", "ß").replace("\\o", "ø").replace("\\l", "ł").replace("\\aa", "å")
    s = re.sub(r"\\(?:textcolor|href)\{[^}]*\}\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\[a-zA-Z]+\{([^}]*)\}", r"\1", s)
    s = s.replace("\\qmark", "?")
    s = re.sub(r"\\(?:par|emph|textit|textbf)\b", " ", s)
    s = s.replace("{", "").replace("}", "").replace("\\&", "&").replace("\\%", "%").replace("---", "—").replace("--", "–")
    s = s.replace("\\", "")
    return re.sub(r"\s+", " ", s).strip(" ;")


def key_name(s):
    return re.sub(r"[^a-z0-9]", "", clean(s).lower())


def field(entry, name):
    m = re.search(rf"\b{name}\s*=\s*", entry)
    if not m:
        return ""
    i, depth, buf = m.end(), 0, ""
    if entry[i] == '"':
        return entry[i + 1:entry.index('"', i + 1)]
    for ch in entry[i:]:
        if ch == "{":
            depth += 1
            if depth == 1:
                continue
        if ch == "}":
            depth -= 1
            if depth == 0:
                break
        if depth == 0 and ch in ",\n":
            break
        buf += ch
    return buf


def figures(build):
    """Crop each figure from the journal build: every float sits at the top of its page, above its caption."""
    for sub in ("pdf", "png"):
        (ROOT / "figures" / sub).mkdir(parents=True, exist_ok=True)
    doc = fitz.open(build / "main.pdf")
    caps = [(int(m.group(1)), m.group(2), p, fitz.Rect(b[:4])) for p, page in enumerate(doc) for b in page.get_text("blocks")
            for m in [re.match(r"Fig\. (\d+)([a-f]?)\. ", b[4])] if m]  # a figure split into panels would be numbered 3a, 3b, ...
    for n, panel, p, cap in caps:
        page = doc[p]
        head = max((fitz.Rect(b[:4]).y1 for b in page.get_text("blocks") if b[1] < 70), default=40)
        prev = max([c.y1 for k, _, q, c in caps if q == p and c.y1 < cap.y0] + [head])
        boxes = [d["rect"] for d in page.get_drawings()] + [fitz.Rect(i["bbox"]) for i in page.get_image_info()]
        words = [fitz.Rect(w[:4]) for w in page.get_text("words")]
        if cap.width < 0.7 * page.rect.width:  # a wrapped figure beside the text: its drawings, and labels just above them
            boxes = [r for r in boxes if r.x0 >= cap.x0 - 4 and r.y1 <= cap.y0 - 1 and r.y0 > prev + 1]
            top = min(r.y0 for r in boxes)
            boxes += [w for w in words if w.x0 >= cap.x0 - 4 and top - 14 < w.y0 and w.y1 <= cap.y0 - 1]
        else:
            boxes += words
        boxes = [r for r in boxes if r.y0 > prev + 1 and r.y1 <= cap.y0 - 1 and r.width < page.rect.width]
        clip = fitz.Rect(cap.x0 - 2, min(r.y0 for r in boxes) - 3, cap.x1 + 2, max(r.y1 for r in boxes) + 3)
        name = f"fig{n}{panel}-{FIGURES[n]}"
        out = fitz.open(); pg = out.new_page(width=clip.width, height=clip.height)
        pg.show_pdf_page(pg.rect, doc, p, clip=clip); out.save(ROOT / "figures/pdf" / f"{name}.pdf")
        page.get_pixmap(dpi=440, clip=clip).save(ROOT / "figures/png" / f"{name}.png")
    return len(caps)


def figure_titles(tex):
    out = {}
    labels = {"fig:trend": 1, "fig:framework": 2, "fig:chain": 3, "fig:scenes": 4, "fig:timeline": 5,
              "fig:results": 6, "fig:examples": 7}
    for label, n in labels.items():
        at = tex.find(f"\\label{{{label}}}")
        if at < 0:  # a panel set labelled with \plainfiglabel
            at = tex.index(f"\\plainfiglabel{{{label}}}")
        cap = tex[tex.rindex("\\caption{\\textbf{", 0, at) + len("\\caption{\\textbf{"):at]
        out[n] = clean(cap[:cap.index("}", cap.index(".") if "." in cap else 0)])
    return out


def figure_refs(tex_dir, build):
    """Works a figure cites by number, so that the figures page can name them."""
    number = dict(re.findall(r"\\bibcite\{([^}]+)\}\{\{(\d+)\}", (build / "main.aux").read_text()))
    keys = {k.strip() for g in re.findall(r"\\cite[pt]?\{([^}]*)\}", (tex_dir / "figures/fig-examples.tex").read_text()) for k in g.split(",")}
    return {"7": sorted(([int(number[k]), k] for k in keys))}


def sections(build):
    out = {}
    for num, title in re.findall(r"\\newlabel\{sec:[^}]*\}\{\{([0-9A-Z.]+)\}\{[^}]*\}\{([^}]*)\}", (build / "main.aux").read_text()):
        out.setdefault(num, clean(title))
    return dict(sorted(out.items(), key=lambda kv: [int(x) if x.isdigit() else 100 + ord(x) for x in kv[0].split(".")]))


def braced(s, i):
    """Index just past the brace group that opens at s[i]."""
    depth = 0
    for j in range(i, len(s)):
        depth += {"{": 1, "}": -1}.get(s[j], 0)
        if depth == 0:
            return j + 1
    return len(s)


def english(s):
    """Keep the English half of every \\bi{English}{Chinese}."""
    while "\\bi{" in s:
        i = s.index("\\bi{"); a = braced(s, i + 3); b = braced(s, a)
        s = s[:i] + s[i + 4:a - 1] + s[b:]
    return s


def cite_markers(s):
    """\\citet{a,b} and \\citep[..]{a,b} become {{cite:a,b}}, rendered later as linked author-year."""
    return re.sub(r"~?\\cite[pt]?(?:\[[^\]]*\])?\{([^}]*)\}", lambda m: "{{cite:" + m.group(1).replace(" ", "") + "}}", s)


def split_top(s, sep):
    """Split at sep where no brace is open."""
    parts, depth, cur, i = [], 0, "", 0
    while i < len(s):
        if s.startswith(sep, i) and depth == 0:
            parts.append(cur); cur = ""; i += len(sep); continue
        depth += {"{": 1, "}": -1}.get(s[i], 0)
        cur += s[i]; i += 1
    return parts + [cur]


LABELS = {}  # label -> number in the journal build, filled in main()


def table_text(s):
    s = re.sub(r"\\ref\{([^}]*)\}", lambda m: LABELS.get(m.group(1), m.group(1)), s)
    s = re.sub(r"\\midrule\b", "", s)  # a rule between rows
    s = re.sub(r"\\begin\{tabular\}\[t\]\{@\{\}c@\{\}\}(.*?)\\\\(.*?)\\end\{tabular\}", r"\1 \2", s)  # Table 4: a header cell on two lines
    s = re.sub(r"\\newline\s*", ": ", s)  # Table 1: group name, then its surveys
    s = re.sub(r"\\ptic\{[^}]*\}\{[^}]*\}(?:\\,)?|\\(?:tsq|famsq)\{[^}]*\}", "", s)  # part icons and task squares
    s = re.sub(r"\\act(?![a-zA-Z])", "■", s)  # Table 4: the action a tradition bears on
    s = re.sub(r"\\lft\{([^}]*)\}", r"\1", s)  # Table 4: what remains, in red
    s = re.sub(r"\\addlinespace(\[[^\]]*\])?", "", s)
    s = re.sub(r"\\rlap\{\$\^(\w)\$\}", r" (note \1)", s)
    s = s.replace("\\protect", "").replace("\\tck", "yes").replace("$^\\dagger$", "†")
    s = re.sub(r"\$([^$]+)\$", lambda m: m.group(0) if "^" in m.group(1) else re.sub(r"\s+", " ", m.group(1).replace("\\rightarrow", "→").replace("_{u+1}", "ᵤ₊₁").replace("_u", "ᵤ")), s)   # Equation 1 symbols; note marks such as $^a$ stay
    s = clean(cite_markers(s).replace("{{cite:", "\x00").replace("}}", "\x01"))
    return s.replace("\x00", "{{cite:").replace("\x01", "}}")


def paper_tables(tex, tex_dir):
    """The body tables and the repository tables (representative systems, background reviews) as rows of English cells."""
    sources = {"tab:surveys": tex, "tab:cognition": (tex_dir / "tables/tab-cognition.tex").read_text(),
               "tab:datasets": (tex_dir / "tables/tab-datasets.tex").read_text(),
               "tab:families": (tex_dir / "tables/tab-families.tex").read_text(), "tab:traditions": tex, "tab:record": tex,
               "tab:reviews": (tex_dir / "tables/tab-reviews.tex").read_text(),
               "tab:methods": (tex_dir / "tables/tab-methods.tex").read_text(),
               # tables kept outside the article
               "tab:comparisons": (tex_dir / "tables/tab-comparisons.tex").read_text(),
               "tab:comparisons2": (tex_dir / "tables/tab-comparisons2.tex").read_text(),
               "tab:checkexamples": (tex_dir / "tables/tab-check-examples.tex").read_text()}
    out = {}
    for label, src in sources.items():
        src = english(src)
        at = src.index(f"\\label{{{label}}}")
        start = max(src.rfind("\\begin{table", 0, at), src.rfind("\\begin{longtable", 0, at))
        end = min(x for x in (src.find("\\end{table", at), src.find("\\end{longtable", at)) if x >= 0)
        block = src[start:end]
        c = block.index("\\caption{"); cap = block[c + 8:braced(block, c + 8) - 1]
        title = table_text(re.search(r"\\textbf\{(.*?)\}", cap, re.S).group(1))
        note = table_text(cap[cap.index("}", cap.index("\\textbf{")) + 1:])
        note = note.replace("red names what remains", "the words before each colon name what remains")  # no color in Markdown
        if "\\endlastfoot" in block:  # a longtable: header before the first \midrule, rows after \endlastfoot
            head = block[block.index("\\toprule") + 8:block.index("\\midrule")]
            body = block[block.index("\\endlastfoot") + len("\\endlastfoot"):]
        else:
            body = block[block.index("\\toprule") + 8:block.index("\\bottomrule")]
            head, body = body.split("\\midrule", 1)
            if "\\cmidrule" in head:  # two header rows (Table 4): a spanning label goes before each name under it
                top, low = re.split(r"\\\\\s*\\cmidrule(?:\([^)]*\))?\{[^}]*\}", head, maxsplit=1)
                over = []
                for c in split_top(top, "&"):
                    m = re.match(r"\s*\\multicolumn\{(\d+)\}\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}\{(.*)\}\s*$", c, re.S)
                    over += [m.group(2) + ":"] * int(m.group(1)) if m else [c.strip()]
                head = " & ".join(f"{o} {c.strip()}".strip() for o, c in zip(over, split_top(low.rsplit("\\\\", 1)[0], "&"), strict=True)) + "\\\\"
        rows, group = [], ""
        for raw in split_top(body, "\\\\"):
            raw = re.sub(r"^\*?\s*(?:(?:\\addlinespace(?:\[[^\]]*\])?|\\midrule\b)\s*)*", "", raw.strip())  # row-break star, extra space
            if not raw:
                continue
            if raw.startswith("\\multicolumn"):
                i = braced(raw, raw.index("{")); i = braced(raw, i)  # skip the column count and the alignment
                span = table_text(raw[i + 1:braced(raw, i) - 1])
                if label == "tab:record":  # Table 5: the last row spans the columns
                    part, text = span.split(": ", 1)
                    rows.append({"group": "", "cells": [part, text] + [""] * (len(split_top(head, "&")) - 2)})  # part, then the sentence
                else:
                    group = span
                continue
            cells = [c for c in split_top(raw, "&")]
            if cells[-1].lstrip().startswith("\\multicolumn"):  # Table 1: the evaluation row spans the four columns
                c = cells.pop().strip(); i = braced(c, c.index("{")); n = int(c[c.index("{") + 1:i - 1]); i = braced(c, i)
                cells += [""] * (n - 1) + [c[i + 1:braced(c, i) - 1]]
            scale = ""
            if label == "tab:datasets":
                sm = re.search(r"\{\\scriptsize\\color\{[^}]*\}(.*?)\}", cells[0])
                if sm:
                    scale = table_text(sm.group(1)); cells[0] = cells[0].replace(sm.group(0), "")
            cells = [table_text(x) for x in cells]
            cells = [{"--": "not recorded", "n.s.": "not stated"}.get(x, x) for x in cells]
            if label == "tab:datasets":
                cells.insert(1, scale)
            rows.append({"group": group, "cells": cells})
        cols = [table_text(x) for x in split_top(head.strip().rstrip("\\").strip(), "&")]
        if label == "tab:datasets":
            cols = ["Release", "Scale"] + cols[1:]
        out[label] = {"title": title, "note": note, "columns": cols, "rows": rows}
    return out


def cited_by_section(tex, tex_dir):
    """Section number where each key is cited, walking the source in order (inputs expanded)."""
    tex = re.sub(r"\\input\{((?:tables|figures)/[^}]+)\}",
                 lambda m: (tex_dir / (m.group(1) + ("" if m.group(1).endswith(".tex") else ".tex"))).read_text()
                 if (tex_dir / (m.group(1) + ".tex")).exists() else "", tex)
    tex = tex[tex.index("\\begin{document}"):]
    sec, sub, appendix, where = 0, 0, False, defaultdict(list)
    for m in re.finditer(r"\\appendix\b|\\(section|subsection)\{|\\cite[pt]?(?:\[[^\]]*\])?\{([^}]*)\}", tex):
        if m.group(0).startswith("\\appendix"):
            appendix, sec, sub = True, 0, 0
        elif m.group(1) == "section":
            sec, sub = sec + 1, 0
        elif m.group(1) == "subsection":
            sub += 1
        else:
            num = (chr(64 + sec) if appendix else str(sec)) + (f".{sub}" if sub else "")
            for k in m.group(2).split(","):
                if num not in where[k.strip()]:
                    where[k.strip()].append(num)
    return where


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tex-dir", type=Path, required=True)
    ap.add_argument("--build-dir", type=Path, required=True)
    ap.add_argument("--resource-notes", type=Path, required=True)
    a = ap.parse_args()
    (ROOT / "data").mkdir(exist_ok=True)
    tex = (a.tex_dir / "main-V3.tex").read_text()

    n = figures(a.build_dir)
    LABELS.update(re.findall(r"\\newlabel\{([^}]*)\}\{\{([^}]*)\}", (a.build_dir / "main.aux").read_text()))
    meta = {"figures": figure_titles(tex), "figure_refs": figure_refs(a.tex_dir, a.build_dir), "sections": sections(a.build_dir)}
    sec, sub, appendix = 0, 0, False  # headings without a label are missing from the .aux; take them from the source
    for m in re.finditer(r"\\appendix\b|\\(section|subsection)\{([^}]*)\}", tex[tex.index("\\begin{document}"):]):
        if m.group(0).startswith("\\appendix"):
            appendix, sec, sub = True, 0, 0; continue
        sec, sub = (sec + 1, 0) if m.group(1) == "section" else (sec, sub + 1)
        num = (chr(64 + sec) if appendix else str(sec)) + (f".{sub}" if sub else "")
        meta["sections"].setdefault(num, clean(m.group(2)))

    # references: entries cited in the survey
    bib = (a.tex_dir / "references.bib").read_text()
    entries = {m.group(2).strip(): m.group(0) for m in re.finditer(r"@(\w+)\{([^,]+),(.*?)\n\}", bib, re.S)}
    cited = []
    aux = "".join(p.read_text() for p in sorted(a.build_dir.glob("*.aux")))  # main list and the supplement's (bibunits)
    for k in re.findall(r"\\citation\{([^}]*)\}", aux):
        cited += [x.strip() for x in k.split(",") if x.strip() and x.strip() not in cited]
    side = defaultdict(list)
    for fn, what in SIDE.items():
        p = a.tex_dir / fn
        if p.exists():
            for g in re.findall(r"\\cite[pt]?\*?(?:\[[^\]]*\])?\{([^}]*)\}", p.read_text()):
                for k in (x.strip() for x in g.split(",")):
                    if k and what not in side[k]:
                        side[k].append(what)
    keep = sorted(k for k in entries if k in cited or k in side)
    (ROOT / "data/references.bib").write_text("\n\n".join(entries[k] for k in keep) + "\n")

    # official pages for entries whose BibTeX has neither DOI nor URL; an arXiv number is its own link
    extra = {r["key"]: r["url"] for r in csv.DictReader(open(ROOT / "data/extra-links.csv"))}

    def page(k, e, venue):
        arxiv = re.match(r"arXiv:(\d{4}\.\d{4,5})", venue)
        return (field(e, "url").replace("\\_", "_").replace("\\%", "%").strip()
                or ("" if field(e, "doi") else extra.get(k, f"https://arxiv.org/abs/{arxiv.group(1)}" if arxiv else "")))

    # works read
    rows = []
    for line in (a.tex_dir / "tables/tab-map.tex").read_text().splitlines():
        m = re.match(r"\\citet\{([^}]+)\} & (\d{4}) & (.*?) \\\\", line)
        if m:
            k, yr, sec = m.groups(); e = entries.get(k, "")
            venue = field(e, "journal") or field(e, "booktitle") or field(e, "publisher") or field(e, "howpublished")
            rows.append({"key": k, "year": yr, "authors": clean(field(e, "author")), "title": clean(field(e, "title")),
                         "venue": clean(venue), "doi": field(e, "doi").replace("\\_", "_").strip(), "url": page(k, e, clean(venue)),
                         "sections": "" if sec.strip() == "--" else sec.strip()})
    with open(ROOT / "data/works-read.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

    # resources: groups as in the paper, per-resource notes matched by name
    notes = {key_name(r["name"]): r for r in csv.DictReader(open(a.resource_notes))}
    groups, res = [], []
    rtex = (a.tex_dir / "tables/tab-resources.tex").read_text()
    for label, table in TABLES.items():
        start = rtex.index(f"\\label{{{label}}}"); body = rtex[start:rtex.index("\\end{longtable}", start)]
        caption = clean(re.search(r"\\textbf\{(.*?):", rtex[rtex.rindex("\\caption{", 0, start):start]).group(1))
        for line in body.splitlines():
            m = re.match(r"\\textbf\{([^}]*)\}\\par (.*)", line)
            if not m:
                continue
            cols = re.split(r"\s&\s", m.group(2).rstrip("\\ "))
            group = clean(m.group(1))
            groups.append({"table": table, "table_title": caption, "group": group,
                           "comparison_possible": clean(cols[1]), "left_open": clean(cols[2]).rstrip("* ")})
            for url, name in re.findall(r"\\href\{([^}]*)\}\{\\textcolor\{\w+\}\{(.*?)\}\}", cols[0]):
                note = notes.get(key_name(name), {})
                res.append({"table": table, "group": group, "name": clean(name), "url": url,
                            "material": clean(note.get("material_en", "")), "use": clean(note.get("use_en", "")),
                            "boundary": clean(note.get("boundary_en", "")), "checked": note.get("verified_on", "")})
    for fname, data in (("resource-groups.csv", groups), ("resources.csv", res)):
        with open(ROOT / "data" / fname, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(data[0])); w.writeheader(); w.writerows(data)

    # every cited work, with the sections that cite it and whether it is in the collection of Table A7
    where = cited_by_section(tex, a.tex_dir)
    read = {r["key"] for r in rows}
    refs = []
    for k in keep:
        e = entries[k]
        venue = field(e, "journal") or field(e, "booktitle") or field(e, "publisher") or field(e, "howpublished")
        refs.append({"key": k, "year": field(e, "year").strip(), "authors": clean(field(e, "author")),
                     "title": clean(field(e, "title")), "venue": clean(venue), "doi": field(e, "doi").replace("\\_", "_").strip(),
                     "url": page(k, e, clean(venue)), "cited_in": ", ".join(where.get(k, [])),
                     "in_collection": "yes" if k in read else "",
                     "listed_in": "" if where.get(k) else ", ".join(side.get(k, []))})
    with open(ROOT / "data/references.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(refs[0])); w.writeheader(); w.writerows(refs)

    # Tables 1-5 and the repository tables: JSON with citation markers for the pages, CSV with plain author-year for reuse
    tables = paper_tables(tex, a.tex_dir)
    numbers = {lab: LABELS.get(lab, "") for lab in tables}  # as in the journal build; repository-only tables have none
    slugs = {"tab:surveys": "existing-surveys", "tab:cognition": "learning-research-findings", "tab:datasets": "core-releases",
             "tab:families": "six-tasks", "tab:traditions": "traditions", "tab:record": "what-examining-an-estimate-needs", "tab:reviews": "background-reviews",
             "tab:methods": "representative-systems", "tab:comparisons": "selected-comparisons",
             "tab:comparisons2": "further-comparisons", "tab:checkexamples": "examples-of-each-check"}
    names = {lab: (f"table{numbers[lab]}-" if numbers[lab] else "table-") + slugs[lab] for lab in tables}
    short = labels(refs)

    def plain(s):
        def lab(m):
            return "; ".join("{} ({})".format(*short[k]) for k in m.group(1).split(",") if k in short)
        return re.sub(r"\{\{cite:([^}]*)\}\}", lab, s).strip()

    (ROOT / "data/tables").mkdir(exist_ok=True)
    for label, t in tables.items():
        t["number"], t["file"] = numbers[label], names[label]
        with open(ROOT / "data/tables" / f"{names[label]}.csv", "w", newline="") as f:
            w = csv.writer(f); grouped = any(r["group"] for r in t["rows"])
            w.writerow((["Group"] if grouped else []) + t["columns"])
            for r in t["rows"]:
                w.writerow(([r["group"]] if grouped else []) + [plain(c) for c in r["cells"]])
    tables = dict(sorted(tables.items(), key=lambda kv: (not kv[1]["number"], kv[1]["number"][:1].isalpha(), kv[1]["number"])))
    json.dump(tables, open(ROOT / "data/tables.json", "w"), indent=1, ensure_ascii=False)

    shutil.copy(a.tex_dir / "figures/trend-openalex.json", ROOT / "data/trend-openalex.json")
    json.dump(meta, open(ROOT / "data/survey.json", "w"), indent=1, ensure_ascii=False)
    missing = [r["name"] for r in res if not r["material"]]
    print(f"{n} figures, {len(keep)} references, {len(rows)} works read, {len(res)} resources in {len(groups)} groups;"
          f" resources without notes: {missing}")


if __name__ == "__main__":
    main()
