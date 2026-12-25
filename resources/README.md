# Datasets, benchmarks, and tools

The 71 datasets, benchmarks, and tools used or discussed in the survey, in 16 groups and three tables (R1–R3). Each group notes what comparison the resources make possible and what they leave open; for each resource, what it records, what it can be used for, and its limits, checked against the official page on the date given. The core releases with their scale and what they record about the system's actions are among the [repository tables](../tables/README.md). Machine-readable: [`data/resource-groups.csv`](../data/resource-groups.csv) and [`data/resources.csv`](../data/resources.csv).

- [R1. Learner records, dialogue corpora, and measurement and cognitive-modeling software (30)](#r1-learner-records-dialogue-corpora-and-measurement-and-cognitive-modeling-software-30)
- [R2. Tutoring-response benchmarks, adaptive-testing and tutoring software, causal and policy estimators, and agent environments (16)](#r2-tutoring-response-benchmarks-adaptive-testing-and-tutoring-software-causal-and-policy-estimators-and-agent-environments-16)
- [R3. Step-level labels, problem sets, learner-model toolkits, data repositories, and Bayesian and experiment software (25)](#r3-step-level-labels-problem-sets-learner-model-toolkits-data-repositories-and-bayesian-and-experiment-software-25)

## R1. Learner records, dialogue corpora, and measurement and cognitive-modeling software (30)

### Response histories

**Comparison possible.** Compare predictions while retaining item, skill, order, and assistance fields where released.

**What they leave open.** A response fits several explanations. Only if help, the distractor chosen, and task structure are kept can some of them be separated.

| Resource | What it records | Use it to | Limits | Checked |
|---|---|---|---|---|
| [ASSISTments 2009–10 (skill-builder)](https://sites.google.com/site/assistmentsdata/home/2009-2010-assistment-data/skill-builder-data-2009-2010) | Skill-builder response logs; skill tags, attempts, timing and tutor mode. | Compare response prediction while retaining help and task context. | Use the named release. Its correctness field can encode an error or a help request; it is not a direct mastery label. | 2026-09-09 |
| [EdNet](https://github.com/riiid/ednet) | KT1 response sequences; KT2–KT4 progressively richer action logs. | Compare final responses with intermediate actions and learning-history context. | Select the log level and preserve question bundles. Timestamps are shifted; actions alone do not identify a cognitive state. | 2026-09-09 |
| [Foundational ASSIST](https://huggingface.co/datasets/ASSISTments/FoundationalASSIST) | Linked interaction, problem and skill files; answer text, hints and answer-reveal records. | Study response meaning alongside the assistance accompanying performance. | Gated access with eligibility and noncommercial-use conditions. Pin the release; a visible answer is not unassisted competence. | 2026-09-09 |
| [Junyi](https://pslcdatashop.web.cmu.edu/Project?id=244) | Math practice logs; full files and a separate partial sample. | Compare practice histories and task mappings. | DataShop account/terms apply; do not mix the partial sample with the full release. | 2026-09-09 |
| [Eedi NeurIPS 2020](https://www.eedischool.com/projects/neurips-education-challenge) | Multiple-choice responses and challenge materials. | Separate correctness, chosen distractor and question-selection tasks. | Download route stated by Eedi; choosing a distractor does not uniquely identify a misconception. | 2026-09-09 |
| [XES3G5M](https://github.com/ai4ed/XES3G5M) | Math responses, question content and hierarchical concept metadata. | Compare response-only and content-informed state models. | Preserve question-level splits when expanding multi-concept items; repeated rows are not new attempts. | 2026-09-09 |
| [KDD Cup 2010](https://pslcdatashop.web.cmu.edu/KDDCup/downloads.jsp) | Algebra and bridge-to-algebra tutor logs with challenge splits. | Benchmark step-response prediction under a named release. | Login required. Keep development/challenge sets distinct; prediction targets do not independently validate mastery. | 2026-09-09 |
| [OLI Statics](https://pslcdatashop.web.cmu.edu/DatasetInfo?datasetId=507) | Engineering statics tutoring transactions in DataShop. | Examine step-level performance within course tasks. | Account and dataset terms apply; inspect the chosen knowledge-component model before interpretation. | 2026-09-09 |

### Activity and task context

**Comparison possible.** Relate assessment or judged outputs to course activity, content or submitted artifacts.

**What they leave open.** The unit of evidence becomes a stretch of activity or a piece of work rather than one response. Extra context helps a diagnosis only when it is used to test other explanations; CodeNet is an adjacent programming resource, not student data.

| Resource | What it records | Use it to | Limits | Checked |
|---|---|---|---|---|
| [OULAD](https://archive.ics.uci.edu/dataset/349/open+university+learning+analytics+dataset) | Linked course, assessment, registration and virtual-learning-environment tables. | Align observed activity with assessment and course context. | Author-deposited UCI release, CC BY 4.0; missing observations and course selection constrain interpretation. | 2026-09-09 |
| [MOOCCubeX](https://github.com/THU-KEG/MOOCCubeX) | Course, video, exercise, concept and learner-behavior records. | Relate activity to content and prerequisite context. | Check file-specific availability and terms; concept links are not validated individual knowledge. | 2026-09-09 |
| [Project CodeNet](https://github.com/IBM/Project_CodeNet) | Programming submissions, problem descriptions and judge-status metadata. | Compare final correctness with submitted program structure. | AI-for-code resource; submitters are not necessarily students and judge status is not cognitive diagnosis. | 2026-09-09 |

### Dialogue as evidence

**Comparison possible.** Compare utterances, stated reasons and instructional moves within an interaction.

**What they leave open.** Real dialogue, role-play, and model simulation answer different questions. An automatically assigned state label is itself another layer of inference and cannot be used to validate itself.

| Resource | What it records | Use it to | Limits | Checked |
|---|---|---|---|---|
| [MathDial](https://github.com/eth-nlped/mathdial) | Human-teacher dialogues with an LLM acting as the student; confusion and move annotations. | Compare scaffolding moves conditional on a presented error. | The student is simulated; dialogue success is not observed human learning. | 2026-09-09 |
| [CIMA](https://github.com/kstats/CIMA) | Crowdworker role-play dialogues with tutor and student action labels. | Compare response strategies for a shared dialogue context. | Role-play collection; fewer turns cannot alone establish durable learning. | 2026-09-09 |
| [TalkMoves](https://github.com/SumnerLab/TalkMoves) | Mathematics lesson transcripts labeled for teacher and student discourse moves. | Study how instructional moves shape observable participation. | Noncommercial share-alike terms; discourse labels are not individual mastery labels. | 2026-09-09 |
| [DeliData](https://delibot.xyz/delidata/) | Group problem-solving dialogues and deliberation annotations. | Trace challenges, reasons and changes during collective reasoning. | Cognitive-task resource; group agreement does not identify each participant's belief or its correctness. | 2026-09-09 |
| [CoMTA annotation release](https://github.com/umass-ml4ed/dialogue-kt) | CoMTA dialogue release with per-turn knowledge-component/correctness annotations and KT code. | Connect dialogue evidence to successive state estimates. | Derived release retains original licensing; automatic labels require an independent reference for diagnostic validation. | 2026-09-09 |
| [BEA 2023 (TSCC excerpts)](https://sig-edu.org/sharedtask/2023) | Teacher-response generation task built from short TSCC dialogue passages. | Compare responses to authentic language-teaching contexts. | Registration and terms required for data; excerpts do not preserve complete longitudinal histories. | 2026-09-09 |

### Measurement structure

**Comparison possible.** Vary dimensionality, item-response assumptions, and attribute structures on a defined item bank.

**What they leave open.** A state gets its meaning from the measurement assumptions. A comparison of fit says something only when construct meaning, item mapping, and consistency across populations are checked as well.

| Resource | What it records | Use it to | Limits | Checked |
|---|---|---|---|---|
| [py-irt](https://github.com/nd-ball/py-irt) | Python implementations of IRT fitting with variational inference. | Compare item difficulty and subject-ability estimates. | Specify priors and approximation; a fitted scale is not a psychological mechanism. | 2026-09-09 |
| [mirt](https://philchalmers.github.io/mirt/) | R tools for unidimensional/multidimensional IRT and group comparisons. | Test dimensional structure and item functioning. | Model fit and invariance must be checked for the population and item bank. | 2026-09-09 |
| [GDINA](https://wenchao-ma.github.io/GDINA/) | R implementation of the generalized DINA framework and model diagnostics. | Compare attribute structures and diagnostic-model restrictions. | Attribute interpretations and the item–attribute matrix require substantive justification. | 2026-09-09 |
| [CDM](https://cran.r-project.org/web/packages/CDM/index.html) | R cognitive-diagnosis and latent-class models for item responses. | Compare discrete state structures and response assumptions. | The available model menu does not determine which state taxonomy is valid. | 2026-09-09 |
| [TAM](https://cran.r-project.org/web/packages/TAM/index.html) | R item-response estimation, latent regression and plausible-value tools. | Model response scales and population-level uncertainty. | Population estimates and plausible values should not be read as precise individual diagnoses. | 2026-09-09 |

### Generative cognitive accounts

**Comparison possible.** Generate choices or response times from competing explanations and test parameter/model recovery.

**What they leave open.** Recovering the parameters shows only what a design can separate under its generator, not what people's behavior supports. The packages fit the accounts a user states; they do not supply conditions under which competing explanations predict differently.

| Resource | What it records | Use it to | Limits | Checked |
|---|---|---|---|---|
| [HDDM](https://github.com/hddm-devs/hddm) | Hierarchical Bayesian drift-diffusion and related choice/response-time models. | Compare process parameters beyond accuracy alone. | Check recovery and response-time preprocessing; legacy dependencies require a pinned environment. | 2026-09-09 |
| [PyDDM](https://github.com/mwshinn/PyDDM) | Simulation and fitting for generalized drift-diffusion models. | Test alternative accumulation and decision-boundary assumptions. | Different parameter combinations may fit similarly; validate against discriminating task conditions. | 2026-09-09 |
| [HSSM](https://github.com/lnccbrown/HSSM) | Hierarchical sequential-sampling models for choices and response times. | Estimate trial-level effects and compare process accounts. | Inspect priors, likelihood approximation and posterior diagnostics before interpreting parameters. | 2026-09-09 |
| [ACT-R](http://act-r.psy.cmu.edu/) | Cognitive architecture, software, tutorials and contributed models. | Make memory and action-selection hypotheses executable. | A model instantiates assumptions; matching behavior does not uniquely confirm the architecture. | 2026-09-09 |
| [pyactr](https://github.com/jakdot/pyactr) | Python implementation of symbolic and subsymbolic ACT-R processes. | Prototype process models linked to task observations. | Check implementation coverage and timing assumptions against the model being tested. | 2026-09-09 |
| [Ten Simple Rules code](https://github.com/AnneCollins/TenSimpleRulesModeling) | MATLAB examples for simulation, fitting, parameter recovery, model confusion and fit validation. | Test whether a design can recover competing cognitive accounts before interpreting fitted parameters. | Adapt examples to the proposed task and parameter range; recovery under simulation is not behavioral validation. | 2026-09-09 |
| [BayesFlow](https://github.com/bayesflow-org/bayesflow) | Neural Bayesian inference and simulator-based workflows. | Estimate process parameters when repeated simulation is feasible. | Validate simulation coverage and calibration; inference quality does not validate the simulator. | 2026-09-09 |
| [sbi](https://github.com/sbi-dev/sbi) | Simulation-based Bayesian parameter-inference library. | Compare posterior uncertainty under competing generators. | Check posterior calibration and simulator misspecification; results are conditional on the generator. | 2026-09-09 |

## R2. Tutoring-response benchmarks, adaptive-testing and tutoring software, causal and policy estimators, and agent environments (16)

### Tutor-response quality

**Comparison possible.** Evaluate error identification, guidance and other stated response-quality dimensions.

**What they leave open.** Quality labels can catch poor feedback. They record no learner outcome, and no baseline with the same help options against which a benefit could be credited to state information.

| Resource | What it records | Use it to | Limits | Checked |
|---|---|---|---|---|
| [MathTutorBench](https://github.com/eth-lre/mathtutorbench) | Math tutoring tasks, teacher-grounded references and evaluation code. | Separate subject expertise, student-solution assessment and response generation. | Specify the task and evaluator. A tutor score or reward-model preference does not establish learning gains. | 2026-09-09 |
| [BEA 2025 shared task](https://sig-edu.org/sharedtask/2025) | Tutor-response annotations for mistake identification, location, guidance and actionability; a tutor-identity track. | Compare evaluators against explicit annotation dimensions. | Keep tracks and label definitions separate. Agreement with annotations is not an observed instructional effect. | 2026-09-09 |

### State-dependent action

**Comparison possible.** Implement alternative item-selection or support rules under a common task setup.

**What they leave open.** The packages leave to the user which state information a rule reads and with what action options and evidence budget. Precise measurement in simulation and better teaching are two different outcomes.

| Resource | What it records | Use it to | Limits | Checked |
|---|---|---|---|---|
| [catsim (Python)](https://douglasrizzo.com.br/catsim/) | Modules for test initialization, item selection, ability estimation and stopping. | Compare adaptive-assessment policies under a specified item-response simulator. | Supply an item bank and generating assumptions. Simulated precision does not establish validity for real learners. | 2026-09-09 |
| [catR](https://cran.r-project.org/web/packages/catR/index.html) | R adaptive-testing routines for selection, estimation and stopping. | Compare information acquisition, exposure and content constraints. | Simulation requires calibrated items and generating assumptions; precision alone does not establish construct validity. | 2026-09-09 |
| [mirtCAT](https://philchalmers.github.io/mirtCAT/) | Shiny-based interfaces for adaptive and nonadaptive tests. | Implement assessment policies with multidimensional IRT. | Specify item calibration and administration conditions; interface availability is not validation. | 2026-09-09 |
| [CTAT](https://github.com/CMUCTAT/CTAT) | Tutor-authoring software and examples. | Implement task steps, feedback and alternative instructional paths. | Free for academic/research use as stated; authoring a path does not establish its diagnostic benefit. | 2026-09-09 |
| [OATutor](https://github.com/CAHLR/OATutor) | Adaptive tutor with BKT-based mastery estimation and optional logging. | Implement a state-to-support rule and preserve interaction records. | Deployment/logging require configuration; the bundled estimator is not an independently validated state reference. | 2026-09-09 |

### Effect attribution

**Comparison possible.** Specify causal assumptions and estimate average or heterogeneous support effects.

**What they leave open.** An effect of help is not an effect of diagnosis. The packages estimate effects under the assumptions a user states; they do not record which information differed between intervention and baseline, and cannot supply missing identification assumptions.

| Resource | What it records | Use it to | Limits | Checked |
|---|---|---|---|---|
| [DoWhy](https://github.com/py-why/dowhy) | Causal modeling, identification, estimation and refutation workflows. | State and probe assumptions behind support-effect attribution. | Passing refutation tests cannot establish absence of unmeasured confounding. | 2026-09-09 |
| [EconML](https://github.com/py-why/EconML) | Machine-learning estimators of heterogeneous treatment effects. | Test whether support effects vary with observed learner information. | Identification assumptions and treatment overlap remain necessary; heterogeneity is not diagnostic validity. | 2026-09-09 |

### Policy evaluation from logs

**Comparison possible.** Compare candidate policies using recorded actions, outcomes and logging information.

**What they leave open.** The outcome of an action not taken was never observed. Evaluation depends on action coverage and the estimator's assumptions; when feedback comes round after round, these conditions become part of the conclusion.

| Resource | What it records | Use it to | Limits | Checked |
|---|---|---|---|---|
| [Open Bandit Pipeline](https://github.com/st-tech/zr-obp) | Contextual-bandit evaluation/learning tools and access to logged bandit data. | Compare policies using logged actions and propensities. | Bundled data concern recommendations; coverage and logging assumptions limit educational transfer. | 2026-09-09 |
| [SCOPE-RL](https://github.com/hakuhodo-technologies/scope-rl) | Offline reinforcement learning, policy evaluation and selection modules. | Compare sequential policies before deployment. | Estimator assumptions and behavior-policy support must hold; simulator results are not classroom effects. | 2026-09-09 |

### Action consequences in controlled environments

**Comparison possible.** Inspect observation–action sequences against executable task outcomes.

**What they leave open.** Execution shows whether an action reached the task goal, not which internal representation caused it. Whether these general AI environments carry over to education needs its own argument.

| Resource | What it records | Use it to | Limits | Checked |
|---|---|---|---|---|
| [AgentBench](https://github.com/THUDM/AgentBench) | Multi-environment agent tasks and execution framework. | Separate action sequences from final task success. | Current function-calling and original releases differ; specify the version and environment costs. | 2026-09-09 |
| [WebArena](https://github.com/web-arena-x/webarena) | Self-hosted web tasks, evaluators and released example trajectories. | Inspect actions against reproducible task outcomes. | Requires site setup; endpoint success does not establish that a proposed internal state was used. | 2026-09-09 |
| [OSWorld](https://github.com/xlang-ai/OSWorld) | Desktop-computer tasks with execution-based evaluation. | Study observation–action histories under changing application state. | Requires a configured virtual environment; original and Verified releases must be distinguished. | 2026-09-09 |
| [ALFWorld](https://github.com/alfworld/alfworld) | Aligned text and embodied household-task environments. | Test transfer between abstract plans and executed actions. | Text-only and embodied installations differ; task success is not evidence about human learning. | 2026-09-09 |
| [MiniGrid](https://github.com/Farama-Foundation/Minigrid) | Configurable discrete grid-world environments using the Gymnasium interface. | Construct controlled observation/action comparisons. | Toy environments; external validity depends on the chosen dynamics and observations. | 2026-09-09 |

## R3. Step-level labels, problem sets, learner-model toolkits, data repositories, and Bayesian and experiment software (25)

### Local error references

**Comparison possible.** Compare step-level verdicts with human, constructed or automatic process labels.

**What they leave open.** Where a label comes from decides what a disagreement means. Finding an error in a generated step is not proof that an earlier interpretation of the learner's state was wrong.

| Resource | What it records | Use it to | Limits | Checked |
|---|---|---|---|---|
| [PRM800K](https://github.com/openai/prm800k) | Step-level correctness labels and labeling instructions for model-generated mathematical solutions. | Develop process supervision and compare step judgments with final-answer correctness. | Model-generated traces, not learner histories. Preserve phase and sampling metadata; step labels do not verify a hidden cognitive mechanism. | 2026-09-09 |
| [ProcessBench](https://github.com/QwenLM/ProcessBench) | Mathematical solution steps, error labels, evaluation code and prompt templates. | Test process-error identification rather than answer checking alone. | Retain the generator, problem split and label convention. Error localization does not diagnose an authentic learner. | 2026-09-09 |
| [PRMBench](https://github.com/ssmisya/PRMBench) | Step-error evaluation data and a process-reward evaluation/annotation toolkit. | Test simplicity, soundness and sensitivity of process judgments. | Pin dataset and evaluator versions; generated error cases do not establish learner-state validity. | 2026-09-09 |
| [Math-Shepherd](https://huggingface.co/datasets/peiyi9979/Math-Shepherd/blob/main/README.md) | Generated mathematical solutions with automatic step labels. | Compare automatic process supervision with manually labeled references. | Labels are synthesized; do not treat them as independent human judgments. | 2026-09-09 |

### Controlled task variation

**Comparison possible.** Test conclusions across worked problems, numerical variants and explicit logical structures.

**What they leave open.** Variants that change only an irrelevant detail show whether a conclusion stays put as well as whether it changes. These task banks hold problems, not learners, and do not follow anyone over time.

| Resource | What it records | Use it to | Limits | Checked |
|---|---|---|---|---|
| [GSM8K](https://github.com/openai/grade-school-math) | Human-written arithmetic word problems with worked solutions. | Compare answer checks with checks of intermediate calculations. | Problem/solution corpus, not student traces; contamination and split choice matter. | 2026-09-09 |
| [MATH](https://github.com/hendrycks/math) | Competition mathematics problems; dataset loaders and evaluation code. | Test reasoning assessment across problem types and difficulty. | Owner repository links an external distribution; expert solutions are not observed learner processes. | 2026-09-09 |
| [GSM-Symbolic](https://github.com/apple/ml-gsm-symbolic) | Question templates and generated numerical variants. | Test whether judgments persist under controlled problem changes. | Released templates and instances do not imply that the full generator is available; not a learning dataset. | 2026-09-09 |
| [FOLIO](https://github.com/Yale-LILY/FOLIO) | Natural-language premises/conclusions with first-order-logic annotations. | Compare natural-language judgments with explicit logical structure. | Pin the corrected release; formal entailment does not verify a human reasoning mechanism. | 2026-09-09 |

### Comparable model updates

**Comparison possible.** Compare state estimates or models under a shared evaluation pipeline.

**What they leave open.** Better predictions after an update do not necessarily mean that an earlier diagnosis was corrected. The toolkits report the fitted model's estimates; they do not keep an earlier estimate beside the revised one, with the time each refers to and the input each read.

| Resource | What it records | Use it to | Limits | Checked |
|---|---|---|---|---|
| [pyBKT](https://github.com/CAHLR/pyBKT) | Python implementation of Bayesian knowledge tracing and variants. | Fit explicit transition and response parameters as interpretable baselines. | Check parameter/model recovery and task assumptions; fitted mastery remains a model estimate. | 2026-09-09 |
| [pyKT](https://github.com/pykt-team/pykt-toolkit) | PyTorch knowledge-tracing models, preprocessing routines and prediction protocols. | Compare predictors under a common data-processing and evaluation setup. | Pin preprocessing, split and prediction scenario. A common toolkit does not make latent meanings equivalent. | 2026-09-09 |
| [EduCDM](https://github.com/bigdata-ustc/EduCDM) | Classical and neural cognitive-diagnosis implementations, including IRT, DINA and NCDM. | Vary state structure and task–skill assumptions while comparing models. | Specify the item–skill matrix where required. Supplied implementations do not validate that matrix or its constructs. | 2026-09-09 |
| [EduStudio](https://github.com/HFUT-LEC/EduStudio) | Common workflows for cognitive diagnosis and knowledge tracing. | Compare model families with shared preprocessing and evaluation. | Templates control implementation variation, not equivalence of latent constructs. | 2026-09-09 |

### Evidence provenance

**Comparison possible.** Locate datasets, reproduce preprocessing and retain speaker or event structure.

**What they leave open.** A reusable record keeps how observations were produced and transformed. Repository entries and derived releases may overlap and do not count as independent replications.

| Resource | What it records | Use it to | Limits | Checked |
|---|---|---|---|---|
| [DataShop](https://www.cmu.edu/datalab/tools/datashop.html) | Repository and analysis service for student–software transactions; study-specific supplementary files. | Locate step-level histories, task–skill mappings and, where available, external measures. | A collection, not one dataset. Account and dataset permissions vary; inspect each study and mapping separately. | 2026-09-09 |
| [EduData](https://github.com/bigdata-ustc/EduData) | Dataset download and preprocessing interfaces for educational research. | Reproduce transformations across named source datasets. | A distribution/preprocessing tool, not another independent dataset; source licenses still apply. | 2026-09-09 |
| [ConvoKit](https://github.com/CornellNLP/ConvoKit) | Conversation representations, feature extraction and analysis tools. | Preserve speaker/turn structure when analyzing interaction evidence. | Feature scores need task-specific validation; bundled corpora have separate terms. | 2026-09-09 |

### Uncertainty about the updated account

**Comparison possible.** Fit explicit state/observation models and examine posterior and predictive diagnostics.

**What they leave open.** Uncertainty is a ground for leaving an estimate open or qualifying it. Convergence and predictive fit concern the statistical account only; they cannot tell whether the learner changed or the old interpretation was wrong.

| Resource | What it records | Use it to | Limits | Checked |
|---|---|---|---|---|
| [Stan](https://mc-stan.org/) | Probabilistic programming language and Bayesian inference interfaces. | Specify hierarchical or dynamic state models explicitly. | Convergence diagnostics do not establish identifiability or construct validity. | 2026-09-09 |
| [PyMC](https://github.com/pymc-devs/pymc) | Python Bayesian modeling with sampling and variational inference. | Fit competing observation and state-transition assumptions. | Check posterior prediction and sensitivity; flexible modeling does not supply independent evidence. | 2026-09-09 |
| [ArviZ](https://github.com/arviz-devs/arviz) | Posterior analysis, model comparison and diagnostic tools. | Check uncertainty, predictive fit and sampling behavior. | Diagnostic checks concern the fitted statistical model, not the truth of its psychological interpretation. | 2026-09-09 |

### New discriminating observations

**Comparison possible.** Implement controlled follow-up tasks, collect responses and preserve planned comparisons.

**What they leave open.** The software runs follow-up tasks that a study designs; it does not itself aim them at an estimate, separate present ability from an earlier error, or record the help given in between.

| Resource | What it records | Use it to | Limits | Checked |
|---|---|---|---|---|
| [PsychoPy](https://github.com/psychopy/psychopy) | Behavioral-experiment library and linked graphical experiment builders. | Collect choice, timing and controlled stimulus evidence. | Validate the actual device and task timing; software precision is not measurement validity. | 2026-09-09 |
| [jsPsych](https://github.com/jspsych/jsPsych) | Browser experiment framework with stimulus and response plugins. | Collect repeated trials under explicit task/help conditions. | Browser/device variation and participant attrition require measurement checks. | 2026-09-09 |
| [lab.js](https://lab.js.org/) | Visual browser-study builder with templates and extensible components. | Construct counterbalanced comparisons and record responses. | Pilot the deployed study; templates do not establish reliability of individual differences. | 2026-09-09 |
| [OpenSesame](https://osdoc.cogsci.nl/) | Experiment builder with response logging and device/eye-tracking integrations. | Align task events with behavioral or sensor observations. | Check backend, device compatibility and synchronization; sensor records are not independent state truth. | 2026-09-09 |
| [Dallinger](https://github.com/Dallinger/Dallinger) | Laboratory-automation framework with separately distributed experiment examples. | Implement repeated or interactive behavioral studies. | Hosting and recruitment need configuration; automation does not supply a validated experimental design. | 2026-09-09 |
| [JATOS](https://www.jatos.org/) | Self-hosted service for running browser studies and collecting results. | Deploy jsPsych, lab.js or other web experiments consistently. | A delivery/data-collection service, not a task generator or measurement validation tool. | 2026-09-09 |
| [OSF](https://www.cos.io/products/osf) | Research registrations and linked records of materials, code and outputs. | Preserve planned comparisons and document later changes. | A research-record platform, not a dataset or evidence that a registered analysis was executed. | 2026-09-09 |
