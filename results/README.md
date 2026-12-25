# Results

What the usual checks find (Section 6.1, Figure 6). Values are copied from the cited tables and papers; rows differ in outcome, standardizer, and design.

<p align="center"><img src="../figures/png/fig6-checks-in-use.png" width="820" alt="Figure 6"></p>

## Knowledge tracing under one protocol

AUC (five-fold mean ± standard deviation) under the pyKT protocol ([Liu et al. 2022b](https://doi.org/10.52202/068431-1347)), on Eedi (the NeurIPS 2020 Education Challenge data, tasks 3 and 4, question level; NIPS34 in pyKT) and ASSISTments 2015 (one level of IDs only). Later papers count as the same protocol only when they use pyKT's partitions and report pyKT's baselines cell by cell. **Bold**: best so far on Eedi. Empty: not reported or not applicable (see note).

| Model | Year | Venue | Eedi AUC | ASSISTments 2015 AUC | Source | Note |
|---|---|---|---|---|---|---|
| DKT | 2015 | NeurIPS | **0.7689 ± 0.0002** | 0.7271 ± 0.0005 | pyKT Tables 2, 8, 10 |  |
| DKVMN | 2017 | WWW | 0.7673 ± 0.0004 | 0.7227 ± 0.0004 | pyKT Tables 2, 8, 10 |  |
| DKT+ | 2018 | L@S | **0.7696 ± 0.0002** | 0.7285 ± 0.0006 | pyKT Tables 2, 8, 10 |  |
| DKT-F | 2019 | WWW | **0.7733 ± 0.0003** |  | pyKT Tables 2, 8, 10 | ASSISTments 2015 marked not applicable in pyKT |
| DeepIRT | 2019 | EDM | 0.7672 ± 0.0006 |  | QIKT Table 2 | ASSISTments 2015 not reported |
| GKT | 2019 | IEEE/WIC/ACM WI | 0.7689 ± 0.0024 | 0.7258 ± 0.0012 | pyKT Tables 2, 8, 10 |  |
| KQN | 2019 | LAK | 0.7684 ± 0.0003 | 0.7254 ± 0.0004 | pyKT Tables 2, 8, 10 |  |
| SAKT | 2019 | EDM | 0.7517 ± 0.0005 | 0.7114 ± 0.0003 | pyKT Tables 2, 8, 10 |  |
| AKT | 2020 | KDD | **0.8033 ± 0.0003** | 0.7281 ± 0.0004 | pyKT Tables 2, 8, 10 |  |
| SAINT | 2020 | L@S | 0.7873 ± 0.0007 | 0.7026 ± 0.0011 | pyKT Tables 2, 8, 10 |  |
| qDKT | 2020 | EDM | 0.7995 ± 0.0008 |  | QIKT Table 2 | ASSISTments 2015 not reported |
| ATKT | 2021 | ACM MM | 0.7665 ± 0.0001 | 0.7245 ± 0.0007 | pyKT Tables 2, 8, 10 | corrected implementation (the original used future labels) |
| DKT-IRT | 2021 |  | 0.7695 ± 0.0004 |  | QIKT Table 2 | as cited by QIKT; ASSISTments 2015 not reported |
| HawkesKT | 2021 | WSDM | 0.7767 ± 0.0010 |  | sparseKT Table 1 | ASSISTments 2015 not applicable: needs question and KC IDs |
| IEKT | 2021 | SIGIR | **0.8045 ± 0.0002** |  | simpleKT Table 2 | ASSISTments 2015 not applicable: needs question and KC IDs |
| LPKT | 2021 | KDD | 0.8035 ± 0.0003 |  | simpleKT Table 2 | ASSISTments 2015 not applicable |
| AT-DKT | 2023 | WWW | 0.7816 ± 0.0002 |  | AT-DKT Table 2 | ASSISTments 2015 not reported |
| QIKT | 2023 | AAAI | 0.8044 ± 0.0005 |  | QIKT Table 2 | ASSISTments 2015 not reported |
| simpleKT | 2023 | ICLR | 0.8035 ± 0.0000 | 0.7248 ± 0.0005 | simpleKT Table 2 |  |
| sparseKT-soft | 2023 | SIGIR | 0.7994 ± 0.0005 | 0.7219 ± 0.0006 | sparseKT Table 1 |  |
| sparseKT-topK | 2023 | SIGIR | 0.7997 ± 0.0005 | 0.7203 ± 0.0005 | sparseKT Table 1 |  |
| Q-MCKT | 2025 | TKDD | 0.8035 ± 0.0004 |  | Q-MCKT Table 2 | ASSISTments 2015 not reported |

On Eedi, AKT, LPKT, IEKT, simpleKT, QIKT, and Q-MCKT lie within 0.0012 AUC of each other. CSV: [`data/results/knowledge-tracing-pykt.csv`](../data/results/knowledge-tracing-pykt.csv)

## Randomized trials of AI tutors and tutor aids

Each row in its own unit. Intervals marked approximated are computed from the reported standard error; the physics row gives a range of quantile-regression estimates, not an interval.

| Trial | Study | Outcome | Estimate | Interval or range | Compared with | Note |
|---|---|---|---|---|---|---|
| Nigeria chatbot | [De Simone et al. (2025)](https://doi.org/10.1596/1813-9450-11125) | unassisted test | 0.31 SD | 0.18 to 0.44 (approximated from the reported standard error) | no program | working paper; the design cannot separate chatbot use from additional study time |
| estimate-based sequencing | [Chung et al. (2026)](https://arxiv.org/abs/2608.16907) | unassisted test | 0.156 SD | 0.02 to 0.30 (approximated from the reported standard error) | the same chat tutor with a fixed sequence | preprint |
| GPT-4, no safeguards | [Bastani et al. (2025)](https://doi.org/10.1073/pnas.2422633122) | unassisted test | -0.19 SD | -0.35 to -0.04 (approximated; converted with the control group's standard deviation) | textbook |  |
| GPT-4 with safeguards | [Bastani et al. (2025)](https://doi.org/10.1073/pnas.2422633122) | unassisted test | -0.01 SD | -0.11 to 0.08 (approximated; converted with the control group's standard deviation) | textbook |  |
| Gemini, Star Maths | [LearnLM Team and Eedi (2026)](https://services.google.com/fh/files/misc/learnlm_oct26.pdf) | Star Maths, externally scored standardized test | 0.02 SD | -0.12 to 0.16 (credible interval) | standard remediation | technical report; the arm given the student's past work |
| GPT-4 tutor, physics | [Kestin et al. (2025)](https://doi.org/10.1038/s41598-025-97652-6) | post-test | 0.63 SD | 0.73 to 1.3 (range of quantile-regression estimates, not an interval) | in-class active learning | whether the tutor was available during the post-test is not stated |
| Tutor CoPilot | [Wang et al. (2024)](https://doi.org/10.26300/81nh-8262) | mastery in session | 4.0 pp | 1.1 to 6.9 (approximated from the reported standard error) | human tutors without the AI aid | working paper |
| LearnLM, supervised | [LearnLM Team and Eedi (2025)](https://arxiv.org/abs/2512.23633) | mastery in the next unit | 5.5 pp | -1.4 to 12.4 (credible interval) | human tutors | preprint |

CSV: [`data/results/trials.csv`](../data/results/trials.csv)

## Estimates and judgments against outside tests

Figure 6B. Correlations describe differences across learners; they do not show that one learner's estimate is right.

| Estimate | Study | Outside measure | Correlation | Sample | Where reported | Note |
|---|---|---|---|---|---|---|
| multidimensional adaptive test (general trait score) | [Sahin and Gelbal (2020)](https://doi.org/10.21449/ijate.707199) | paper-and-pencil proficiency exam taken one month earlier | .77 | 32 students | Section 3.2 |  |
| adaptive formative assessment (estimated ability) | [Choi and McClenen (2020)](https://doi.org/10.3390/app10228196) | midterm exam sum score | .81 to .83 | 120 students | Section 4.3.2, Table 4 | two stopping rules; sample size from Section 3.4; Figure 6 shows about 0.8 |
| adaptive formative assessment (estimated ability) | [Choi and McClenen (2020)](https://doi.org/10.3390/app10228196) | final exam sum score | .67 to .69 | 120 students | Section 4.3.2, Table 4 | two stopping rules; sample size from Section 3.4; Figure 6 shows about 0.7 |
| teachers' judgments of achievement | [Südkamp, Kaiser, and Möller (2012)](https://doi.org/10.1037/a0027627) | standardized achievement test | .63 | 75 studies | Abstract | meta-analysis |

CSV: [`data/results/outside-tests.csv`](../data/results/outside-tests.csv)

## What tutoring responses convey, and agreement on diagnoses

Figure 6C. Naming a mistake is what a response shows; it is not a measure of what the tutor knows about the learner. κ is agreement corrected for chance.

| Who | Study | Measure | Value | Sample | Where reported | Note |
|---|---|---|---|---|---|---|
| GPT-4 | [Maurya et al. (2025)](https://doi.org/10.18653/v1/2025.naacl-long.57) | responses that identify the learner's mistake | 94.27% | 192 dialogues | Table 3 | drawn with the next row as "two LLMs" |
| Llama-3.1-405B | [Maurya et al. (2025)](https://doi.org/10.18653/v1/2025.naacl-long.57) | responses that identify the learner's mistake | 94.27% | 192 dialogues | Table 3 | drawn with the previous row as "two LLMs" |
| expert tutors | [Maurya et al. (2025)](https://doi.org/10.18653/v1/2025.naacl-long.57) | responses that identify the learner's mistake | 76.04% | 192 dialogues | Table 3 | responses written by expert tutors |
| novice tutors | [Maurya et al. (2025)](https://doi.org/10.18653/v1/2025.naacl-long.57) | responses that identify the learner's mistake | 43.33% | 60 dialogues | Table 3 | only the 60 dialogues from the Bridge dataset |
| LLMs with human coders | [Cohn et al. (2026)](https://arxiv.org/abs/2610.08703) | agreement on five failure modes in tutoring dialogue | κ .524 to .597 | 100 items | Abstract | preprint; range over three LLMs |
| LLMs with one another | [Cohn et al. (2026)](https://arxiv.org/abs/2610.08703) | agreement on five failure modes in tutoring dialogue | κ .755 to .781 | 100 items | Abstract | preprint; range over three pairs of LLMs |

CSV: [`data/results/tutoring-responses.csv`](../data/results/tutoring-responses.csv)

## One algebra tutor, three models

A case the survey introduces in Section 1: [Rollinson and Brunskill 2015](https://educationaldatamining.org/EDM2015/proceedings/full179-186.pdf) fitted three models to the same logs. They forecast about equally well, yet the same stopping rule would skip practice on very different numbers of skills.

| Model | Forecast error (RMSE) | Skills given no practice, of about 500 |
|---|---|---|
| BKT | .358 | 31 |
| PFA | .367 | 130 |
| AFM | .370 | 295 |

CSV: [`data/results/algebra-tutor.csv`](../data/results/algebra-tutor.csv)
