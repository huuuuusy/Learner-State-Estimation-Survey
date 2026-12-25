# Learner State Estimation in Educational AI: A Survey Through the Assessment Triangle

Companion resources for the survey

> **Learner State Estimation in Educational AI: A Survey Through the Assessment Triangle.** Manuscript in preparation.

Learner models decide when practice ends, which problem comes next, and what a teacher's dashboard shows. Each decision
rests on an estimate of what a learner knows. The survey compares six representative tasks through the assessment triangle
of educational measurement: **cognition** (what is estimated), **observation** (from what evidence), and
**interpretation** (by what inference), and then **evaluation** (how the estimates are checked).

Its main finding: predictive accuracy, label agreement, and learning outcomes do not independently establish that an
individual estimate is valid. Direct tests of whether states can be told apart and keep their intended meaning
focus mainly on models that specify in advance how knowledge shapes responses.

**Start here:** [works by section](papers/README.md) · [tables](tables/README.md) · [results](results/README.md) ·
[datasets and tools](resources/README.md) · [claim–evidence review, for reading or reporting a study](claim-evidence-review/README.md)

<p align="center"><img src="figures/gif/estimate.gif" width="760" alt="A learner's answers go to a learner model, whose estimate a teacher and the learner read"></p>

A learner's state cannot be seen. A learner model reads the answers and makes an estimate, and teachers and learners
now read that estimate, so a wrong estimate can mislead them.

<p align="center"><img src="figures/png/fig2-framework.png" width="820" alt="Figure 2. Six tasks lead through the assessment triangle, whose three parts support an estimate, to the usual checks and to the triangle's three questions, each with where it has been taken up"></p>

## The assessment triangle

Each side of the triangle in Figure 2 poses a question that guides the survey:

- ***a*, cognition and observation.** Can the observations distinguish competing accounts of what a learner knows?
- ***b*, cognition and interpretation.** Do the estimates produced by a fitted model retain their intended meaning?
- ***c*, observation and interpretation.** Does the inference account for the conditions under which the observations were produced, such as a hint?

