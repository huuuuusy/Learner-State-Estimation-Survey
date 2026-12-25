# Figures

The figures of the survey, cropped from the compiled manuscript: vector PDF in [`pdf/`](pdf/), PNG previews in [`png/`](png/). Short animations in [`gif/`](gif/) show Figure 1 and three ideas of the survey; each opens on its finished frame. Each figure title states the point the figure makes.

## Animations

<p align="center"><img src="gif/estimate.gif" width="760" alt="What a learner model does"></p>

**What a learner model does.** A learner's state cannot be seen. A learner model reads the answers and makes an estimate, and teachers and learners now read that estimate, so a wrong estimate can mislead them (Section 1).

<p align="center"><img src="gif/loop.gif" width="760" alt="The system's actions shape what it observes next"></p>

**The system's actions shape what it observes next.** When the system picks the item, it decides which responses exist; when it gives a hint, it changes what a correct answer means; when it teaches, it may change the learner, so the record after it can reflect a new state (Section 4.2, Figure 4).

<p align="center"><img src="gif/hint.gif" width="760" alt="A hint read as an error"></p>

**A hint read as an error.** A learner asks for a hint and then answers correctly. In releases that score a hint request as incorrect, such as ASSISTments, the record is correct = 0 with a help field of 1. pyKT drops the help field by default, so the model gets the same record as for a wrong answer (Section 4.3).

<p align="center"><img src="gif/trend.gif" width="760" alt="Figure 1, year by year"></p>

**Figure 1, year by year.** Yearly counts of works matching the six task queries, 2015 to 22 December 2026, summed; about half of the 2026 count comes from the broad LLM tutoring query.

## Latest counts

Works per year on the six tasks together as OpenAlex indexes them now (retrieved 2026-12-22), beside the counts behind Figure 1 (retrieved 2026-12-22). Counts for recent years rise as indexing catches up.

| | 2024 | 2025 | 2026 |
|---|---|---|---|
| Now | 1,299 | 2,286 | 4,440 |
| Figure 1 | 1,299 | 2,286 | 4,440 |

## Figure 1

**Summed counts for the six task queries rose more than fifteenfold from 2015 to 2026, fastest after LLMs arrived.**

Works per year in OpenAlex, stacked by task; 2026 runs to 22 December. Open learner modeling, at the foot of each bar, has too few works to show in most years. Counts: [`data/trend-openalex.json`](../data/trend-openalex.json).

<p align="center"><img src="png/fig1-trend.png" width="820" alt="Figure 1"></p>

[PDF](pdf/fig1-trend.pdf) · [PNG](png/fig1-trend.png)

## Figure 2

**Seen through one triangle, six tasks with different checks share a gap: questions a and b are asked directly mainly of models that state in advance how knowledge shapes responses.**

Read from left to right. The letters on the sides of the triangle are the survey's three questions; the list on the right names the models for which each has been checked. The dashed arrow says that acting on an estimate shapes later evidence.

<p align="center"><img src="png/fig2-framework.png" width="820" alt="Figure 2"></p>

[PDF](pdf/fig2-framework.pdf) · [PNG](png/fig2-framework.png)

## Figure 3

**Each task pairs a form of the learner state estimate with a decision that it can support.**

Diamonds are estimates and squares are the decisions they can support; gray text gives the main modeling assumptions. A robot marks a computational user of the estimate, a person a human one.

<p align="center"><img src="png/fig3-six-tasks.png" width="820" alt="Figure 3"></p>

[PDF](pdf/fig3-six-tasks.pdf) · [PNG](png/fig3-six-tasks.png)

## Figure 4

**Data sources differ in who determines what is observed; in adaptive systems, estimates can guide the generation of further evidence.**

Top: one step of the tutoring loop, in the notation of Equation 1. Bottom: five sources of evidence. The square beside each name says who sets what is observed: white, fixed in advance; half black, partly the system or the tutor as it runs; dashed, the researcher; black, the running system. Gray lines at the foot say what a check of the estimate would need from each source.

<p align="center"><img src="png/fig4-evidence-sources.png" width="820" alt="Figure 4"></p>

[PDF](pdf/fig4-evidence-sources.pdf) · [PNG](png/fig4-evidence-sources.png)

## Figure 5

**Estimation methods have diversified, while some shared knowledge-tracing benchmarks continue to evaluate only predictions of held-out responses.**

Systems and models by year and task, joined along each route.

<p align="center"><img src="png/fig5-timeline.png" width="820" alt="Figure 5"></p>

[PDF](pdf/fig5-timeline.pdf) · [PNG](png/fig5-timeline.png)

## Figure 6

**Gains over DKT vary by dataset, adaptive-assessment estimates correlate with outside tests, two LLMs name mistakes in replies more often than expert tutors, and trial effects range from harm to gain.**

**A** gives AUC minus DKT's under one protocol; the lines join the best result so far. **B** and **C** draw values on a scale from 0 to 1; κ is agreement corrected for chance, and a two-tone bar gives a range. **D** gives trial effects with intervals: an open circle marks an interval that includes zero, and red marks a harmful effect. † working paper, preprint, or technical report. * The report does not state whether the tutor was available during the posttest, and no interval is drawn. Values: [`results/`](../results/README.md).

<p align="center"><img src="png/fig6-checks-in-use.png" width="820" alt="Figure 6"></p>

[PDF](pdf/fig6-checks-in-use.pdf) · [PNG](png/fig6-checks-in-use.png)

## Figure 7

**Usual checks examine models, estimates, tutoring responses, or outcomes; direct checks of questions a and b mainly concern models that specify in advance how knowledge shapes responses.**

Rows are the tasks. The middle columns give the usual checks, by what they examine; the right columns give direct checks of the triangle's questions. A blank under those questions means that no example is shown. Further examples: [the table of examples](../tables/README.md#examples-of-each-check).

<p align="center"><img src="png/fig7-where-checks-apply.png" width="820" alt="Figure 7"></p>

[PDF](pdf/fig7-where-checks-apply.pdf) · [PNG](png/fig7-where-checks-apply.png)

Numbers in the figure: [14] [Beck and Chang 2007](https://doi.org/10.1007/978-3-540-73078-1_17); [24] [Cen, Koedinger and Junker 2006](https://doi.org/10.1007/11774303_17); [51] [Doroudi and Brunskill 2017](https://eric.ed.gov/?id=ED577166); [67] [Glas 2003](https://eric.ed.gov/?id=ED480898); [158] [Rollinson and Brunskill 2015](https://educationaldatamining.org/EDM2015/proceedings/full179-186.pdf); [160] [Rupp and Templin 2008](https://doi.org/10.1177/0013164407301545).
