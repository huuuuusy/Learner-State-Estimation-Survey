# Tables

The tables of the survey in readable form, with citations linked; machine-readable versions in [`data/tables/`](../data/tables/). Tables without a number are kept in this repository only. The datasets, benchmarks, and tools are in [`resources/`](../resources/README.md), and the works read in [`papers/`](../papers/README.md).

- [Table 1. Existing surveys](#table-1-existing-surveys)
- [Table 2. Six tasks](#table-2-six-tasks)
- [Table 3. Learning research findings](#table-3-learning-research-findings)
- [Table 4. Traditions](#table-4-traditions)
- [Table 5. What examining an estimate needs](#table-5-what-examining-an-estimate-needs)
- [Core releases](#core-releases) (this repository only)
- [Background reviews](#background-reviews) (this repository only)
- [Representative systems](#representative-systems) (this repository only)
- [Selected comparisons](#selected-comparisons) (this repository only)
- [Further comparisons](#further-comparisons) (this repository only)
- [Examples of each check](#examples-of-each-check) (this repository only)

## Table 1. Existing surveys

**The closest existing surveys cover individual tasks or broader aspects of learner modeling; none compares the six tasks on both the triangle's elements and evaluation.** Cells pool the surveys in a row; the last row says what this survey adds.

| Surveys | Cognition: what is estimated | Observation: from what evidence | Interpretation: by what inference | Evaluation: how it is checked |
|---|---|---|---|---|
| **Knowledge tracing**<br>[Abdelrahman, Wang and Nunes 2023](https://doi.org/10.1145/3569576); [Shen et al. 2024](https://doi.org/10.1109/TLT.2024.3383325); [Liu et al. 2025b](https://doi.org/10.1109/TKDE.2025.3552759) | Knowledge that changes over time | Practice datasets; hinted interactions removed in [Abdelrahman, Wang and Nunes 2023](https://doi.org/10.1145/3569576) | Models by architecture | Reported AUC (Section 6.1.1) in [Abdelrahman, Wang and Nunes 2023](https://doi.org/10.1145/3569576), with literature to 2021; re-evaluation under one protocol in [Liu et al. 2025b](https://doi.org/10.1109/TKDE.2025.3552759); no performance compared in [Shen et al. 2024](https://doi.org/10.1109/TLT.2024.3383325) |
| **Testing and diagnosis**<br>[Zhuang et al. 2026](https://doi.org/10.1109/TPAMI.2026.3672850); [Wang et al. 2024a](https://arxiv.org/abs/2407.05458) | Ability, assumed fixed during the test; skill mastery | Item banks and selection algorithms | Measurement models | Simulated ability, model fit, or held-out responses |
| **LLMs and tutoring**<br>[Cho, AlMamlook and Gharaibeh 2024](https://arxiv.org/abs/2412.09248); [Adak et al. 2026](https://arxiv.org/abs/2610.15692) (both preprints) | Knowledge state, or the tutor's estimate of it | Practice data and tutoring dialogue | Three uses of language models in knowledge tracing; learner-state inference in tutors | Evidence along the stages of the LLM tutoring loop |
| **Process and multimodal**<br>[Mu, Cui and Huang 2020](https://doi.org/10.3390/s20236856); [Giannakos and Cukurova 2023](https://doi.org/10.1111/bjet.13320) | Indicators such as engagement and cognitive load, linked to learning theories | Types of data, from logs to physiological signals | Fusion of data types | Labels from people, self-report, or machines; modalities checked against one another |
| **Learner models and display**<br>[Böck et al. 2025](https://doi.org/10.1007/s11257-025-09434-4); [Robles Mucho et al. 2026](https://doi.org/10.3389/feduc.2025.1760183) | Components of learner models | Data that fill the model | How models are updated; open learner models by learner agency | Effects on self-regulated learning, not the accuracy of the displayed state, in [Robles Mucho et al. 2026](https://doi.org/10.3389/feduc.2025.1760183) |
| **Evaluation**<br>[Pelánek 2018](https://doi.org/10.1007/s11257-018-9204-y); [Käser and Alexandron 2024](https://doi.org/10.1007/s40593-023-00337-2); [Paramythis, Weibelzahl and Masthoff 2010](https://doi.org/10.1007/s11257-010-9082-4) |  |  |  | Evaluation only: predictive comparisons fragile to splitting and averaging; no validity evidence in almost half of simulator studies; adaptive systems evaluated layer by layer |
| **This survey**<br>all six tasks, compared part by part | Forms of state set against findings on learning; states that change with teaching | Help, teaching, and item selection as conditions of each response | Prespecified and learned models; language-based diagnosis and human judgment | Where each check attaches and what it can support; whether the diagnosis and the displayed estimate are checked, not only the tutoring response or the forecast |

CSV: [`data/tables/table1-existing-surveys.csv`](../data/tables/table1-existing-surveys.csv)

## Table 2. Six tasks

**The six tasks differ in what they estimate, what evidence they use, and how they draw inferences.** Icons and colors follow Figures 2 and 3. Symbols are those of Equation 1. Section numbers in the inference column refer to Section 5; Figure 7 gives the usual checks of each task.

| Research task | State representation zᵤ | Observational evidence oᵤ | Inference methods f | Educational decisions aᵤ and human involvement |
|---|---|---|---|---|
| Cognitive diagnosis (2.1) | Mastered attributes, fixed during a test | Fixed tests with a Q-matrix; sometimes tutor logs | DINA, G-DINA (5.1); NeuralCD, RCD (5.2) | A report; teachers and learners, once reported |
| Knowledge tracing (2.2) | Knowledge of each skill, changing with practice | Tutor logs: items chosen by a tutor, teacher, or learner; help often on offer | BKT, AFM, PFA, FAST (5.1); DKT, attention models, LBKT (5.2) | Whether to continue a skill, the next item; no person in between |
| Process, multimodal (2.3) | A strategy, difficulty, or need for support | Clickstreams, gaze, facial video, step traces | Detectors, classifiers, clustering (5.2) | Help proposed for a teacher or a later system, or delivered by earlier detectors; labels usually from coders |
| Adaptive assessment (2.4) | An ability or attribute profile, fixed during the test | Item banks, simulated examinees, replayed logs | IRT, knowledge spaces (5.1); learned selectors, for items rather than estimates (5.2) | The next item and when to stop; experts set the bank |
| Diagnosis in tutoring dialogue (2.5) | A misconception or impasse, in words | Dialogue with help in view | Prompted or fine-tuned LLMs, some with a note (5.3) | The next problem, an explanation, a hint; no person reviews the diagnosis first |
| Open learner modeling (2.6) | An underlying model's estimate, shown | That model's data; in some systems, learners' input | BKT, constraint-based models (5.1) | What learners and teachers do on reading it; some let learners contest it |

CSV: [`data/tables/table2-six-tasks.csv`](../data/tables/table2-six-tasks.csv)

## Table 3. Learning research findings

**Most of the seven findings have informed learner models, largely outside the standard formulations of BKT, DINA, and DKT.** See Section 3.1.

| Cognitive findings | Computational representations | Empirical findings and open questions |
|---|---|---|
| Knowledge components ([Koedinger, Corbett and Perfetti 2012](https://doi.org/10.1111/j.1551-6709.2012.01245.x)) | Q-matrix and DINA ([Tatsuoka 1983](https://doi.org/10.1111/j.1745-3984.1983.tb00212.x); [Junker and Sijtsma 2001](https://doi.org/10.1177/01466210122032064)); AFM ([Cen, Koedinger and Junker 2006](https://doi.org/10.1007/11774303_17)); BKT ([Corbett and Anderson 1994](https://doi.org/10.1007/bf01099821)); neural cognitive diagnosis ([Wang et al. 2020](https://doi.org/10.1609/aaai.v34i04.6080)); data-driven refinement of knowledge components ([Koedinger et al. 2013](https://doi.org/10.1007/978-3-642-39112-5_43)) | Performance across varied tasks can reveal whether a knowledge component has been defined at an inappropriate level of generality ([Koedinger, Corbett and Perfetti 2012](https://doi.org/10.1111/j.1551-6709.2012.01245.x)). DINA and BKT have no explicit variable representing the breadth of knowledge application. |
| Misconceptions ([Smith, diSessa and Roschelle 1994](https://doi.org/10.1207/s15327809jls0302_1)) | Bug models ([Brown and Burton 1978](https://doi.org/10.1207/s15516709cog0202_4)); rule-space models ([Tatsuoka 1983](https://doi.org/10.1111/j.1745-3984.1983.tb00212.x)); LLM diagnoses from dialogue (preprint) ([Cohn et al. 2026b](https://arxiv.org/abs/2610.08703)); option tracing ([Li et al. 2025](https://doi.org/10.18608/jla.2025.8557)) | Bug models and rule-space models assume consistent application of an incorrect rule and treat errors that do not conform to the rule as slips ([Brown and Burton 1978](https://doi.org/10.1207/s15516709cog0202_4); [Tatsuoka 1983](https://doi.org/10.1111/j.1745-3984.1983.tb00212.x)). LLM diagnoses exhibit greater agreement with one another than with human raters ([Cohn et al. 2026b](https://arxiv.org/abs/2610.08703)). |
| Learning versus performance ([Soderstrom and Bjork 2015](https://doi.org/10.1177/1745691615569000)) | Latent mastery with guessing and slipping ([Corbett and Anderson 1994](https://doi.org/10.1007/bf01099821); [Baker, Corbett and Aleven 2008](https://doi.org/10.1007/978-3-540-69132-7_44)); moment-by-moment learning models ([Baker, Goldstein and Heffernan 2011](https://doi.org/10.3233/JAI-2011-015)); a transfer detector ([Baker, Gowda and Corbett 2011](https://doi.org/10.1007/978-3-642-21869-9_6)) | Guess and slip parameters account for variability in responses but do not establish whether successful performance persists. Models are commonly compared through subsequent response prediction ([Gervet et al. 2020](https://doi.org/10.5281/zenodo.4143614)), while some studies use later tests (Section 6.1.1). |
| Forgetting and spacing ([Cepeda et al. 2006](https://doi.org/10.1037/0033-2909.132.3.354)) | Half-life regression ([Settles and Meeder 2016](https://doi.org/10.18653/v1/p16-1174)); an ACT-R activation model ([Pavlik and Anderson 2005](https://doi.org/10.1207/s15516709cog0000_14)); knowledge tracing with individual forgetting rates ([Chen et al. 2026b](https://doi.org/10.3390/app16136411)) | Both memory models were developed for vocabulary learning ([Settles and Meeder 2016](https://doi.org/10.18653/v1/p16-1174); [Pavlik and Anderson 2005](https://doi.org/10.1207/s15516709cog0000_14)). Standard BKT does not include a forgetting parameter ([Baker, Corbett and Aleven 2008](https://doi.org/10.1007/978-3-540-69132-7_44)). |
| Zone of proximal development, dynamic assessment (Vygotsky 1978; [Lantolf 2009](https://doi.org/10.1017/S0261444808005569); [Grigorenko and Sternberg 1998](https://doi.org/10.1037/0033-2909.124.1.75)) | Actual and mediated scores ([Poehner, Zhang and Lu 2015](https://doi.org/10.1177/0265532214560390)); assistance as evidence ([Feng, Heffernan and Koedinger 2006](https://doi.org/10.1145/1135777.1135825); [Feng, Heffernan and Koedinger 2009](https://doi.org/10.1007/s11257-009-9063-7)); help as an input to knowledge tracing ([Beck et al. 2008](https://doi.org/10.1007/978-3-540-69132-7_42); [González-Brenes, Huang and Brusilovsky 2014](https://educationaldatamining.org/EDM2014/uploads/procs2014/long%20papers/84_EDM-2014-Full.pdf); [Xu et al. 2023](https://doi.org/10.1145/3580305.3599407)) | Models that incorporate help can distinguish its effect on learning from its effect on answering correctly ([Beck et al. 2008](https://doi.org/10.1007/978-3-540-69132-7_42); [González-Brenes, Huang and Brusilovsky 2014](https://educationaldatamining.org/EDM2014/uploads/procs2014/long%20papers/84_EDM-2014-Full.pdf)), but report a single mastery estimate rather than the two scores of dynamic assessment. Determining when to provide or withhold assistance remains an open problem ([Koedinger and Aleven 2007](https://doi.org/10.1007/s10648-007-9049-0)). |
| Metacognition and self-regulation ([Butler and Winne 1995](https://doi.org/10.3102/00346543065003245); [Somyürek, Brusilovsky and Guerra 2020](https://doi.org/10.1186/s41039-020-00137-5)) | Open learner models ([Bull and Kay 2010](https://doi.org/10.1007/978-3-642-14363-2_15); [Costa et al. 2025](https://doi.org/10.1007/978-3-031-98281-1_12)); a model of help-seeking behavior ([Aleven et al. 2006](https://doi.org/10.3233/IRG-2006-16%282%2902)); confidence incorporated into knowledge tracing and examined in simulation ([Yan, Lin and Kinshuk 2024](https://doi.org/10.21432/cjlt28768)) | BKT, DKT, and DINA have no explicit self-assessment variable. Over a semester, absolute monitoring accuracy improved in both groups, whereas relative monitoring accuracy improved only in the open social learner model group ([Somyürek, Brusilovsky and Guerra 2020](https://doi.org/10.1186/s41039-020-00137-5)). Feedback on help-seeking behavior produced no detectable gain in domain learning ([Aleven et al. 2016](https://doi.org/10.1007/s40593-015-0089-1)). |
| Argumentation, divergent thinking ([Osborne, Erduran and Simon 2004](https://doi.org/10.1002/tea.20035); [Organisciak et al. 2023](https://doi.org/10.1016/j.tsc.2023.101356)) | Automated scoring of written argumentation ([Wilson et al. 2024](https://doi.org/10.1002/tea.21864)) and divergent thinking ([Organisciak et al. 2023](https://doi.org/10.1016/j.tsc.2023.101356)); tracing of scientific inquiry, a related skill, with BKT ([Sao Pedro et al. 2013](https://doi.org/10.1007/s11257-011-9101-0)) | Scoring models assess individual responses. The models listed here do not trace the development of argumentation or divergent thinking over time. |

CSV: [`data/tables/table3-learning-research-findings.csv`](../data/tables/table3-learning-research-findings.csv)

## Table 4. Traditions

**Existing traditions address observation selection, knowledge change, and assistance, mostly for actions fixed in advance or recorded.** Squares mark the actions emphasized in this comparison, with the sections that discuss them.

| Tradition | Existing foundations | Relevant actions aᵤ: Pick (7.2.1) | Relevant actions aᵤ: Teach (7.2.2) | Relevant actions aᵤ: Help (7.2.3) | Conditions and open questions once the system acts |
|---|---|---|---|---|---|
| Missing data and off-policy evaluation ([Rubin 1976](https://doi.org/10.1093/biomet/63.3.581); [Uehara, Shi and Kallus 2026](https://doi.org/10.1214/25-STS985)) | Account for observation selection under specified assumptions; evaluate alternative policies using logged interactions | ■ |  |  | Need a correct model, a record of what drove each decision, and coverage of the actions under evaluation |
| Q-matrix validation and identifiability ([de la Torre 2008](https://doi.org/10.1111/j.1745-3984.2008.00069.x); [Chen et al. 2015](https://doi.org/10.1080/01621459.2014.934827); [Xu and Zhang 2016](https://doi.org/10.1007/s11336-015-9471-z)) | Examine whether responses support the Q-matrix and whether it and the item parameters are identified | ■ |  |  | Fit is assessed on collected responses, which an adaptive policy may have chosen |
| Longitudinal diagnostic models ([Madison and Bradshaw 2018a](https://doi.org/10.1007/s11336-018-9638-5); [Madison and Bradshaw 2018b](https://doi.org/10.1111/jedm.12162)) | Model transitions in mastery profiles between measurement occasions and examine intervention effects |  | ■ |  | Occasions are set outside the system; its revisions of its estimates are not examined |
| Forgetting and spacing models ([Settles and Meeder 2016](https://doi.org/10.18653/v1/p16-1174)) | Model memory decay and evaluate predicted recall after a delay, including in large-scale applications |  | ■ |  | Delayed recall separates durable from momentary performance, but is scored as prediction |
| Person-fit statistics ([Meijer and Sijtsma 2001](https://doi.org/10.1177/01466210122031957)) | Identify individual response patterns that depart from model expectations |  | ■ | ■ | Detection depends on test length, and tutoring sequences for each skill are often short |
| Evaluations of tutoring systems ([VanLehn 2011](https://doi.org/10.1080/00461520.2011.611369); [Kulik and Fletcher 2016](https://doi.org/10.3102/0034654315581420)) | Compare learning gains against control conditions, with effects differing between locally developed and standardized tests |  | ■ | ■ | They assess the tutoring and its help, not the estimate behind it |
| Dynamic and assistance-based assessment ([Grigorenko and Sternberg 1998](https://doi.org/10.1037/0033-2909.124.1.75); [Feng, Heffernan and Koedinger 2009](https://doi.org/10.1007/s11257-009-9063-7)) | Infer learning potential from responses to graduated help and treat recorded assistance as evidence |  | ■ | ■ | Reading an assisted response requires a record of the assistance and its conditions |
| Validity arguments and evidence-centered design ([Messick 1995](https://doi.org/10.1037/0003-066X.50.9.741); [Kane 2013](https://doi.org/10.1111/jedm.12000); [Mislevy, Almond and Lukas 2003](https://doi.org/10.1002/j.2333-8504.2003.tb01908.x); [American Educational Research Association, American Psychological Association and National Council on Measurement in Education 2014](https://www.testingstandards.net/open-access-files.html)) | Connect knowledge claims to tasks and evidence and examine competing interpretations | ■ | ■ | ■ | The current estimate can choose the next task ([Almond, Steinberg and Mislevy 2002](https://ejournals.bc.edu/index.php/jtla/article/view/1671)); what unchosen tasks would show is not examined |

CSV: [`data/tables/table4-traditions.csv`](../data/tables/table4-traditions.csv)

## Table 5. What examining an estimate needs

**Examining a learner state estimate calls for a stated knowledge claim, recorded observational conditions, and an inference open to empirical checks.** From Sections 3–7; symbols: Equation 1.

| Part | What to specify or retain | What can be examined | Open questions |
|---|---|---|---|
| Cognition zᵤ | The knowledge content, level of detail, time, and conditions of application, such as success on a new problem, after a delay, or without assistance | Whether transfer, retention, and unassisted performance support the intended claim; whether tasks distinguish competing interpretations | At what level of detail knowledge is stable and across which contexts it can be applied |
| Observation oᵤ | Task selection, responses, attempts, timing, instruction, and assistance; suitable references, neither selected on an estimate of the learner nor used to fit or update the one examined | Under what conditions observations were generated; whether evidence not used by the estimator supports the intended interpretation | How limited observations can distinguish guessing, knowledge, and performance under assistance |
| Interpretation f | The intended meaning of estimates, inferential assumptions, and the use of recorded interaction conditions | Whether models and estimates retain their intended properties | How to state intended meanings for learned representations and written diagnoses |
| Across adaptive interactions (Section 7.3, direction 4) | link each estimate bᵤ to its time, intervening actions aᵤ, and later observations oᵤ₊₁; how to separate changes in knowledge (zᵤ → zᵤ₊₁) from corrections to earlier estimates remains open. |  |  |

CSV: [`data/tables/table5-what-examining-an-estimate-needs.csv`](../data/tables/table5-what-examining-an-estimate-needs.csv)

## Core releases

**Logs mostly support a next-response check and dialogue corpora a label or rating check; few releases record whether teaching came between responses.** Entries follow each release's documentation; the last four columns are the conditions of a response. Items: who chose them (S, the system; T, a teacher, the course, or the release's designers; L, the learner). Taught, help, time: yes recorded ($^a$dates, days, or start times only); – not recorded; n.s. not stated. $^b$No learner logs; $^c$help rated, not logged; $^d$by default; $^e$the teacher assigns a problem set, and the system orders its problems at random and stops after three correct in a row. Scale as reported; the companion repository describes each release.

| Release | Scale | What it records | A check can use | What it cannot show | Items | Taught | Help | Time |
|---|---|---|---|---|---|---|---|---|
| **Response and activity logs** | | | | | | | | |
| ASSISTments 2009–10 | 4,217 students; 346,860 logs | Skill-tagged responses, attempts | next response | Errors include help requests | T, S (note e) | not stated | yes | yes |
| EdNet | 784,309 students; 131M interactions | Full actions; lectures from KT3 | next response | Actions do not identify a state | L, S | yes | not stated | yes |
| Junyi 2015 ([Schmucker et al. 2022](https://doi.org/10.5281/zenodo.6450190)) | 247,606 students; 25.9M responses | Math practice logs | next response | Partial and full releases differ | L, S | – | yes | yes |
| Eedi 2020 | 118,971 students; 15.9M answers | Answers with the chosen distractor | next response, distractor | A distractor is not a unique diagnosis | T | not stated | not stated | yes (note a) |
| XES3G5M | 18,066 students; 5.5M interactions | Responses, item text, concepts | next response | Repeated rows are not new attempts | T | not stated | not stated | yes (note a) |
| KDD Cup 2010 | 3,310 + 6,043 students; 8.9M + 20.0M training steps | Algebra-tutor step logs | next step | Targets do not validate mastery | L, S | not stated | yes | yes |
| OULAD | 32,593 students; 22 module runs | Course activity and assessments | later assessment | Missing activity limits inference | T | yes | – | yes (note a) |
| **Dialogue corpora and tutoring benchmarks** | | | | | | | | |
| MathDial | 2,861 dialogues | Teacher–LLM dialogues, move labels | expert labels | Simulated student; no learning | T | yes | yes | – |
| CIMA | 741 exercises; 5,850 responses | Role-played tutoring, action labels | action labels | Too short to show durable learning | T | – | yes | not stated |
| MathTutorBench | 7 tasks | Tasks with teacher reference answers | scored tutoring responses | A score is not a learning gain | – (note b) | – | – | – |
| BEA 2025 | 491 dialogues; 4,023 responses | Tutoring responses rated on mistake handling | ratings of tutoring responses | Label agreement is not an effect | T | not stated | – (note c) | not stated |
| **Open tutoring platform** | | | | | | | | |
| OATutor |  | BKT tutor with optional logging | none built in | Its estimator is not independent | S (note d) | not stated | yes | yes |

CSV: [`data/tables/table-core-releases.csv`](../data/tables/table-core-releases.csv)

## Background reviews

**Reviews and conceptual or proposal papers cited as background, by topic.** They are not among the works of Table tab:map. Topics were assigned from titles for navigation only. Reviews are secondary sources; conceptual and proposal papers report no executed evaluation.

| Topic | Reviews | Conceptual or proposal |
|---|---|---|
| Knowledge tracing | ([Am, Hidayah and Kusumawardani 2021](https://doi.org/10.25126/jitecs.202162344); [Abdelrahman, Wang and Nunes 2023](https://doi.org/10.1145/3569576); [Cho, AlMamlook and Gharaibeh 2024](https://arxiv.org/abs/2412.09248); [Zanellati et al. 2024](https://doi.org/10.1109/tlt.2023.3348690); [Yang and Liu 2025](https://doi.org/10.18178/ijiet.2025.15.9.2380); [Singh and Gour 2026](https://doi.org/10.33545/2707661x.2026.v7.i1b.183)) | ([Shaka, Carraro and Brown 2023](https://doi.org/10.1145/3633083.3633220); [Tang et al. 2025](https://doi.org/10.1109/FMLDS67896.2025.00031)) |
| Adaptive testing and assessment | ([Stanja et al. 2023](https://doi.org/10.1111/bjet.13288); [Han 2018](https://doi.org/10.3352/jeehp.2018.15.7); [Oladele and Ndlovu 2021](https://doi.org/10.26803/ijlter.20.5.1); [Gardner, O'Leary and Yuan 2021](https://doi.org/10.1111/jcal.12577); [Demir and Gelbal 2025](https://doi.org/10.17556/erziefd.1577880); [Karimli et al. 2025](https://doi.org/10.30564/fls.v7i6.9663); [Deshmukh and Mohan 2026](https://doi.org/10.38124/ijisrt/26aug610); [Zainab and Shaleh 2026](https://doi.org/10.58230/27454312.4026)) | ([Vie et al. 2017](https://doi.org/10.1145/3051457.3054015); [Kudinov and Kudinova 2022](https://doi.org/10.15405/epsbs.2022.12.84); [Ayanwale and Ndlovu 2022](https://doi.org/10.18844/cjes.v17i9.7124); [Tagirova and Zubkova 2023](https://doi.org/10.17586/2226-1494-2023-23-4-757-766); [Sireci et al. 2024](https://doi.org/10.1111/emip.12653); [Ayanwale et al. 2024](https://doi.org/10.24310/ijne.14.2024.20487)) |
| Open learner modeling | ([Hooshyar et al. 2019](https://doi.org/10.1111/bjet.12826); [Kiffer et al. 2021](https://analytrics.org/article/enhancing-learners-autonomy-with-e-portfolios-and-open-learner-models-a-literature-review/); [Robles Mucho et al. 2026](https://doi.org/10.3389/feduc.2025.1760183)) | ([Bull and Kay 2016](https://doi.org/10.1007/s40593-015-0090-8)) |
| Multimodal and process analytics | ([Khor, Tan and Chan 2024](https://doi.org/10.56278/asten.vi.2750)) | ([da Silva Soares, Barreto and Sato 2023](https://doi.org/10.4102/sajce.v13i1.1204)) |
| Language models, tutoring, and simulation | ([Thinakaran and Chuprat 2022](https://doi.org/10.14569/ijacsa.2022.0130778); [Ivanova and Terzieva 2026](https://doi.org/10.3390/info17050433)) | ([Ilagan, Ilagan and Rodrigo 2024](https://doi.org/10.1007/978-981-97-4581-4_6); [Yuan et al. 2026](https://arxiv.org/abs/2601.05473)) |
| Learner modeling and AI in education, general | ([Khenissi et al. 2015](https://doi.org/10.1186/s40561-015-0014-y); [Sani, Bichi and Ayuba 2016](http://web.archive.org/web/20240703050249/http://ijcsn.org/IJCSN-2016/5-5/Artificial-Intelligence-Approaches-in-Student-Modeling-Half-Decade-Review-2010-2015.pdf); [Ramírez Luelmo, El Mawas and Heutte 2021](https://doi.org/10.1007/978-3-030-86439-2_20); [Lessing and Ogbonnaya 2025](https://doi.org/10.33225/pec/25.83.786); [Böck et al. 2025](https://doi.org/10.1007/s11257-025-09434-4)) | – |

CSV: [`data/tables/table-background-reviews.csv`](../data/tables/table-background-reviews.csv)

## Representative systems

**Representative systems of the six tasks.** Entries are condensed from the studies and describe what each evaluated, not what its method could do; the selection is illustrative, not a ranking. Squares give the task colors of the figures.

| Work | State estimated | Evidence read | Checked against |
|---|---|---|---|
| **Cognitive diagnosis** | | | |
| ([Zhang et al. 2023b](https://doi.org/10.1109/icdm58522.2023.00095)) | concept mastery as a mean with a confidence variance | response logs such as ASSISTments and Junyi | held-out responses, for accuracy and for calibration |
| ([Tang and Zhan 2021](https://doi.org/10.1177/23328584211060804)) | DINA attribute mastery | responses to parallel tests, with a Q-matrix | validated instrument and Q-matrix; class-level quasi-experiment with three feedback conditions |
| **Knowledge tracing** | | | |
| ([Rollinson and Brunskill 2015](https://educationaldatamining.org/EDM2015/proceedings/full179-186.pdf)) | BKT, PFA, and AFM estimates of mastery or performance | KDD Cup 2010 algebra-tutor logs | prediction error set against the behavior of stopping policies on model-generated responses |
| ([Gervet et al. 2020](https://doi.org/10.5281/zenodo.4143614)) | knowledge-tracing families | response logs of nine datasets | student-level cross-validated AUC, RMSE, and calibration |
| **Process and multimodal modeling** | | | |
| ([Fratamico et al. 2017](https://doi.org/10.1007/s40593-016-0131-y)) | behavior-derived learner groups | exploratory-environment logs at several granularities | cluster labels and posttests from the same study |
| ([Ding et al. 2023](https://doi.org/10.1145/3544549.3585790)) | an unknown word during reading | gaze and the text being read | learner click labels; held-out users and documents |
| **Adaptive assessment** | | | |
| ([Hsu and Wang 2022](https://doi.org/10.1177/01466216211066610)) | DINA posterior attribute profile | responses of simulated examinees | model-generated true profiles with assigned misclassification costs |
| ([Zhuang et al. 2022](https://doi.org/10.1609/aaai.v36i4.20399)) | proficiency re-estimated after each response, with the selection policy learned by reinforcement learning | replayed response logs; simulated examinees | held-out responses; synthetic proficiency under injected guessing and slipping |
| **Diagnosis in tutoring dialogue** | | | |
| ([Li et al. 2026a](https://doi.org/10.18653/v1/2026.acl-long.1371)) | four-way diagnosis | a long tutoring history | expert-adjudicated labels; rubric scores; a fixed simulated student |
| ([Reddig, Arora and MacLellan 2025](https://doi.org/10.1007/s40593-025-00505-6)) | error diagnosis with a BKT skill estimate | the learner's work in the tutor | reconciled human error labels; human ratings; a simulated learner |
| **Open learner modeling** | | | |
| ([Jones, Bull and Castellano 2018](https://doi.org/10.1007/s12369-017-0430-y)) | skill meters shown to the learner | the learner's actions in a touch-screen geography task | randomized four-condition pretest and posttest |
| ([Somyürek, Brusilovsky and Guerra 2020](https://doi.org/10.1186/s41039-020-00137-5)) | displayed mastery, personal or with class comparison | activity in an online practice system for Java and database courses; for the social version, peers' data too | randomized OLM versus open-social comparison; knowledge-monitoring accuracy before and after |

CSV: [`data/tables/table-representative-systems.csv`](../data/tables/table-representative-systems.csv)

## Selected comparisons

**Selected comparisons.** What was measured, what follows, and its limit. The rows are examples; samples belong to the individual studies. The next repository table gives further comparisons.

| Comparison | What was measured | What follows | Its limit |
|---|---|---|---|
| Prediction to policy ([González-Brenes and Huang 2015](https://educationaldatamining.org/EDM2015/proceedings/full187-194.pdf); [Rollinson and Brunskill 2015](https://educationaldatamining.org/EDM2015/proceedings/full179-186.pdf)) | Alternative skill mappings under AUC and under estimated effort; BKT, PFA, and AFM under one stopping policy | Predictive ranking and policy behavior can diverge | Replayed consequences do not show actual learning |
| Mastery and confidence ([Zhang et al. 2023a](https://doi.org/10.1145/3583780.3614827); [Zhang et al. 2023b](https://doi.org/10.1109/icdm58522.2023.00095)) | A mastery-oriented metric on predictive datasets; response calibration proxies | Prediction, mastery ordering, and calibration need not agree | None directly observes mastery |
| Data collection ([Pelánek, Řihák and Papoušek 2016](https://doi.org/10.1145/2883851.2883868)) | Mastery attrition, random versus adaptive practice, and simulated collection under alternative models | Collection can change parameters and rankings | The size depends on the mechanism |
| Diagnosis to feedback ([Li et al. 2026a](https://doi.org/10.18653/v1/2026.acl-long.1371); [Reddig, Arora and MacLellan 2025](https://doi.org/10.1007/s40593-025-00505-6)) | Human diagnostic labels; feedback ratings and simulated next responses | Diagnostic information can change feedback | Authentic learning is not measured |
| Delivered support ([Kochmar et al. 2022](https://doi.org/10.1007/s40593-021-00267-x); [Katz et al. 2021](https://doi.org/10.1007/s40593-020-00226-y)) | A randomized hint-policy pilot; static versus dynamic classroom learner models | Next-attempt success and shorter completion time are distinct | Neither shows retention |
| Dialogue exposure ([Nye et al. 2018](https://doi.org/10.1186/s40594-018-0109-4)) | Assigned condition, dose, and an external test | A dose association coexists with null assigned-condition gains | Crossover limits attribution |
| Self-regulation support ([Jones, Bull and Castellano 2018](https://doi.org/10.1007/s12369-017-0430-y); [Jones and Castellano 2018](https://doi.org/10.1007/s12369-017-0458-z)) | A short four-group study and a separate four-week comparison | Adaptive scaffolding exceeded the display alone in the short study | The longer one does not support a between-group gain |

CSV: [`data/tables/table-selected-comparisons.csv`](../data/tables/table-selected-comparisons.csv)

## Further comparisons

**Further comparisons: references, consequences, and limits of inference.** Samples for further comparisons and for two rows of the selected comparisons (prediction to policy, data collection). These are selected examples; samples belong to their individual studies and must not be added across rows.

| Comparison | Sample | What it supports and its limits |
|---|---|---|
| Gaze and reading ([Ding et al. 2023](https://doi.org/10.1145/3544549.3585790); [Wagner, Rukzio and Hirzle 2026](https://doi.org/10.1145/3774935.3806155)) | GazeReader: 12 ESL readers; a separate video-learning study: 18 learners; individualized unknown-word clicks versus engagement reports and test answers. | Cross-user/document transfer and outcome associations address different targets; proposed assistance is not an observed effect. |
| Prediction to policy ([González-Brenes and Huang 2015](https://educationaldatamining.org/EDM2015/proceedings/full187-194.pdf); [Rollinson and Brunskill 2015](https://educationaldatamining.org/EDM2015/proceedings/full179-186.pdf)) | Leopard: alternative knowledge-component mappings under AUC versus estimated effort/outcome; policy study: BKT/PFA/AFM; 505 skills reported in the dataset, but subgroup counts sum to 501, leaving the policy denominator unresolved. | Predictive ranking and policy behavior can diverge; replayed or model-generated consequences do not identify actual learning or cognitive truth. |
| Adaptive selection ([Hsu and Wang 2022](https://doi.org/10.1177/01466216211066610); [He-Yueya and Singla 2021](https://eric.ed.gov/?id=ED615585)) | Assigned misclassification costs and generated states versus real-data remaining-response prediction. | Risk-sensitive selection can change priorities; QP-RL does not establish a significant real-data advantage over random. |
| Longitudinal feedback ([Tang and Zhan 2021](https://doi.org/10.1177/23328584211060804); [Yang, Flanagan and Ogata 2022](https://doi.org/10.1016/j.caeai.2022.100104)) | 276 pupils in intact classes; separately, three classes of 37/37/34 in scheduling conditions. | Later performance and practice are more direct consequences, but class/condition confounding and internal state references remain. |
| Use and feasibility ([Silva Gonçalves, Collares and Pêgo 2026](https://doi.org/10.3389/fnbeh.2025.1735237); [Tan et al. 2026](https://doi.org/10.3390/math14071094)) | Surgical assessment: 116 volunteers and 31 nonparticipants; CalcTutor: separate 15-person usability pilot. | Participation association and usability are different outcomes; neither establishes diagnostic causality. CalcTutor was co-authored by three review authors (Section 1.2). |
| Validity of simulated students ([Apartsin, Sason and Aperstein 2026](https://arxiv.org/abs/2605.25601); [Do, Sonkar and Sachan 2026](https://openreview.net/forum?id=t2Q9ciLFrV); [Yuan et al. 2026](https://arxiv.org/abs/2601.05473)) | Specified skill profiles; targeted versus misaligned feedback; conceptual validity conditions. | State control, selective answer change, and human-learning realism are separate validation questions. |
| Adaptive data collection ([Pelánek, Řihák and Papoušek 2016](https://doi.org/10.1145/2883851.2883868)) | Mastery attrition (which shifts fitted parameters and their interpretation), random-versus-adaptive geography practice, and simulated collection driven by alternative models, including ones with erroneous item–skill mappings. | Collection policy can change parameters and rankings; the magnitude is mechanism-specific and does not invalidate every historical dataset. |

CSV: [`data/tables/table-further-comparisons.csv`](../data/tables/table-further-comparisons.csv)

## Examples of each check

**Examples of the usual checks and of direct checks of questions a, b, and c.** The kinds are those of Figure 7; the examples are among the works reviewed or the background cited in Sections 6.1 and 7.1. Under question c the works test models of assistance by prediction, which does not show that the inference accounts for the conditions.

| Kind of check | Examples |
|---|---|
| Next response | ([Gervet et al. 2020](https://doi.org/10.5281/zenodo.4143614); [Zhang et al. 2023a](https://doi.org/10.1145/3583780.3614827); [Zhang et al. 2023b](https://doi.org/10.1109/icdm58522.2023.00095); [Fu et al. 2024](https://doi.org/10.1145/3627673.3679760); [Sun et al. 2022](https://doi.org/10.1109/tcyb.2021.3051028); [Xiao, You and Chen 2025](https://doi.org/10.1109/icme59968.2025.11209278); [Zhang et al. 2026](https://doi.org/10.1109/ACCESS.2026.3710569); [Zhuang et al. 2022](https://doi.org/10.1609/aaai.v36i4.20399); [Vie et al. 2015](https://www.educationaldatamining.org/EDM2015/proceedings/poster618-619.pdf); [Bi et al. 2020](https://doi.org/10.1109/icdm50108.2020.00013); [Feng et al. 2023](https://doi.org/10.1007/978-3-031-36272-9_60); [He-Yueya and Singla 2021](https://eric.ed.gov/?id=ED615585)) |
| Fit | ([Cen, Koedinger and Junker 2006](https://doi.org/10.1007/11774303_17); [Koedinger et al. 2013](https://doi.org/10.1007/978-3-642-39112-5_43); [Lopes and Netto 2026](https://doi.org/10.1109/ACCESS.2026.3683811)) |
| Expert judgment | ([Mangili et al. 2022](https://doi.org/10.23919/softcom55329.2022.9911432); [Kang et al. 2022](https://doi.org/10.1007/s11251-022-09578-5); [Jin et al. 2024](https://doi.org/10.1145/3657604.3664697); [Li et al. 2026a](https://doi.org/10.18653/v1/2026.acl-long.1371); [Reddig, Arora and MacLellan 2025](https://doi.org/10.1007/s40593-025-00505-6); [Yasir et al. 2026](https://doi.org/10.18653/v1/2026.bea-1.56); [Macina et al. 2025](https://doi.org/10.18653/v1/2025.emnlp-main.11)) |
| Simulated truth | ([Sorrel, Nájera and Abad 2021](https://doi.org/10.3390/psych3030028); [Gao, Wang and Gong 2021](https://doi.org/10.16719/j.cnki.1671-6981.20210329); [Sun, Andersson and Xin 2021](https://doi.org/10.1177/01466216211040489); [Sorrel, Abad and Nájera 2021](https://doi.org/10.1177/0146621620977682); [Sorrel et al. 2020](https://doi.org/10.1371/journal.pone.0227196); [Apartsin, Sason and Aperstein 2026](https://arxiv.org/abs/2605.25601); [Zhou et al. 2026a](https://arxiv.org/abs/2606.21832); [Hsu and Wang 2022](https://doi.org/10.1177/01466216211066610); [Aşiret and Ömür Sünbül 2024](https://doi.org/10.21031/epod.1456094); [He-Yueya and Singla 2021](https://eric.ed.gov/?id=ED615585); [Zhuang et al. 2022](https://doi.org/10.1609/aaai.v36i4.20399)) |
| Outside test | ([Corbett and Anderson 1994](https://doi.org/10.1007/bf01099821); [Scruggs, Baker and McLaren 2020](https://library.apsce.net/index.php/ICCE/article/view/3921); [Sahin and Gelbal 2020](https://doi.org/10.21449/ijate.707199); [Choi and McClenen 2020](https://doi.org/10.3390/app10228196)) |
| Rating | ([Wang, Yang and Chen 2025](https://doi.org/10.18653/v1/2025.bea-1.79); [Tophel et al. 2025](https://doi.org/10.1007/s10791-025-09580-8); [Seo et al. 2025](https://doi.org/10.18653/v1/2025.acl-short.45); [Park et al. 2025](https://doi.org/10.18653/v1/2025.bea-1.90)) |
| Instructional outcome | ([Chung et al. 2026](https://arxiv.org/abs/2608.16907); [Kochmar et al. 2022](https://doi.org/10.1007/s40593-021-00267-x); [Nye et al. 2018](https://doi.org/10.1186/s40594-018-0109-4); [Jones, Bull and Castellano 2018](https://doi.org/10.1007/s12369-017-0430-y); [Tang and Zhan 2021](https://doi.org/10.1177/23328584211060804); [Yang, Flanagan and Ogata 2022](https://doi.org/10.1016/j.caeai.2022.100104); [Somyürek, Brusilovsky and Guerra 2020](https://doi.org/10.1186/s41039-020-00137-5); [Schmucker et al. 2024](https://doi.org/10.1007/978-3-031-64302-6_6)) |
| Question a: can the observations tell competing accounts of knowledge apart? | ([de la Torre 2008](https://doi.org/10.1111/j.1745-3984.2008.00069.x); [Chen et al. 2015](https://doi.org/10.1080/01621459.2014.934827); [Xu and Zhang 2016](https://doi.org/10.1007/s11336-015-9471-z); [Li et al. 2024](https://doi.org/10.1145/3589334.3645437); [Beck and Chang 2007](https://doi.org/10.1007/978-3-540-73078-1_17); [Doroudi and Brunskill 2017](https://eric.ed.gov/?id=ED577166); [Cen, Koedinger and Junker 2006](https://doi.org/10.1007/11774303_17); [Cui, Gierl and Chang 2012](https://doi.org/10.1111/j.1745-3984.2011.00158.x)) |
| Question b: do the estimates keep their intended meaning? | ([Rupp and Templin 2008](https://doi.org/10.1177/0013164407301545); [Rollinson and Brunskill 2015](https://educationaldatamining.org/EDM2015/proceedings/full179-186.pdf); [Doroudi and Brunskill 2017](https://eric.ed.gov/?id=ED577166); [Glas 2003](https://eric.ed.gov/?id=ED480898)) |
| Question c: does the inference account for the conditions of observation? | ([Beck et al. 2008](https://doi.org/10.1007/978-3-540-69132-7_42); [Feng, Heffernan and Koedinger 2009](https://doi.org/10.1007/s11257-009-9063-7)) |

CSV: [`data/tables/table-examples-of-each-check.csv`](../data/tables/table-examples-of-each-check.csv)