| Part | The question | Survey | In this repository |
|---|---|---|---|
| **Six tasks** | What does each task take the state to be, what data does it read, what does its estimate decide, and what do the system and people each do? | Sec. 2; Table 2; Fig. 3 | [works](papers/README.md#2-six-tasks-from-estimation-to-educational-decisions) · [Table 2](tables/README.md#table-2-six-tasks) |
| **Cognition** | What state does a model estimate? Findings of the learning sciences beside the models that represent them, and what evidence can support an estimate when no true value can be observed | Sec. 3; Table 3 | [works](papers/README.md#3-cognition-defining-the-learner-state) · [Table 3](tables/README.md#table-3-learning-research-findings) |
| **Observation** | Where does the evidence come from? The tutoring loop, the system's actions as conditions of observation, and fixed tests, logs, simulators, dialogue, and deployed systems | Sec. 4; Fig. 4 | [works](papers/README.md#4-observation-how-evidence-is-generated) · [core releases](tables/README.md#core-releases) · [learner records and dialogue corpora](resources/README.md#r1-learner-records-dialogue-corpora-and-measurement-and-cognitive-modeling-software-30) |
| **Interpretation** | How do responses become estimates? Four approaches across the tasks: models specified in advance, models learned from data, diagnoses in language, and human judgment | Sec. 5; Fig. 5 | [works by approach](papers/README.md#5-interpretation-from-evidence-to-learner-state-estimates) · [representative systems](tables/README.md#representative-systems) · [toolkits and software](resources/README.md#r3-step-level-labels-problem-sets-learner-model-toolkits-data-repositories-and-bayesian-and-experiment-software-25) |
| **Evaluation** | How are the estimates checked? Where the checks in use apply, what they find, and how AI compares with people | Sec. 6; Figs. 6–7 | [works](papers/README.md#6-evaluation-evidence-for-learner-state-estimation) · [results](results/README.md) · [benchmarks and evaluation software](resources/README.md#r2-tutoring-response-benchmarks-adaptive-testing-and-tutoring-software-causal-and-policy-estimators-and-agent-environments-16) |
| **Synthesis** | What does the existing evidence establish, what changes when a tutor picks items, teaches, and helps, and what remains unresolved? | Sec. 7; Tables 4, 5 | [works](papers/README.md#7-synthesis-connecting-evidence-and-learner-state-claims) · [Table 4](tables/README.md#table-4-traditions) · [Table 5](tables/README.md#table-5-what-examining-an-estimate-needs) |

**The six tasks**, each with its own subsection of Section 2:

- **Cognitive diagnosis**: estimating skill mastery
- **Knowledge tracing**: modeling knowledge over time
- **Process and multimodal modeling**: evidence beyond final answers
- **Adaptive assessment**: selecting evidence to refine estimates
- **Diagnosis in tutoring dialogue**: expressing and using estimates in language
- **Open learner modeling**: making estimates open to human inspection

<!-- NUMBERS:START -->
| Works listed (cited + repository only) | Works read | Tables | Resources | Results | Figures |
|---|---|---|---|---|---|
| 367 (217 + 150) | 151 | 11 | 71 in 16 groups | 22 models, 8 trials, 10 other comparisons | 7 + 4 animations |
<!-- NUMBERS:END -->

## What is here

| Folder | Contents |
|---|---|
| [`papers/`](papers/README.md) | Every work cited in the survey, under the section that discusses it, with the works of the study collection marked |
| [`tables/`](tables/README.md) | Tables 1–5 of the survey in readable form with linked citations, and six tables kept here only: the core releases; representative systems of each task; background reviews and conceptual papers; selected and further comparisons with their samples and limits; and examples of each check in Figure 7 |
| [`results/`](results/README.md) | The values behind Figure 6: knowledge tracing under one protocol, estimates against outside tests, what tutoring responses convey, and randomized trials of AI tutors |
| [`claim-evidence-review/`](claim-evidence-review/README.md) | Six questions for checking what a study's evidence supports about learners' knowledge, with a table to fill in, a worked example, and instructions for an AI assistant |
| [`resources/`](resources/README.md) | Datasets, benchmarks, and tools used or discussed in the survey (Tables R1–R3), grouped by use, with what each records, its use, and its limits |
| [`figures/`](figures/README.md) | The seven figures as vector PDF and PNG, and short animations |
| [`data/`](data/README.md) | Machine-readable versions of all of the above, the BibTeX, the OpenAlex counts, and the [literature search queries](data/literature-search.md) |
| [`scripts/`](scripts/) | The scripts that refresh everything from the manuscript and from OpenAlex |

◆ marks the works read for the survey; the other works are cited or listed for reference. Each resource carries the
date its official page was checked.

## Highlights

<p align="center"><img src="figures/gif/trend.gif" width="820" alt="Stacked bars of yearly works matching the six task queries, 2015 to 22 December 2026, growing more than fifteenfold in sum"></p>

- **Yearly counts for the six task queries, summed, rose more than fifteenfold from 2015 to 2026, fastest after LLMs
  arrived** (Fig. 1; 2026 as of 22 December). About half of the 2026 count comes from LLM tutoring, a broad query.
- **Estimation methods have diversified, while some shared knowledge-tracing benchmarks still evaluate only predictions of
  held-out responses** (Fig. 5). Standard models represent skill mastery or learn internal states through that prediction;
  transfer, forgetting, and assistance enter largely through specialized models.

<table><tr>
<td width="50%"><img src="figures/gif/loop.gif" alt="The system picks an item, gives a hint, and teaches; each changes what it observes next"></td>
<td width="50%"><img src="figures/gif/hint.gif" alt="A correct answer after a hint and a wrong answer end up as the same record"></td>
</tr><tr>
<td>What the system does next, picking an item, giving a hint, or teaching, shapes what it observes next.</td>
<td>Some releases score a hint request as an incorrect response. If the help field is then dropped, a hint followed by a correct answer and a wrong answer look the same to the model (Section 4.3).</td>
</tr></table>

- **In adaptive systems, estimates help generate the evidence.** The estimate guides which item comes next and what help
  is given, and both shape what can be observed (Fig. 4).
- **The usual checks do not independently establish that an individual estimate is valid.** They show how well
  responses are forecast, how estimates differ across learners, and whether tutoring helps. Under one protocol, AKT gains
  0.016 to 0.034 in AUC over DKT on four datasets with question identifiers and 0.001 on ASSISTments 2015, which has none.
  Randomized trials mostly test the tutoring as a whole, with effects from harm to gain (Fig. 6; [values](results/README.md)).
- **Direct checks are concentrated in a few models.** Whether states can be told apart (*a*) and whether estimates keep
  their meaning (*b*) are examined mainly for models such as DINA, BKT, AFM, and IRT (Fig. 7;
  [examples](tables/README.md#examples-of-each-check)).

## Reviewing a study, or reporting your own

The [claim–evidence review](claim-evidence-review/README.md) turns the triangle's questions into a one-page table: what is
claimed about the learner, how the evidence came about, whether questions *a*, *b*, and *c* were checked, and what
evidence is still missing. It gives no score. See the [worked example](claim-evidence-review/example-algebra-tutor.md), or
hand the folder to an AI assistant with its [instructions](claim-evidence-review/SKILL.md).

## Using and updating

Requirements: Python 3.9+, PyMuPDF, matplotlib, and Pillow; ffmpeg and TeX Live (TeX Gyre Heros, Source Sans 3, Font
Awesome) for the figures and animations.

```bash
python3 scripts/sync_from_paper.py --tex-dir MANUSCRIPT --build-dir JOURNAL_BUILD --resource-notes NOTES.csv   # authors only: needs the manuscript source
python3 scripts/build_readme.py                 # rebuild papers/, tables/, results/, resources/, figures/ and the numbers above
python3 scripts/trend_openalex.py --offline     # redraw figures/gif/trend.gif from the survey's counts
python3 scripts/scenes.py                       # redraw the other animations
python3 scripts/trend_openalex.py --latest      # counts as OpenAlex indexes them today
```

With each new version of the manuscript, the authors compile it, run the first two commands, and
push. A weekly check flags broken links in the pages and the resource list.

## Contributing

Suggestions of works, datasets, or corrections are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md).

## Citation

Citation details will be added when the survey is published.

## License

Scripts in `scripts/` are under the [MIT License](LICENSE). Figures, data, and text are under
[CC BY 4.0](LICENSE-DATA). Icons in the figures are from [Font Awesome Free](https://fontawesome.com/license/free)
(CC BY 4.0). The bibliographic entries describe third-party works, which remain under their own copyright; the trend
counts come from [OpenAlex](https://openalex.org) (CC0).
