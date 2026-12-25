# Data

Generated from the manuscript by `scripts/sync_from_paper.py`, except the files in `results/`, `extra-links.csv`, `additions.csv`, and
`literature-search.md`, which are edited by hand. Rebuild the pages with `scripts/build_readme.py` after any change.

| File | Contents |
|---|---|
| `references.csv` | Every work cited in the survey. Columns: `key`, `year`, `authors`, `title`, `venue`, `doi`, `url`, `cited_in` (sections of the article that cite it), `in_collection` (`yes` for the works read), `listed_in` (for works the article does not cite: where this repository lists them, such as works read, background reviews, representative systems, or research resources) |
| `references.bib` | BibTeX for every cited work |
| `works-read.csv` | The works read for the survey: `key`, `year`, `authors`, `title`, `venue`, `doi`, `url`, `sections` (sections that discuss it; empty if read and kept without being discussed) |
| `tables/` | Tables 1–5 of the survey and the six repository tables as CSV, citations written as author and year; `tables.json` holds the same with citation keys |
| `resource-groups.csv` | The groups of this repository's resource tables (R1–R3): `table`, `table_title`, `group`, `comparison_possible`, `left_open` |
| `resources.csv` | One row per resource: `table`, `group`, `name`, `url`, `material` (what it records), `use`, `boundary` (its limits), `checked` (date checked against the official page) |
| `results/knowledge-tracing-pykt.csv` | AUC under the pyKT protocol on ASSISTments 2015 and Eedi (NeurIPS 2020 Education Challenge; five-fold mean and standard deviation), with the source table of each value and whether Figure 6 draws it |
| `results/trials.csv` | The randomized trials of Figure 6: outcome, unit, estimate, interval or range and how it was obtained, comparison condition, and status |
| `results/outside-tests.csv` | Figure 6B: correlations of adaptive-assessment estimates and of teachers' judgments with outside tests, with sample and place in the source |
| `results/tutoring-responses.csv` | Figure 6C: how often tutoring responses identify the learner's mistake, and agreement on diagnoses among LLMs and human coders, with sample and place in the source |
| `results/algebra-tutor.csv` | The values of the algebra-tutor case in Section 1, as reported for one algebra tutor's logs by Rollinson and Brunskill (2015): forecast error and the skills a stopping policy stops at once, per model; and the skills whose fitted guess and slip are at most .5 or not, with how well two stopping rules agree on each |
| `extra-links.csv` | Official pages for cited works whose BibTeX has neither DOI nor URL, with the date checked; works with an arXiv number link to arXiv |
| `literature-search.md` | The queries behind Section 1.2: the five query families run in IEEE Xplore, the ACM Digital Library, and ERIC, the three OpenAlex families, and the Google Scholar supplement, with dates and filters (edited by hand) |
| `trend-openalex.json` | The counts behind Figure 1 (retrieved 2026-12-22), with each task's query. Field-level counts, not the works read; a work matching two queries is counted in both |
| `trend-openalex-latest.json` | The same queries counted again at a later date with `scripts/trend_openalex.py --latest` |
| `additions.csv` | Works suggested after the current version, not read for the survey; shown at the end of `papers/` |
| `survey.json` | Section and figure titles of the current version, and the works cited by number in Figure 7 |
