# Papers

The 367 works of the survey, each listed once: 217 cited in the article and the rest listed only here. Works cited in the article are under the section that discusses them most specifically: a task's own subsection (Section 2) or the approach of its models (Section 5) first, otherwise the section of the body that cites them most. Works that only this repository lists (works read, background reviews, representative systems, research resources, methodological background) follow under their own headings. ◆ marks the 151 works read. Machine-readable: [`data/references.csv`](../data/references.csv), BibTeX: [`data/references.bib`](../data/references.bib).

| Section | Works |
|---|---|
| [1 Introduction](#1-introduction) | 10 |
| &nbsp;&nbsp;&nbsp;[1.1 Relation to existing surveys](#11-relation-to-existing-surveys) | 4 |
| &nbsp;&nbsp;&nbsp;[1.2 Scope and literature collection](#12-scope-and-literature-collection) | 3 |
| [2 Six Tasks: From Estimation to Educational Decisions](#2-six-tasks-from-estimation-to-educational-decisions) | |
| &nbsp;&nbsp;&nbsp;[2.1 Cognitive diagnosis: estimating skill mastery](#21-cognitive-diagnosis-estimating-skill-mastery) | 7 |
| &nbsp;&nbsp;&nbsp;[2.2 Knowledge tracing: modeling knowledge over time](#22-knowledge-tracing-modeling-knowledge-over-time) | 8 |
| &nbsp;&nbsp;&nbsp;[2.3 Process and multimodal modeling: evidence beyond final answers](#23-process-and-multimodal-modeling-evidence-beyond-final-answers) | 4 |
| &nbsp;&nbsp;&nbsp;[2.4 Adaptive assessment: selecting evidence to refine estimates](#24-adaptive-assessment-selecting-evidence-to-refine-estimates) | 3 |
| &nbsp;&nbsp;&nbsp;[2.5 Diagnosis in tutoring dialogue: expressing and using estimates in language](#25-diagnosis-in-tutoring-dialogue-expressing-and-using-estimates-in-language) | 11 |
| &nbsp;&nbsp;&nbsp;[2.6 Open learner modeling: making estimates open to human inspection](#26-open-learner-modeling-making-estimates-open-to-human-inspection) | 8 |
| [3 Cognition: Defining the Learner State](#3-cognition-defining-the-learner-state) | |
| &nbsp;&nbsp;&nbsp;[3.1 Cognitive foundations of learner state estimation](#31-cognitive-foundations-of-learner-state-estimation) | 27 |
| &nbsp;&nbsp;&nbsp;[3.2 Evidence for learner state estimates](#32-evidence-for-learner-state-estimates) | 7 |
| [4 Observation: How Evidence Is Generated](#4-observation-how-evidence-is-generated) | |
| &nbsp;&nbsp;&nbsp;[4.1 Evidence generation in the tutoring loop](#41-evidence-generation-in-the-tutoring-loop) | 2 |
| &nbsp;&nbsp;&nbsp;[4.2 System actions and conditions of observation](#42-system-actions-and-conditions-of-observation) | 4 |
| &nbsp;&nbsp;&nbsp;[4.3 Evidence from tests, logs, simulations, and dialogue](#43-evidence-from-tests-logs-simulations-and-dialogue) | 10 |
| &nbsp;&nbsp;&nbsp;[4.4 Evidence from deployed educational systems](#44-evidence-from-deployed-educational-systems) | 5 |
| [5 Interpretation: From Evidence to Learner State Estimates](#5-interpretation-from-evidence-to-learner-state-estimates) | |
| &nbsp;&nbsp;&nbsp;[5.1 Prespecified models of learner states and responses](#51-prespecified-models-of-learner-states-and-responses) | 12 |
| &nbsp;&nbsp;&nbsp;[5.2 Data-driven approaches to estimation and selection](#52-data-driven-approaches-to-estimation-and-selection) | 29 |
| &nbsp;&nbsp;&nbsp;[5.3 Language-based diagnosis](#53-language-based-diagnosis) | 4 |
| &nbsp;&nbsp;&nbsp;[5.4 Human judgment and interpretation](#54-human-judgment-and-interpretation) | 5 |
| [6 Evaluation: Evidence for Learner State Estimation](#6-evaluation-evidence-for-learner-state-estimation) | |
| &nbsp;&nbsp;&nbsp;[6.1 Evaluation targets and empirical evidence](#61-evaluation-targets-and-empirical-evidence) | 40 |
| &nbsp;&nbsp;&nbsp;[6.2 Comparing human and AI judgments](#62-comparing-human-and-ai-judgments) | 1 |
| [7 Synthesis: Connecting Evidence and Learner State Claims](#7-synthesis-connecting-evidence-and-learner-state-claims) | |
| &nbsp;&nbsp;&nbsp;[7.2 Learner state estimation in adaptive interactions](#72-learner-state-estimation-in-adaptive-interactions) | 13 |
| [Repository: Background reviews and conceptual papers](#repository-background-reviews-and-conceptual-papers) | 30 |
| [Repository: Methodological background](#repository-methodological-background) | 12 |
| [Repository: Research resources](#repository-research-resources) | 2 |
| [Repository: Works read](#repository-works-read) | 106 |

## 1 Introduction

- **Knowing What Students Know: The Science and Design of Educational Assessment.** National Research Council (2001). *National Academies Press*. [link](https://doi.org/10.17226/10019) · cited in 1
- **Layered Evaluation of Interactive Adaptive Systems: Framework and Formative Methods.** Paramythis, Weibelzahl and Masthoff (2010). *User Modeling and User-Adapted Interaction*. [link](https://doi.org/10.1007/s11257-010-9082-4) · cited in 1
- **The Value Equivalence Principle for Model-Based Reinforcement Learning.** Grimm et al. (2020). *Advances in Neural Information Processing Systems 33*. [link](https://papers.nips.cc/paper_files/paper/2020/hash/3bb585ea00014b0e3ebe4c6dd165a358-Abstract.html) · cited in 1
- **Multimodal Data Fusion in Learning Analytics: A Systematic Review.** Mu, Cui and Huang (2020). *Sensors*. [link](https://doi.org/10.3390/s20236856) · cited in 1
- **Approximate Information State for Approximate Planning and Reinforcement Learning in Partially Observed Systems.** Subramanian et al. (2022). *Journal of Machine Learning Research*. [link](https://jmlr.org/papers/v23/20-1165.html) · cited in 1
- **The Role of Learning Theory in Multimodal Learning Analytics.** Giannakos and Cukurova (2023). *British Journal of Educational Technology*. [link](https://doi.org/10.1111/bjet.13320) · cited in 1
- **A Survey of Models for Cognitive Diagnosis: New Developments and Future Directions.** Wang et al. (2024a). *arXiv:2407.05458*. [link](https://arxiv.org/abs/2407.05458) · cited in 1
- **A Systematic Review of Knowledge Tracing and Large Language Models in Education: Opportunities, Issues, and Future Research.** Cho, AlMamlook and Gharaibeh (2024). *arXiv:2412.09248*. [link](https://arxiv.org/abs/2412.09248) · cited in 1
- **Learner models: design, components, structure, and modelling: A systematic literature review.** Böck et al. (2025). *User Modeling and User-Adapted Interaction*. [link](https://doi.org/10.1007/s11257-025-09434-4) · cited in 1
- **Do LLM Tutors Actually Teach? A Process-Centered Synthesis of the Tutoring Loop.** Adak et al. (2026). *arXiv:2610.15692*. [link](https://arxiv.org/abs/2610.15692) · cited in 1

### 1.1 Relation to existing surveys

- **A Review of Recent Advances in Learner and Skill Modeling in Intelligent Learning Environments.** Desmarais and Baker (2012). *User Modeling and User-Adapted Interaction*. [link](https://doi.org/10.1007/s11257-011-9106-8) · cited in 1.1
- **Student Modeling Approaches: A Literature Review for the Last Decade.** Chrysafiadi and Virvou (2013). *Expert Systems with Applications*. [link](https://doi.org/10.1016/j.eswa.2013.02.007) · cited in 1.1
- **Bayesian Knowledge Tracing, Logistic Models, and Beyond: An Overview of Learner Modeling Techniques.** Pelánek (2017). *User Modeling and User-Adapted Interaction*. [link](https://doi.org/10.1007/s11257-017-9193-2) · cited in 1.1
- **Artificial Intelligence-Enabled Adaptive Learning Platforms: A Review.** Tan et al. (2025b). *Computers and Education: Artificial Intelligence*. [link](https://doi.org/10.1016/j.caeai.2025.100429) · cited in 1.1

### 1.2 Scope and literature collection

- **Fairer but Not Fair Enough: On the Equitability of Knowledge Tracing.** Doroudi and Brunskill (2019). *Proceedings of the 9th International Conference on Learning Analytics and Knowledge*. [link](https://doi.org/10.1145/3303772.3303838) · cited in 1.2
- ◆ **Is Your Model “MADD”? A Novel Metric to Evaluate Algorithmic Fairness for Predictive Student Models.** Verger et al. (2023). *Proceedings of the 16th International Conference on Educational Data Mining*. [link](https://doi.org/10.5281/zenodo.8115786) · cited in 1.2
- **Trustworthy AI in Education: Framework, Cases, and Governance Strategies.** Ma et al. (2025c). *Innovation and Emerging Technologies*. [link](https://doi.org/10.1142/S2737599425500264) · cited in 1.2

## 2 Six Tasks: From Estimation to Educational Decisions

### 2.1 Cognitive diagnosis: estimating skill mastery

- **Diagnostic Models for Procedural Bugs in Basic Mathematical Skills.** Brown and Burton (1978). *Cognitive Science*. [link](https://doi.org/10.1207/s15516709cog0202_4) · cited in 2.1, 3.1
- **Rule Space: An Approach for Dealing with Misconceptions Based on Item Response Theory.** Tatsuoka (1983). *Journal of Educational Measurement*. [link](https://doi.org/10.1111/j.1745-3984.1983.tb00212.x) · cited in 2.1, 3.1, 4.3
- **Cognitive Assessment Models with Few Assumptions, and Connections with Nonparametric Item Response Theory.** Junker and Sijtsma (2001). *Applied Psychological Measurement*. [link](https://doi.org/10.1177/01466210122032064) · cited in 2, 2.1, 3.1, 4.3, 5.1
- **Neural Cognitive Diagnosis for Intelligent Education Systems.** Wang et al. (2020). *Proceedings of the AAAI Conference on Artificial Intelligence*. [link](https://doi.org/10.1609/aaai.v34i04.6080) · cited in 2, 2.1, 3.1, 5.2, 6.1, 7
- ◆ **Does Diagnostic Feedback Promote Learning? Evidence from a Longitudinal Cognitive Diagnostic Assessment.** Tang and Zhan (2021). *AERA Open*. [link](https://doi.org/10.1177/23328584211060804) · cited in 2.1, 4.4, 7.2
- ◆ **ReliCD: A Reliable Cognitive Diagnosis Framework with Confidence Awareness.** Zhang et al. (2023b). *2023 IEEE International Conference on Data Mining*. [link](https://doi.org/10.1109/icdm58522.2023.00095) · cited in 2.1, 5.2, 6.1
- ◆ **LLM-CDM: A Large Language Model Enhanced Cognitive Diagnosis for Intelligent Education.** Chen et al. (2025). *IEEE Access*. [link](https://doi.org/10.1109/access.2025.3549309) · cited in 2.1, 5.2

### 2.2 Knowledge tracing: modeling knowledge over time

- **Knowledge tracing: Modeling the acquisition of procedural knowledge.** Corbett and Anderson (1994). *User Modeling and User-Adapted Interaction*. [link](https://doi.org/10.1007/bf01099821) · cited in 1, 2, 2.2, 2.6, 3.1, 5.1, 6.1
- **Addressing the Testing Challenge with a Web-Based E-Assessment System that Tutors as It Assesses.** Feng, Heffernan and Koedinger (2006). *Proceedings of the 15th International Conference on World Wide Web*. [link](https://doi.org/10.1145/1135777.1135825) · cited in 2.2, 3.1, 4.2
- **Deep Knowledge Tracing.** Piech et al. (2015). *Advances in Neural Information Processing Systems 28*. [link](https://papers.nips.cc/paper_files/paper/2015/hash/bac9162b47c56fc8a4d2a519803d51b3-Abstract.html) · cited in 1.2, 2, 2.2, 5, 5.2
- ◆ **From Predictive Models to Instructional Policies.** Rollinson and Brunskill (2015). *Proceedings of the 8th International Conference on Educational Data Mining*. [link](https://educationaldatamining.org/EDM2015/proceedings/full179-186.pdf) · cited in 1, 2.2, 6.1, 7.1
- **Experimental Analysis of Mastery Learning Criteria.** Pelánek and Řihák (2017). *Proceedings of the 25th Conference on User Modeling, Adaptation and Personalization*. [link](https://doi.org/10.1145/3079628.3079667) · cited in 2.2, 6.1
- **EdNet: A Large-Scale Hierarchical Dataset in Education.** Choi et al. (2020a). *Artificial Intelligence in Education*. [link](https://doi.org/10.1007/978-3-030-52240-7_13) · cited in 2.2, 4.3
- **Context-Aware Attentive Knowledge Tracing.** Ghosh, Heffernan and Lan (2020). *Proceedings of the 26th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining*. [link](https://doi.org/10.1145/3394486.3403282) · cited in 2, 2.2, 5.2
- **Knowledge Tracing: A Survey.** Abdelrahman, Wang and Nunes (2023). *ACM Computing Surveys*. [link](https://doi.org/10.1145/3569576) · cited in 1, 2.2, 5.2

### 2.3 Process and multimodal modeling: evidence beyond final answers

- **Adapting to When Students Game an Intelligent Tutoring System.** Baker et al. (2006). *Intelligent Tutoring Systems (ITS 2006)*. [link](https://doi.org/10.1007/11774303_39) · cited in 2.3
- **Developing a Generalizable Detector of When Students Game the System.** Baker et al. (2008). *User Modeling and User-Adapted Interaction*. [link](https://doi.org/10.1007/s11257-007-9045-6) · cited in 2, 2.3, 5.2
- ◆ **Applying a Framework for Student Modeling in Exploratory Learning Environments: Comparing Data Representation Granularity to Handle Environment Complexity.** Fratamico et al. (2017). *International Journal of Artificial Intelligence in Education*. [link](https://doi.org/10.1007/s40593-016-0131-y) · cited in 2.3, 5.2
- ◆ **GazeReader: Detecting Unknown Word Using Webcam for English as a Second Language (ESL) Learners.** Ding et al. (2023). *Extended Abstracts of the 2023 CHI Conference on Human Factors in Computing Systems*. [link](https://doi.org/10.1145/3544549.3585790) · cited in 2, 2.3, 5.2, 6.1

### 2.4 Adaptive assessment: selecting evidence to refine estimates

- **A Practical Perspective on Knowledge Space Theory: ALEKS and Its Data.** Cosyn et al. (2021). *Journal of Mathematical Psychology*. [link](https://doi.org/10.1016/j.jmp.2021.102512) · cited in 2.4, 5.1, 7.2
- ◆ **Computerized Adaptive Testing Framework Based on Excitation Block and Gumbel-Softmax.** Liu and Wei (2025). *IEEE Access*. [link](https://doi.org/10.1109/access.2024.3524009) · cited in 2.4
- **Survey of Computerized Adaptive Testing: A Machine Learning Perspective.** Zhuang et al. (2026). *IEEE Transactions on Pattern Analysis and Machine Intelligence*. [link](https://doi.org/10.1109/TPAMI.2026.3672850) · cited in 1, 2, 2.4, 5.1

### 2.5 Diagnosis in tutoring dialogue: expressing and using estimates in language

- **AI in CAI: An Artificial-Intelligence Approach to Computer-Assisted Instruction.** Carbonell (1970). *IEEE Transactions on Man-Machine Systems*. [link](https://doi.org/10.1109/TMMS.1970.299942) · cited in 2.5
- ◆ **SKOPE-IT (Shareable Knowledge Objects as Portable Intelligent Tutors): overlaying natural language tutoring on an adaptive learning system for mathematics.** Nye et al. (2018). *International Journal of STEM Education*. [link](https://doi.org/10.1186/s40594-018-0109-4) · cited in 2.5
- ◆ **Automated Data-Driven Generation of Personalized Pedagogical Interventions in Intelligent Tutoring Systems.** Kochmar et al. (2022). *International Journal of Artificial Intelligence in Education*. [link](https://doi.org/10.1007/s40593-021-00267-x) · cited in 2.5, 6.1
- **Tutor CoPilot: A Human-AI Approach for Scaling Real-Time Expertise.** Wang et al. (2024b). [link](https://doi.org/10.26300/81nh-8262) · cited in 2.5, 6.1
- **Findings of the BEA 2025 Shared Task on Pedagogical Ability Assessment of AI-powered Tutors.** Kochmar et al. (2025). *Proceedings of the 20th Workshop on Innovative Use of NLP for Building Educational Applications (BEA 2025)*. [link](https://doi.org/10.18653/v1/2025.bea-1.77) · cited in 2.5, 4.3
- **AI tutoring can safely and effectively support students: An exploratory RCT in UK classrooms.** LearnLM Team and Eedi (2025). *arXiv:2512.23633*. [link](https://arxiv.org/abs/2512.23633) · cited in 2.5, 6.1
- ◆ **Unifying AI Tutor Evaluation: An Evaluation Taxonomy for Pedagogical Ability Assessment of LLM-Powered AI Tutors.** Maurya et al. (2025). *Proceedings of the 2025 Conference of the Nations of the Americas Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers)*. [link](https://doi.org/10.18653/v1/2025.naacl-long.57) · cited in 2.5, 4.3, 6.1, 6.2
- ◆ **Generating In-Context, Personalized Feedback for Intelligent Tutors with Large Language Models.** Reddig, Arora and MacLellan (2025). *International Journal of Artificial Intelligence in Education*. [link](https://doi.org/10.1007/s40593-025-00505-6) · cited in 2.5, 5.3, 6.1, 7.3
- ◆ **Toward a Benchmark for Controllable Simulation of Imperfect Students with Large Language Models.** Apartsin, Sason and Aperstein (2026). *arXiv:2605.25601*. [link](https://arxiv.org/abs/2605.25601) · cited in 2.5, 6.1
- ◆ **LongTutor: Benchmarking Large Language Models for Long-term Personalized Tutoring.** Li et al. (2026a). *Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*. [link](https://doi.org/10.18653/v1/2026.acl-long.1371) · cited in 2, 2.5, 5.3, 5.4, 6.1, 6.2
- ◆ **Planning-Guided Tutoring with Assessment-Driven Memory for Pedagogical LLM Tutors.** Li et al. (2026b). *Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*. [link](https://doi.org/10.18653/v1/2026.acl-long.325) · cited in 2, 2.5, 5.3, 6.1, 7.2

### 2.6 Open learner modeling: making estimates open to human inspection

- **Rankings and Reactivity: How Public Measures Recreate Social Worlds.** Espeland and Sauder (2007). *American Journal of Sociology*. [link](https://doi.org/10.1086/517897) · cited in 2.6
- **Open Learner Models.** Bull and Kay (2010). *Advances in Intelligent Tutoring Systems*. [link](https://doi.org/10.1007/978-3-642-14363-2_15) · cited in 2.6, 3.1
- **Learning Analytics Dashboard Applications.** Verbert et al. (2013). *American Behavioral Scientist*. [link](https://doi.org/10.1177/0002764213479363) · cited in 2.6
- **SMILI: a Framework for Interfaces to Learning Data in Open Learner Models, Learning Analytics and Related Fields.** Bull and Kay (2016). *International Journal of Artificial Intelligence in Education*. [link](https://doi.org/10.1007/s40593-015-0090-8) · cited in 2, 2.6, 7.2
- **Implementing CBM: SQL-Tutor After Fifteen Years.** Mitrovic and Ohlsson (2016). *International Journal of Artificial Intelligence in Education*. [link](https://doi.org/10.1007/s40593-015-0049-9) · cited in 2.6
- **Student Learning Benefits of a Mixed-Reality Teacher Awareness Tool in AI-Enhanced Classrooms.** Holstein, McLaren and Aleven (2018). *Artificial Intelligence in Education (AIED 2018)*. [link](https://doi.org/10.1007/978-3-319-93843-1_12) · cited in 2, 2.6, 6.1
- **A Negotiation and Explainable Approach to Automatically Reduce Cognitive Conflicts and Enhance Learner Model Accuracy in an Intelligent Tutoring System for Propositional Logic.** Costa et al. (2025). *Generative Systems and Intelligent Tutoring Systems (ITS 2025)*. [link](https://doi.org/10.1007/978-3-031-98281-1_12) · cited in 2, 2.6, 3.1, 5.4, 7.2
- **Open learner models and pedagogical strategies in higher education: a meta-synthesis of approaches to self-regulated learning.** Robles Mucho et al. (2026). *Frontiers in Education*. [link](https://doi.org/10.3389/feduc.2025.1760183) · cited in 1, 2.6

## 3 Cognition: Defining the Learner State

### 3.1 Cognitive foundations of learner state estimation

- **Mind in Society: The Development of Higher Psychological Processes.** Vygotsky (1978). *Harvard University Press*. · cited in 3.1
- **Misconceptions Reconceived: A Constructivist Analysis of Knowledge in Transition.** Smith, diSessa and Roschelle (1994). *Journal of the Learning Sciences*. [link](https://doi.org/10.1207/s15327809jls0302_1) · cited in 3.1, 7.3
- **Feedback and Self-Regulated Learning: A Theoretical Synthesis.** Butler and Winne (1995). *Review of Educational Research*. [link](https://doi.org/10.3102/00346543065003245) · cited in 3.1
- **Dynamic testing.** Grigorenko and Sternberg (1998). *Psychological Bulletin*. [link](https://doi.org/10.1037/0033-2909.124.1.75) · cited in 3.1, 7.2
- **Enhancing the Quality of Argumentation in School Science.** Osborne, Erduran and Simon (2004). *Journal of Research in Science Teaching*. [link](https://doi.org/10.1002/tea.20035) · cited in 3.1
- **Practice and Forgetting Effects on Vocabulary Memory: An Activation-Based Model of the Spacing Effect.** Pavlik and Anderson (2005). *Cognitive Science*. [link](https://doi.org/10.1207/s15516709cog0000_14) · cited in 3.1, 5
- **Distributed Practice in Verbal Recall Tasks: A Review and Quantitative Synthesis.** Cepeda et al. (2006). *Psychological Bulletin*. [link](https://doi.org/10.1037/0033-2909.132.3.354) · cited in 3.1
- **Exploring the Assistance Dilemma in Experiments with Cognitive Tutors.** Koedinger and Aleven (2007). *Educational Psychology Review*. [link](https://doi.org/10.1007/s10648-007-9049-0) · cited in 3.1, 7.2
- **More Accurate Student Modeling through Contextual Estimation of Slip and Guess Probabilities in Bayesian Knowledge Tracing.** Baker, Corbett and Aleven (2008). *Intelligent Tutoring Systems (ITS 2008)*. [link](https://doi.org/10.1007/978-3-540-69132-7_44) · cited in 3.1
- **Addressing the assessment challenge with an online system that tutors as it assesses.** Feng, Heffernan and Koedinger (2009). *User Modeling and User-Adapted Interaction*. [link](https://doi.org/10.1007/s11257-009-9063-7) · cited in 3.1, 4.2, 7.1, 7.2
- **Dynamic Assessment: The Dialectic Integration of Instruction and Assessment.** Lantolf (2009). *Language Teaching*. [link](https://doi.org/10.1017/S0261444808005569) · cited in 3.1
- **Detecting Learning Moment-by-Moment.** Baker, Goldstein and Heffernan (2011). *International Journal of Artificial Intelligence in Education*. [link](https://doi.org/10.3233/JAI-2011-015) · cited in 3.1, 7.2
- **Towards Predicting Future Transfer of Learning.** Baker, Gowda and Corbett (2011). *Artificial Intelligence in Education (AIED 2011)*. [link](https://doi.org/10.1007/978-3-642-21869-9_6) · cited in 3.1
- **The Knowledge-Learning-Instruction Framework: Bridging the Science-Practice Chasm to Enhance Robust Student Learning.** Koedinger, Corbett and Perfetti (2012). *Cognitive Science*. [link](https://doi.org/10.1111/j.1551-6709.2012.01245.x) · cited in 3.1
- **Using Data-Driven Discovery of Better Student Models to Improve Student Learning.** Koedinger et al. (2013). *Artificial Intelligence in Education (AIED 2013)*. [link](https://doi.org/10.1007/978-3-642-39112-5_43) · cited in 3.1, 6.1
- **Leveraging Machine-Learned Detectors of Systematic Inquiry Behavior to Estimate and Predict Transfer of Inquiry Skill.** Sao Pedro et al. (2013). *User Modeling and User-Adapted Interaction*. [link](https://doi.org/10.1007/s11257-011-9101-0) · cited in 3.1
- **Computerized Dynamic Assessment (C-DA): Diagnosing L2 Development According to Learner Responsiveness to Mediation.** Poehner, Zhang and Lu (2015). *Language Testing*. [link](https://doi.org/10.1177/0265532214560390) · cited in 3.1
- **Learning Versus Performance: An Integrative Review.** Soderstrom and Bjork (2015). *Perspectives on Psychological Science*. [link](https://doi.org/10.1177/1745691615569000) · cited in 3.1, 7.2
- **Help Helps, But Only So Much: Research on Help Seeking with Intelligent Tutoring Systems.** Aleven et al. (2016). *International Journal of Artificial Intelligence in Education*. [link](https://doi.org/10.1007/s40593-015-0089-1) · cited in 3.1
- **A Trainable Spaced Repetition Model for Language Learning.** Settles and Meeder (2016). *Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*. [link](https://doi.org/10.18653/v1/p16-1174) · cited in 3.1, 5, 7.2
- ◆ **When Is Deep Learning the Best Approach to Knowledge Tracing?** Gervet et al. (2020). *Journal of Educational Data Mining*. [link](https://doi.org/10.5281/zenodo.4143614) · cited in 3.1, 6.1
- **Beyond Semantic Distance: Automated Scoring of Divergent Thinking Greatly Improves with Large Language Models.** Organisciak et al. (2023). *Thinking Skills and Creativity*. [link](https://doi.org/10.1016/j.tsc.2023.101356) · cited in 3.1
- **Using Automated Analysis to Assess Middle School Students' Competence with Scientific Argumentation.** Wilson et al. (2024). *Journal of Research in Science Teaching*. [link](https://doi.org/10.1002/tea.21864) · cited in 3.1
- **Adaptive Practicing Design to Facilitate Self-Regulated Learning.** Yan, Lin and Kinshuk (2024). *Canadian Journal of Learning and Technology*. [link](https://doi.org/10.21432/cjlt28768) · cited in 3.1
- **Integrating Option Tracing into Knowledge Tracing: Enhancing Learning Analytics for Mathematics Multiple-Choice Questions.** Li et al. (2025). *Journal of Learning Analytics*. [link](https://doi.org/10.18608/jla.2025.8557) · cited in 3.1, 5, 7.2
- ◆ **Robust English Knowledge Tracing via Profile-Driven Forgetting and Masked Consistency.** Chen et al. (2026b). *Applied Sciences*. [link](https://doi.org/10.3390/app16136411) · cited in 3.1
- **Agreement Is Not Validity: Cross-Model LLM Consensus in Diagnosing Student Failure Modes in K–12 Math Tutoring Dialogue.** Cohn et al. (2026b). *arXiv:2610.08703*. [link](https://arxiv.org/abs/2610.08703) · cited in 3.1, 6.1, 6.2

### 3.2 Evidence for learner state estimates

- **Principles of Topological Psychology.** Lewin (1936). *McGraw-Hill*. [link](https://doi.org/10.1037/10019-000) · cited in 3.2
- **Studies of Diagnosis and Remediation with High School Algebra Students.** Sleeman et al. (1989). *Cognitive Science*. [link](https://doi.org/10.1207/s15516709cog1304_3) · cited in 3.2, 7.3
- **Validity of psychological assessment: Validation of inferences from persons' responses and performances as scientific inquiry into score meaning.** Messick (1995). *American Psychologist*. [link](https://doi.org/10.1037/0003-066X.50.9.741) · cited in 1.2, 3.2, 7.2
- **Identifiability: A Fundamental Problem of Student Modeling.** Beck and Chang (2007). *User Modeling 2007 (UM 2007)*. [link](https://doi.org/10.1007/978-3-540-73078-1_17) · cited in 3.2, 6.1, 7.1
- **Validating the Interpretations and Uses of Test Scores.** Kane (2013). *Journal of Educational Measurement*. [link](https://doi.org/10.1111/jedm.12000) · cited in 1.2, 3.2, 7.2
- **Standards for Educational and Psychological Testing.** American Educational Research Association, American Psychological Association and National Council on Measurement in Education (2014). *American Educational Research Association*. [link](https://www.testingstandards.net/open-access-files.html) · cited in 3.2, 7.2
- **A Theory of States and Traits—Revised.** Steyer et al. (2015). *Annual Review of Clinical Psychology*. [link](https://doi.org/10.1146/annurev-clinpsy-032813-153719) · cited in 3.2

## 4 Observation: How Evidence Is Generated

### 4.1 Evidence generation in the tutoring loop

- **Planning and acting in partially observable stochastic domains.** Kaelbling, Littman and Cassandra (1998). *Artificial Intelligence*. [link](https://doi.org/10.1016/s0004-3702%2898%2900023-x) · cited in 4.1
- **Faster Teaching via POMDP Planning.** Rafferty et al. (2016). *Cognitive Science*. [link](https://doi.org/10.1111/cogs.12290) · cited in 4.1

### 4.2 System actions and conditions of observation

- **Experimental and Quasi-Experimental Designs for Research on Teaching.** Campbell and Stanley (1963). *Handbook of Research on Teaching*. · cited in 4.2
- **Test-Enhanced Learning: Taking Memory Tests Improves Long-Term Retention.** Roediger and Karpicke (2006). *Psychological Science*. [link](https://doi.org/10.1111/j.1467-9280.2006.01693.x) · cited in 4.2
- **Reactivity of Measurement in Health Psychology: How Much of a Problem Is It? What Can Be Done about It?** French and Sutton (2010). *British Journal of Health Psychology*. [link](https://doi.org/10.1348/135910710X492341) · cited in 4.2
- **Performative Prediction: Past and Future.** Hardt and Mendler-Dünner (2025). *Statistical Science*. [link](https://doi.org/10.1214/25-STS986) · cited in 4.2

### 4.3 Evidence from tests, logs, simulations, and dialogue

- **Open University Learning Analytics Dataset.** Kuzilek, Hlosta and Zdrahal (2017). *Scientific Data*. [link](https://doi.org/10.1038/sdata.2017.171) · cited in 4.3
- **Ten simple rules for the computational modeling of behavioral data.** Wilson and Collins (2019). *eLife*. [link](https://doi.org/10.7554/eLife.49547) · cited in 4.3
- **CIMA: A Large Open Access Dialogue Dataset for Tutoring.** Stasaski, Kao and Hearst (2020). *Proceedings of the Fifteenth Workshop on Innovative Use of NLP for Building Educational Applications*. [link](https://doi.org/10.18653/v1/2020.bea-1.5) · cited in 4.3
- **pyKT: A Python Library to Benchmark Deep Learning based Knowledge Tracing Models.** Liu et al. (2022b). *Advances in Neural Information Processing Systems 35, Datasets and Benchmarks Track*. [link](https://doi.org/10.52202/068431-1347) · cited in 1.2, 4.3, 5, 6.1
- **Assessing the Performance of Online Students – New Data, New Approaches, Improved Accuracy.** Schmucker et al. (2022). *Journal of Educational Data Mining*. [link](https://doi.org/10.5281/zenodo.6450190) · cited in 4.3
- **MathDial: A Dialogue Tutoring Dataset with Rich Pedagogical Properties Grounded in Math Reasoning Problems.** Macina et al. (2023). *Findings of the Association for Computational Linguistics: EMNLP 2023*. [link](https://doi.org/10.18653/v1/2023.findings-emnlp.372) · cited in 4.3
- **LLM Based Math Tutoring: Challenges and Dataset.** Miller and DiCerbo (2024). *EdArXiv preprint*. [link](https://doi.org/10.35542/osf.io/5zwv3) · cited in 4.3
- **Exploring Knowledge Tracing in Tutor-Student Dialogues Using LLMs.** Scarlatos, Baker and Lan (2025). *Proceedings of the 15th International Learning Analytics and Knowledge Conference*. [link](https://doi.org/10.1145/3706468.3706501) · cited in 4.3
- ◆ **Wonderland_EDU@HKU at BEA 2025 Shared Task: Fine-tuning Large Language Models to Evaluate the Pedagogical Ability of AI-powered Tutors.** Wang, Yang and Chen (2025). *Proceedings of the 20th Workshop on Innovative Use of NLP for Building Educational Applications*. [link](https://doi.org/10.18653/v1/2025.bea-1.79) · cited in 4.3
- **Towards Valid Student Simulation with Large Language Models.** Yuan et al. (2026). *arXiv:2601.05473*. [link](https://arxiv.org/abs/2601.05473) · cited in 4.3, 6.1, 7.3

### 4.4 Evidence from deployed educational systems

- ◆ **Development of Adaptive Formative Assessment System Using Computerized Adaptive Testing and Dynamic Bayesian Networks.** Choi and McClenen (2020). *Applied Sciences*. [link](https://doi.org/10.3390/app10228196) · cited in 4.4, 6.1
- ◆ **Development of a Multidimensional Computerized Adaptive Test Based on the Bifactor Model.** Sahin and Gelbal (2020). *International Journal of Assessment Tools in Education*. [link](https://doi.org/10.21449/ijate.707199) · cited in 4.4, 6.1
- ◆ **First results of computerized adaptive testing for an online physics test.** Müller et al. (2022). *Towards a new future in engineering education, new scenarios that European alliances of tech universities open up*. [link](https://doi.org/10.5821/conference-9788412322262.1273) · cited in 4.4
- ◆ **Effective Personalized AI Tutors via LLM-Guided Reinforcement Learning.** Chung et al. (2026). *arXiv:2608.16907*. [link](https://arxiv.org/abs/2608.16907) · cited in 1, 4.4, 6.1
- ◆ **AI-enhanced adaptive testing with cognitive diagnostic feedback and its association with performance in undergraduate surgical education: a pilot study.** Silva Gonçalves, Collares and Pêgo (2026). *Frontiers in Behavioral Neuroscience*. [link](https://doi.org/10.3389/fnbeh.2025.1735237) · cited in 4.4, 7.2

## 5 Interpretation: From Evidence to Learner State Estimates

### 5.1 Prespecified models of learner states and responses

- **Spaces for the Assessment of Knowledge.** Doignon and Falmagne (1985). *International Journal of Man-Machine Studies*. [link](https://doi.org/10.1016/S0020-7373%2885%2980031-6) · cited in 5.1
- **Higher-Order Latent Trait Models for Cognitive Diagnosis.** de la Torre and Douglas (2004). *Psychometrika*. [link](https://doi.org/10.1007/BF02295640) · cited in 5.1
- **Learning Factors Analysis – A General Method for Cognitive Model Evaluation and Improvement.** Cen, Koedinger and Junker (2006). *Intelligent Tutoring Systems (ITS 2006)*. [link](https://doi.org/10.1007/11774303_17) · cited in 1, 3.1, 5.1, 6.1, 7.1
- **Does Help Help? Introducing the Bayesian Evaluation and Assessment Methodology.** Beck et al. (2008). *Intelligent Tutoring Systems (ITS 2008)*. [link](https://doi.org/10.1007/978-3-540-69132-7_42) · cited in 3.1, 5, 5.1, 7.1, 7.2
- **Performance Factors Analysis – A New Alternative to Knowledge Tracing.** Pavlik, Cen and Koedinger (2009). *Artificial Intelligence in Education*. [link](https://doi.org/10.3233/978-1-60750-028-5-531) · cited in 1, 5.1
- **The Generalized DINA Model Framework.** de la Torre (2011). *Psychometrika*. [link](https://doi.org/10.1007/s11336-011-9207-7) · cited in 5.1
- **General Features in Knowledge Tracing: Applications to Multiple Subskills, Temporal Item Response Theory, and Expert Knowledge.** González-Brenes, Huang and Brusilovsky (2014). *Proceedings of the 7th International Conference on Educational Data Mining*. [link](https://educationaldatamining.org/EDM2014/uploads/procs2014/long%20papers/84_EDM-2014-Full.pdf) · cited in 3.1, 5.1
- **Time-Varying Learning and Content Analytics via Sparse Factor Analysis.** Lan, Studer and Baraniuk (2014). *Proceedings of the 20th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining*. [link](https://doi.org/10.1145/2623330.2623631) · cited in 5.1
- **Applications of the Elo Rating System in Adaptive Educational Systems.** Pelánek (2016). *Computers & Education*. [link](https://doi.org/10.1016/j.compedu.2016.03.017) · cited in 5.1
- **Assessing Growth in a Diagnostic Classification Model Framework.** Madison and Bradshaw (2018a). *Psychometrika*. [link](https://doi.org/10.1007/s11336-018-9638-5) · cited in 5.1, 7.2
- ◆ **Quizzing Policy Using Reinforcement Learning for Inferring the Student Knowledge State.** He-Yueya and Singla (2021). *Proceedings of the 14th International Conference on Educational Data Mining*. [link](https://eric.ed.gov/?id=ED615585) · cited in 4.3, 5.1, 6.1
- ◆ **Reducing the Misclassification Costs of Cognitive Diagnosis Computerized Adaptive Testing: Item Selection with Minimum Expected Risk.** Hsu and Wang (2022). *Applied Psychological Measurement*. [link](https://doi.org/10.1177/01466216211066610) · cited in 4.3, 5.1

### 5.2 Data-driven approaches to estimation and selection

- **Toward Meta-Cognitive Tutoring: A Model of Help Seeking with a Cognitive Tutor.** Aleven et al. (2006). *International Journal of Artificial Intelligence in Education*. [link](https://doi.org/10.3233/IRG-2006-16%282%2902) · cited in 3.1, 5.2
- **Stealth Assessment: Measuring and Supporting Learning in Video Games.** Shute and Ventura (2013). *The MIT Press*. [link](https://doi.org/10.7551/mitpress/9589.001.0001) · cited in 5.2
- **Back to the Basics: Bayesian Extensions of IRT Outperform Neural Networks for Proficiency Estimation.** Wilson et al. (2016). *Proceedings of the 9th International Conference on Educational Data Mining*. [link](https://eric.ed.gov/?id=ED592649) · cited in 5.2
- **Dynamic Key-Value Memory Networks for Knowledge Tracing.** Zhang et al. (2017). *Proceedings of the 26th International Conference on World Wide Web*. [link](https://doi.org/10.1145/3038912.3052580) · cited in 5.2
- **Addressing Two Problems in Deep Knowledge Tracing via Prediction-Consistent Regularization.** Yeung and Yeung (2018). *Proceedings of the Fifth Annual ACM Conference on Learning at Scale*. [link](https://doi.org/10.1145/3231644.3231647) · cited in 5.2
- **A Self-Attentive Model for Knowledge Tracing.** Pandey and Karypis (2019). *Proceedings of the 12th International Conference on Educational Data Mining*. [link](https://eric.ed.gov/?id=ED599186) · cited in 5.2
- **Towards an Appropriate Query, Key, and Value Computation for Knowledge Tracing.** Choi et al. (2020b). *Proceedings of the Seventh ACM Conference on Learning @ Scale*. [link](https://doi.org/10.1145/3386527.3405945) · cited in 5, 5.2
- **Multimodal Learning Analytics for Game-Based Learning.** Emerson et al. (2020). *British Journal of Educational Technology*. [link](https://doi.org/10.1111/bjet.12992) · cited in 5.2
- **On the Interpretability of Deep Learning Based Models for Knowledge Tracing.** Ding and Larson (2021). *arXiv:2101.11335*. [link](https://arxiv.org/abs/2101.11335) · cited in 5.2
- **RCD: Relation Map Driven Cognitive Diagnosis for Intelligent Education Systems.** Gao et al. (2021). *Proceedings of the 44th International ACM SIGIR Conference on Research and Development in Information Retrieval*. [link](https://doi.org/10.1145/3404835.3462932) · cited in 5.2
- **BOBCAT: Bilevel Optimization-Based Computerized Adaptive Testing.** Ghosh and Lan (2021). *Proceedings of the Thirtieth International Joint Conference on Artificial Intelligence*. [link](https://doi.org/10.24963/ijcai.2021/332) · cited in 5.2
- **HierCDF: A Bayesian Network-based Hierarchical Cognitive Diagnosis Framework.** Li et al. (2022). *Proceedings of the 28th ACM SIGKDD Conference on Knowledge Discovery and Data Mining*. [link](https://doi.org/10.1145/3534678.3539486) · cited in 5.2
- **Transition-Aware Multi-Activity Knowledge Tracing.** Zhao, Wang and Sahebi (2022). *2022 IEEE International Conference on Big Data*. [link](https://doi.org/10.1109/BigData55660.2022.10020617) · cited in 5.2
- ◆ **Fully Adaptive Framework: Neural Computerized Adaptive Testing for Online Education.** Zhuang et al. (2022). *Proceedings of the AAAI Conference on Artificial Intelligence*. [link](https://doi.org/10.1609/aaai.v36i4.20399) · cited in 2, 4.3, 5.2
- **simpleKT: A Simple but Tough-to-Beat Baseline for Knowledge Tracing.** Liu et al. (2023b). *The Eleventh International Conference on Learning Representations*. [link](https://openreview.net/forum?id=9HiGqC9C-KA) · cited in 5, 5.2, 6.1
- **GMOCAT: A Graph-Enhanced Multi-Objective Method for Computerized Adaptive Testing.** Wang et al. (2023a). *Proceedings of the 29th ACM SIGKDD Conference on Knowledge Discovery and Data Mining*. [link](https://doi.org/10.1145/3580305.3599367) · cited in 5.2
- **Learning Behavior-oriented Knowledge Tracing.** Xu et al. (2023). *Proceedings of the 29th ACM SIGKDD Conference on Knowledge Discovery and Data Mining*. [link](https://doi.org/10.1145/3580305.3599407) · cited in 3.1, 5, 5.2
- ◆ **Counterfactual Monotonic Knowledge Tracing for Assessing Students' Dynamic Mastery of Knowledge Concepts.** Zhang et al. (2023a). *Proceedings of the 32nd ACM International Conference on Information and Knowledge Management*. [link](https://doi.org/10.1145/3583780.3614827) · cited in 5.2, 6.1, 7.3
- **A Bounded Ability Estimation for Computerized Adaptive Testing.** Zhuang et al. (2023). *Advances in Neural Information Processing Systems 36*. [link](https://doi.org/10.52202/075280-0111) · cited in 2, 5.2
- **Perspectives in Eye-Tracking Technology for Applications in Education.** da Silva Soares, Barreto and Sato (2023). *South African Journal of Childhood Education*. [link](https://doi.org/10.4102/sajce.v13i1.1204) · cited in 5.2
- ◆ **SINKT: A Structure-Aware Inductive Knowledge Tracing Model with Large Language Model.** Fu et al. (2024). *Proceedings of the 33rd ACM International Conference on Information and Knowledge Management*. [link](https://doi.org/10.1145/3627673.3679760) · cited in 5.2
- **Automated Knowledge Concept Annotation and Question Representation Learning for Knowledge Tracing.** Ozyurt, Feuerriegel and Sachan (2024). *arXiv:2410.01727*. [link](https://arxiv.org/abs/2410.01727) · cited in 5.2
- **A Survey of Knowledge Tracing: Models, Variants, and Applications.** Shen et al. (2024). *IEEE Transactions on Learning Technologies*. [link](https://doi.org/10.1109/TLT.2024.3383325) · cited in 1, 5.2
- **Deep Learning Based Knowledge Tracing: A Review, a Tool and Empirical Studies.** Liu et al. (2025b). *IEEE Transactions on Knowledge and Data Engineering*. [link](https://doi.org/10.1109/TKDE.2025.3552759) · cited in 1, 5.2
- **Disentangled Knowledge Tracing for Alleviating Cognitive Bias.** Zhou et al. (2025). *Proceedings of the ACM Web Conference 2025*. [link](https://doi.org/10.1145/3696410.3714607) · cited in 5.2
- **Language Model-based Knowledge Tracing: A Comprehensive Study on Architectures, Domain Adaptation, and Cold Start Problem.** Lee et al. (2026c). *Proceedings of the 35th ACM International Conference on Information and Knowledge Management*. [link](https://doi.org/10.1145/3799682.3840659) · cited in 5.2, 6.1
- ◆ **Large Language Models for Learning Technologies: Structural and Functional Evaluation of Automated Q-Matrix Generation for Educational Assessment.** Lopes and Netto (2026). *IEEE Access*. [link](https://doi.org/10.1109/ACCESS.2026.3683811) · cited in 5.2, 6.1
- ◆ **What Do Your Eyes Reveal About Learning from Videos? A Dataset Demonstrating the Link Between Gaze Measures, Engagement, and Learning.** Wagner, Rukzio and Hirzle (2026). *Proceedings of the 34th ACM Conference on User Modeling, Adaptation and Personalization*. [link](https://doi.org/10.1145/3774935.3806155) · cited in 5.2, 6.1
- ◆ **PEOAT: Personalization-Guided Evolutionary Question Assembly for One-Shot Adaptive Testing.** Yu et al. (2026). *Proceedings of the AAAI Conference on Artificial Intelligence*. [link](https://doi.org/10.1609/aaai.v40i33.40022) · cited in 5.2

### 5.3 Language-based diagnosis

- **Towards Responsible Development of Generative AI for Education: An Evaluation-Driven Approach.** Jurenka et al. (2024). *arXiv:2407.12687*. [link](https://arxiv.org/abs/2407.12687) · cited in 5.3
- **LearnLM: Improving Gemini for Learning.** LearnLM Team (2024). *arXiv:2412.16429*. [link](https://arxiv.org/abs/2412.16429) · cited in 5.3
- **SocraticLM: Exploring Socratic Personalized Teaching with Large Language Models.** Liu et al. (2024). *Advances in Neural Information Processing Systems 37*. [link](https://doi.org/10.52202/079017-2721) · cited in 5.3
- **CoLearn: An Agentic Tutor that Learns its Learner in a Human–AI Co-Learning Loop.** He et al. (2026). *Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing: System Demonstrations*. [link](https://doi.org/10.18653/2026.emnlp-demos.6) · cited in 1, 2, 5.3, 7.2

### 5.4 Human judgment and interpretation

- **Accuracy of Teachers' Judgments of Students' Academic Achievement: A Meta-Analysis.** Südkamp, Kaiser and Möller (2012). *Journal of Educational Psychology*. [link](https://doi.org/10.1037/a0027627) · cited in 5.4, 6.1
- **A Framework for Evaluation and Use of Automated Scoring.** Williamson, Xi and Breyer (2012). *Educational Measurement: Issues and Practice*. [link](https://doi.org/10.1111/j.1745-3992.2011.00223.x) · cited in 5.4
- ◆ **“I Know That Now, I'm Going to Learn This Next” Promoting Self-regulated Learning with a Robotic Tutor.** Jones, Bull and Castellano (2018). *International Journal of Social Robotics*. [link](https://doi.org/10.1007/s12369-017-0430-y) · cited in 2, 5.4, 6.1
- ◆ **Adaptive Robotic Tutors that Support Self-Regulated Learning: A Longer-Term Investigation with Primary School Children.** Jones and Castellano (2018). *International Journal of Social Robotics*. [link](https://doi.org/10.1007/s12369-017-0458-z) · cited in 3.2, 5.4, 6.1, 7.2
- ◆ **Supporting knowledge monitoring ability: open learner modeling vs. open social learner modeling.** Somyürek, Brusilovsky and Guerra (2020). *Research and Practice in Technology Enhanced Learning*. [link](https://doi.org/10.1186/s41039-020-00137-5) · cited in 1, 3.1, 5.4, 6.1

## 6 Evaluation: Evidence for Learner State Estimation

### 6.1 Evaluation targets and empirical evidence

- **Quality Control of Online Calibration in Computerized Assessment.** Glas (2003). [link](https://eric.ed.gov/?id=ED480898) · cited in 6.1, 7.1
- **The Effects of Q-Matrix Misspecification on Parameter Estimates and Classification Accuracy in the DINA Model.** Rupp and Templin (2008). *Educational and Psychological Measurement*. [link](https://doi.org/10.1177/0013164407301545) · cited in 6.1, 7.1
- **An Empirically Based Method of Q-Matrix Validation for the DINA Model: Development and Applications.** de la Torre (2008). *Journal of Educational Measurement*. [link](https://doi.org/10.1111/j.1745-3984.2008.00069.x) · cited in 6.1, 7.1, 7.2
- **Estimating Classification Consistency and Accuracy for Cognitive Diagnostic Assessment.** Cui, Gierl and Chang (2012). *Journal of Educational Measurement*. [link](https://doi.org/10.1111/j.1745-3984.2011.00158.x) · cited in 6.1, 7.1
- **Statistical Analysis of Q-Matrix Based Diagnostic Classification Models.** Chen et al. (2015). *Journal of the American Statistical Association*. [link](https://doi.org/10.1080/01621459.2014.934827) · cited in 6.1, 7.2
- ◆ **Your Model Is Predictive—but Is It Useful? Theoretical and Empirical Considerations of a New Paradigm for Adaptive Tutoring Evaluation.** González-Brenes and Huang (2015). *Proceedings of the 8th International Conference on Educational Data Mining*. [link](https://educationaldatamining.org/EDM2015/proceedings/full187-194.pdf) · cited in 6.1, 7.2
- **How Deep is Knowledge Tracing?** Khajah, Lindsey and Mozer (2016). *Proceedings of the 9th International Conference on Educational Data Mining*. [link](https://eric.ed.gov/?id=ED592694) · cited in 6.1
- ◆ **Impact of Data Collection on Interpretation and Evaluation of Student Models.** Pelánek, Řihák and Papoušek (2016). *Proceedings of the Sixth International Conference on Learning Analytics & Knowledge*. [link](https://doi.org/10.1145/2883851.2883868) · cited in 6.1, 7.2
- **Identifiability of Diagnostic Classification Models.** Xu and Zhang (2016). *Psychometrika*. [link](https://doi.org/10.1007/s11336-015-9471-z) · cited in 6.1, 7.1, 7.2
- **The Misidentified Identifiability Problem of Bayesian Knowledge Tracing.** Doroudi and Brunskill (2017). *Proceedings of the 10th International Conference on Educational Data Mining*. [link](https://eric.ed.gov/?id=ED577166) · cited in 6.1, 7.1
- **The details matter: methodological nuances in the evaluation of student models.** Pelánek (2018). *User Modeling and User-Adapted Interaction*. [link](https://doi.org/10.1007/s11257-018-9204-y) · cited in 1, 6.1
- **Extending Deep Knowledge Tracing: Inferring Interpretable Knowledge and Predicting Post-System Performance.** Scruggs, Baker and McLaren (2020). *Proceedings of the 28th International Conference on Computers in Education (ICCE 2020)*. [link](https://library.apsce.net/index.php/ICCE/article/view/3921) · cited in 6.1
- ◆ **Behavioral Testing of Deep Neural Network Knowledge Tracing Models.** Kim et al. (2021). *Proceedings of the 14th International Conference on Educational Data Mining*. [link](https://eric.ed.gov/?id=ED615512) · cited in 6.1
- **Tracing Knowledge State with Individual Cognition and Acquisition Estimation.** Long et al. (2021). *Proceedings of the 44th International ACM SIGIR Conference on Research and Development in Information Retrieval*. [link](https://doi.org/10.1145/3404835.3462827) · cited in 6.1
- **Improving Interpretability of Deep Sequential Knowledge Tracing Models with Question-centric Cognitive Representations.** Chen et al. (2023). *Proceedings of the AAAI Conference on Artificial Intelligence*. [link](https://doi.org/10.1609/aaai.v37i12.26661) · cited in 6.1
- **Towards Robust Knowledge Tracing Models via k-Sparse Attention.** Huang et al. (2023). *Proceedings of the 46th International ACM SIGIR Conference on Research and Development in Information Retrieval*. [link](https://doi.org/10.1145/3539618.3592073) · cited in 6.1
- **Enhancing Deep Knowledge Tracing with Auxiliary Tasks.** Liu et al. (2023a). *Proceedings of the ACM Web Conference 2023*. [link](https://doi.org/10.1145/3543507.3583866) · cited in 6.1
- **Simulated Learners in Educational Technology: A Systematic Literature Review and a Turing-like Test.** Käser and Alexandron (2024). *International Journal of Artificial Intelligence in Education*. [link](https://doi.org/10.1007/s40593-023-00337-2) · cited in 1, 6.1, 7.3
- **Towards the Identifiability and Explainability for Personalized Learner Modeling: An Inductive Paradigm.** Li et al. (2024). *Proceedings of the ACM Web Conference 2024*. [link](https://doi.org/10.1145/3589334.3645437) · cited in 1, 6.1, 7.1
- **Generative Students: Using LLM-Simulated Student Profiles to Support Question Item Evaluation.** Lu and Wang (2024). *Proceedings of the Eleventh ACM Conference on Learning @ Scale*. [link](https://doi.org/10.1145/3657604.3662031) · cited in 6.1, 7.3
- ◆ **Ruffle&Riley: Insights from Designing and Evaluating a Large Language Model-Based Conversational Tutoring System.** Schmucker et al. (2024). *Artificial Intelligence in Education*. [link](https://doi.org/10.1007/978-3-031-64302-6_6) · cited in 6.1
- **From Chalkboards to Chatbots: Evaluating the Impact of Generative AI on Learning Outcomes in Nigeria.** De Simone et al. (2025). [link](https://doi.org/10.1596/1813-9450-11125) · cited in 6.1
- **Agent4Edu: Generating Learner Response Data by Generative Agents for Intelligent Education Systems.** Gao et al. (2025). *Proceedings of the AAAI Conference on Artificial Intelligence*. [link](https://doi.org/10.1609/aaai.v39i22.34565) · cited in 6.1
- **Generative AI without guardrails can harm learning: Evidence from high school mathematics.** Bastani et al. (2025). *Proceedings of the National Academy of Sciences*. [link](https://doi.org/10.1073/pnas.2422633122) · cited in 6.1, 7.2
- **AI tutoring outperforms in-class active learning: an RCT introducing a novel research-based design in an authentic educational setting.** Kestin et al. (2025). *Scientific Reports*. [link](https://doi.org/10.1038/s41598-025-97652-6) · cited in 6.1
- **EduVerse: A User-Defined Multi-Agent Simulation Space for Education Scenario.** Ma et al. (2025b). *arXiv:2510.05650*. [link](https://arxiv.org/abs/2510.05650) · cited in 6.1
- ◆ **MathTutorBench: A Benchmark for Measuring Open-ended Pedagogical Capabilities of LLM Tutors.** Macina et al. (2025). *Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing*. [link](https://doi.org/10.18653/v1/2025.emnlp-main.11) · cited in 6.1, 6.2
- **A Comprehensive Review on Automated Grading Systems in STEM Using AI Techniques.** Tan et al. (2025a). *Mathematics*. [link](https://doi.org/10.3390/math13172828) · cited in 6.1
- **TutorGym: A Testbed for Evaluating AI Agents as Tutors and Students.** Weitekamp, Siddiqui and MacLellan (2025). *Artificial Intelligence in Education (AIED 2025)*. [link](https://doi.org/10.1007/978-3-031-98420-4_26) · cited in 6.1
- **EduPersona: Benchmarking Subjective Ability Boundaries of Virtual Student Agents.** Zhu et al. (2025). *arXiv:2510.04648*. [link](https://arxiv.org/abs/2510.04648) · cited in 6.1
- **Faster, Cheaper, More Accurate: Specialised Knowledge Tracing Models Outperform LLMs.** Bhattacharyya et al. (2026). *Proceedings of the 19th International Conference on Educational Data Mining, Poster and Demo Papers*. [link](https://doi.org/10.5281/zenodo.21039796) · cited in 6.1
- ◆ **Simulating Students or Sycophantic Problem Solving? On Misconception Faithfulness of LLM Simulators.** Do, Sonkar and Sachan (2026). *Advances in Neural Information Processing Systems 39*. [link](https://openreview.net/forum?id=t2Q9ciLFrV) · cited in 6.1
- ◆ **Rethinking LLM-Judged Helpfulness as a Pedagogy Signal: A Pre-Registered Audit Across Tutor Models.** Fan et al. (2026). *arXiv:2607.28128*. [link](https://arxiv.org/abs/2607.28128) · cited in 6.1
- **Why Large Language Models Alone Fall Short for Responsible Learner Modeling in K–12 Tutoring: A Case Study.** Hooshyar et al. (2026). *IEEE Access*. [link](https://doi.org/10.1109/ACCESS.2026.3701047) · cited in 6.1
- ◆ **Empowering Elementary Mathematics Learning: A Study on AI-Driven Cognitive Diagnosis and Intervention with the Jiuzhang AI-Tutor Platform.** Jia, He and Lin (2026). *Proceedings of the 2025 5th International Conference on Education, Language and Art*. [link](https://doi.org/10.2991/978-94-6463-988-9_53) · cited in 6.1
- **Measuring the Impact of AI Tutoring, from Near Transfer to Standardised Tests: An Expanded RCT in UK Mathematics Classrooms.** LearnLM Team and Eedi (2026). [link](https://services.google.com/fh/files/misc/learnlm_oct26.pdf) · cited in 6.1
- **MisconceptDialogue: Evaluation Criteria Shape Measured Success in LLM Math Tutoring.** Lee et al. (2026d). *Proceedings of the 15th International Joint Conference on Natural Language Processing and the 5th Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics (Volume 1: Long Papers)*. [link](https://doi.org/10.18653/2026.aacl-long.112) · cited in 6.1
- **EduEval: An Evaluation Framework for Modeling and Validating Persona-Consistent Virtual Students.** Ma et al. (2026). *Pattern Recognition*. · cited in 6.1
- ◆ **LearnerCoMPASS: Intelligent Tutoring System with Dynamic Cognitive Diagnosis and Multi-Model Path Planning.** Sheng et al. (2026). *Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics*. [link](https://doi.org/10.18653/v1/2026.acl-long.408) · cited in 6.1
- ◆ **CalcTutor: Multi-Agent LLM Grading of Handwritten Mathematics with RAG-Grounded Feedback for Adaptive Learning Support.** Tan et al. (2026). *Mathematics*. [link](https://doi.org/10.3390/math14071094) · cited in 6.1

### 6.2 Comparing human and AI judgments

- **ErrorRadar: Benchmarking Complex Mathematical Reasoning of Multimodal Large Language Models via Error Detection.** Yan et al. (2026). *Findings of the Association for Computational Linguistics: ACL 2026*. [link](https://doi.org/10.18653/v1/2026.findings-acl.1217) · cited in 6.2

## 7 Synthesis: Connecting Evidence and Learner State Claims

### 7.2 Learner state estimation in adaptive interactions

- **Inference and missing data.** Rubin (1976). *Biometrika*. [link](https://doi.org/10.1093/biomet/63.3.581) · cited in 7.2
- **Does Adaptive Testing Violate Local Independence?** Mislevy and Chang (2000). *Psychometrika*. [link](https://doi.org/10.1007/BF02294370) · cited in 7.2
- **Methodology Review: Evaluating Person Fit.** Meijer and Sijtsma (2001). *Applied Psychological Measurement*. [link](https://doi.org/10.1177/01466210122031957) · cited in 7.2
- **Enhancing the Design and Delivery of Assessment Systems: A Four-Process Architecture.** Almond, Steinberg and Mislevy (2002). *Journal of Technology, Learning, and Assessment*. [link](https://ejournals.bc.edu/index.php/jtla/article/view/1671) · cited in 7.2
- **A Brief Introduction to Evidence-Centered Design.** Mislevy, Almond and Lukas (2003). [link](https://doi.org/10.1002/j.2333-8504.2003.tb01908.x) · cited in 1, 7.2
- **The Relative Effectiveness of Human Tutoring, Intelligent Tutoring Systems, and Other Tutoring Systems.** VanLehn (2011). *Educational Psychologist*. [link](https://doi.org/10.1080/00461520.2011.611369) · cited in 7.2
- **Effectiveness of Intelligent Tutoring Systems: A Meta-Analytic Review.** Kulik and Fletcher (2016). *Review of Educational Research*. [link](https://doi.org/10.3102/0034654315581420) · cited in 7.2
- **Towards Reliable and Valid Measurement of Individualized Student Parameters.** Liu and Koedinger (2017). *Proceedings of the 10th International Conference on Educational Data Mining*. [link](http://educationaldatamining.org/EDM2017/proc_files/papers/paper_137.pdf) · cited in 7.2
- **Evaluating Intervention Effects in a Diagnostic Classification Model Framework.** Madison and Bradshaw (2018b). *Journal of Educational Measurement*. [link](https://doi.org/10.1111/jedm.12162) · cited in 7.2
- **Stochastic model predictive control with active uncertainty learning: A survey on dual control.** Mesbah (2018). *Annual Reviews in Control*. [link](https://doi.org/10.1016/j.arcontrol.2017.11.001) · cited in 7.2
- **Minimax-Optimal Policy Learning Under Unobserved Confounding.** Kallus and Zhou (2021). *Management Science*. [link](https://doi.org/10.1287/mnsc.2020.3699) · cited in 7.2
- ◆ **Nonparametric CD-CAT for Multiple-Choice Items: Item Selection Method and Q-Optimality.** Wang, Chiu and Köhn (2025). *British Journal of Mathematical and Statistical Psychology*. [link](https://doi.org/10.1111/bmsp.12350) · cited in 7.2
- **A Review of Off-Policy Evaluation in Reinforcement Learning.** Uehara, Shi and Kallus (2026). *Statistical Science*. [link](https://doi.org/10.1214/25-STS985) · cited in 7.2

## Repository: Background reviews and conceptual papers

- **Learner Modeling Using Educational Games: A Review of the Literature.** Khenissi et al. (2015). *Smart Learning Environments*. [link](https://doi.org/10.1186/s40561-015-0014-y) · listed in the repository
- **Artificial Intelligence Approaches in Student Modeling: Half Decade Review (2010-2015).** Sani, Bichi and Ayuba (2016). *International Journal of Computer Science and Network*. [link](http://web.archive.org/web/20240703050249/http://ijcsn.org/IJCSN-2016/5-5/Artificial-Intelligence-Approaches-in-Student-Modeling-Half-Decade-Review-2010-2015.pdf) · listed in the repository
- **A Heuristic Method for Large-Scale Cognitive-Diagnostic Computerized Adaptive Testing.** Vie et al. (2017). *Proceedings of the Fourth (2017) ACM Conference on Learning @ Scale*. [link](https://doi.org/10.1145/3051457.3054015) · listed in the repository
- **Components of the item selection algorithm in computerized adaptive testing.** Han (2018). *Journal of Educational Evaluation for Health Professions*. [link](https://doi.org/10.3352/jeehp.2018.15.7) · listed in the repository
- **The potential of open learner models to promote active thinking by enhancing self-regulated learning in online higher education learning environments.** Hooshyar et al. (2019). *British Journal of Educational Technology*. [link](https://doi.org/10.1111/bjet.12826) · listed in the repository
- **A Literature Review of Knowledge Tracing for Student Modeling: Research Trends, Models, Datasets, and Challenges.** Am, Hidayah and Kusumawardani (2021). *Journal of Information Technology and Computer Science*. [link](https://doi.org/10.25126/jitecs.202162344) · listed in the repository
- **Artificial intelligence in educational assessment: `Breakthrough? Or buncombe and ballyhoo?'qend.** Gardner, O'Leary and Yuan (2021). *Journal of Computer Assisted Learning*. [link](https://doi.org/10.1111/jcal.12577) · listed in the repository
- **A Review of Standardised Assessment Development Procedure and Algorithms for Computer Adaptive Testing: Applications and Relevance for Fourth Industrial Revolution.** Oladele and Ndlovu (2021). *International Journal of Learning, Teaching and Educational Research*. [link](https://doi.org/10.26803/ijlter.20.5.1) · listed in the repository
- **Learner Models for MOOC in a Lifelong Learning Context: A Systematic Literature Review.** Ramírez Luelmo, El Mawas and Heutte (2021). *Computer Supported Education (CSEDU 2020)*. [link](https://doi.org/10.1007/978-3-030-86439-2_20) · listed in the repository
- **Enhancing Learners' Autonomy with E-Portfolios and Open Learner Models: A Literature Review.** Kiffer et al. (2021). *Education Thinking*. [link](https://analytrics.org/article/enhancing-learners-autonomy-with-e-portfolios-and-open-learner-models-a-literature-review/) · listed in the repository
- **Transition from computer-based testing of national benchmark tests to adaptive testing: Robust application of fourth industrial revolution tools.** Ayanwale and Ndlovu (2022). *Cypriot Journal of Educational Sciences*. [link](https://doi.org/10.18844/cjes.v17i9.7124) · listed in the repository
- **Assessment of Schoolchildren's Knowledge in the Form of Adaptive Testing.** Kudinov and Kudinova (2022). *The European Proceedings of Social and Behavioural Sciences*. [link](https://doi.org/10.15405/epsbs.2022.12.84) · listed in the repository
- **Students' Characteristics of Student Model in Intelligent Programming Tutor for Learning Programming: A Systematic Literature Review.** Thinakaran and Chuprat (2022). *International Journal of Advanced Computer Science and Applications*. [link](https://doi.org/10.14569/ijacsa.2022.0130778) · listed in the repository
- **Personalised Programming Education with Knowledge Tracing.** Shaka, Carraro and Brown (2023). *Proceedings of the 2023 Conference on Human Centered Artificial Intelligence: Education and Practice*. [link](https://doi.org/10.1145/3633083.3633220) · listed in the repository
- **Formative Assessment Strategies for Students' Conceptions—The Potential of Learning Analytics.** Stanja et al. (2023). *British Journal of Educational Technology*. [link](https://doi.org/10.1111/bjet.13288) · listed in the repository
- **Intelligent adaptive testing system.** Tagirova and Zubkova (2023). *Scientific and Technical Journal of Information Technologies, Mechanics and Optics*. [link](https://doi.org/10.17586/2226-1494-2023-23-4-757-766) · listed in the repository
- **Implementing Computer Adaptive Testing for High-Stakes Assessment: A Shift for Examinations Council of Lesotho.** Ayanwale et al. (2024). *International Journal of New Education*. [link](https://doi.org/10.24310/ijne.14.2024.20487) · listed in the repository
- **Ethical Education Data Mining Framework for Analyzing and Evaluating Large Language Model-Based Conversational Intelligent Tutoring Systems for Management and Entrepreneurship Courses.** Ilagan, Ilagan and Rodrigo (2024). *Proceedings of the Ninth International Congress on Information and Communication Technology*. [link](https://doi.org/10.1007/978-981-97-4581-4_6) · listed in the repository
- **Systematic Review on the Application of Multimodal Learning Analytics to Personalize Students' Learning.** Khor, Tan and Chan (2024). *AsTEN Journal of Teacher Education*. [link](https://doi.org/10.56278/asten.vi.2750) · listed in the repository
- **Evolving Educational Testing to Meet Students' Needs: Design-in-Real-Time Assessment.** Sireci et al. (2024). *Educational Measurement: Issues and Practice*. [link](https://doi.org/10.1111/emip.12653) · listed in the repository
- **Hybrid Models for Knowledge Tracing: A Systematic Literature Review.** Zanellati et al. (2024). *IEEE Transactions on Learning Technologies*. [link](https://doi.org/10.1109/tlt.2023.3348690) · listed in the repository
- **A Systematic Review on Computerized Adaptive Testing.** Demir and Gelbal (2025). *Erzincan Üniversitesi Eğitim Fakültesi Dergisi*. [link](https://doi.org/10.17556/erziefd.1577880) · listed in the repository
- **The Role of Mobile Computing in Adaptive Testing for English Language Learners: Personalizing Assessment to Improve Outcomes.** Karimli et al. (2025). *Forum for Linguistic Studies*. [link](https://doi.org/10.30564/fls.v7i6.9663) · listed in the repository
- **Artificial Intelligence in Mathematics Education of Students with Special Educational Needs.** Lessing and Ogbonnaya (2025). *Problems of Education in the 21st Century*. [link](https://doi.org/10.33225/pec/25.83.786) · listed in the repository
- **RPKT: Learning What You Don't Know – Recursive Prerequisite Knowledge Tracing in Conversational AI Tutors for Personalized Learning.** Tang et al. (2025). *2025 IEEE International Conference on Future Machine Learning and Data Science*. [link](https://doi.org/10.1109/FMLDS67896.2025.00031) · listed in the repository
- **Learning Scenarios and Tasks for Knowledge Tracing in Virtual Reality: A Systematic Review.** Yang and Liu (2025). *International Journal of Information and Education Technology*. [link](https://doi.org/10.18178/ijiet.2025.15.9.2380) · listed in the repository
- **Artificial Intelligence-Driven Adaptive Assessment Systems: A Systematic Survey.** Deshmukh and Mohan (2026). *International Journal of Innovative Science and Research Technology*. [link](https://doi.org/10.38124/ijisrt/26aug610) · listed in the repository
- **Large Language Models in Intelligent Education Systems: New Educational Perspectives—A Systematic Review.** Ivanova and Terzieva (2026). *Information*. [link](https://doi.org/10.3390/info17050433) · listed in the repository
- **Artificial intelligence in education: A comprehensive review of personalized learning, knowledge tracing, and adaptive instructional technologies.** Singh and Gour (2026). *International Journal of Communication and Information Technology*. [link](https://doi.org/10.33545/2707661x.2026.v7.i1b.183) · listed in the repository
- **Computerized Adaptive Testing (CAT) as an Instrument for Learning Assessment in Elementary Schools: A Systematic Review of Implementation Challenges and Solutions.** Zainab and Shaleh (2026). *Didaktika: Jurnal Kependidikan*. [link](https://doi.org/10.58230/27454312.4026) · listed in the repository

## Repository: Methodological background

- **A New Approach to Linear Filtering and Prediction Problems.** Kalman (1960). *Journal of Basic Engineering*. [link](https://doi.org/10.1115/1.3662552) · listed in the repository
- **A tutorial on hidden Markov models and selected applications in speech recognition.** Rabiner (1989). *Proceedings of the IEEE*. [link](https://doi.org/10.1109/5.18626) · listed in the repository
- **Formative assessment and the design of instructional systems.** Sadler (1989). *Instructional Science*. [link](https://doi.org/10.1007/bf00117714) · listed in the repository
- **A tutorial on particle filters for online nonlinear/non-Gaussian Bayesian tracking.** Arulampalam et al. (2002). *IEEE Transactions on Signal Processing*. [link](https://doi.org/10.1109/78.978374) · listed in the repository
- **The Power of Feedback.** Hattie and Timperley (2007). *Review of Educational Research*. [link](https://doi.org/10.3102/003465430298487) · listed in the repository
- **Focus on Formative Feedback.** Shute (2008). *Review of Educational Research*. [link](https://doi.org/10.3102/0034654307313795) · listed in the repository
- **Defining Mastery: Knowledge Tracing Versus N-Consecutive Correct Responses.** Kelly et al. (2015). *Proceedings of the 8th International Conference on Educational Data Mining*. · listed in the repository
- **When to Stop? Towards Universal Instructional Policies.** Käser, Klingler and Gross (2016). *Proceedings of the Sixth International Conference on Learning Analytics & Knowledge*. [link](https://doi.org/10.1145/2883851.2883961) · listed in the repository
- **Going Deeper with Deep Knowledge Tracing.** Xiong et al. (2016). *Proceedings of the 9th International Conference on Educational Data Mining*. [link](https://eric.ed.gov/?id=ED592679) · listed in the repository
- **Sequential Detection of Learning in Cognitive Diagnosis.** Ye et al. (2016). *British Journal of Mathematical and Statistical Psychology*. [link](https://doi.org/10.1111/bmsp.12065) · listed in the repository
- **Choosing Prediction Over Explanation in Psychology: Lessons From Machine Learning.** Yarkoni and Westfall (2017). *Perspectives on Psychological Science*. [link](https://doi.org/10.1177/1745691617693393) · listed in the repository
- **How Computational Modeling Can Force Theory Building in Psychological Science.** Guest and Martin (2021). *Perspectives on Psychological Science*. [link](https://doi.org/10.1177/1745691620970585) · listed in the repository

## Repository: Research resources

- **NeuralCD: A General Framework for Cognitive Diagnosis.** Wang et al. (2023b). *IEEE Transactions on Knowledge and Data Engineering*. [link](https://doi.org/10.1109/TKDE.2022.3201037) · listed in the repository
- **Let's Verify Step by Step.** Lightman et al. (2024). *International Conference on Learning Representations*. [link](https://openreview.net/forum?id=v8L0pN6EOi) · listed in the repository

## Repository: Works read

- ◆ **On the complementarity of classical test theory and item response models: item difficulty estimates and computerized adaptive testing.** Costa and Ferrão (2015). *Ensaio: Avaliação e Políticas Públicas em Educação*. [link](https://doi.org/10.1590/s0104-40362015000300003) · listed in the repository
- ◆ **Predicting Performance on Dichotomous Questions: Comparing Models for Large-Scale Adaptive Testing.** Vie et al. (2015). *Proceedings of the 8th International Conference on Educational Data Mining*. [link](https://www.educationaldatamining.org/EDM2015/proceedings/poster618-619.pdf) · listed in the repository
- ◆ **Multidimensional Computerized Adaptive Testing for Indonesia Junior High School Biology.** Kuo, Daud and Yang (2015). *EURASIA Journal of Mathematics, Science and Technology Education*. [link](https://doi.org/10.12973/eurasia.2015.1384a) · listed in the repository
- ◆ **A Competence-Based Service for Supporting Self-Regulated Learning in Virtual Environments.** Nussbaumer et al. (2015). *Journal of Learning Analytics*. [link](https://doi.org/10.18608/jla.2015.21.6) · listed in the repository
- ◆ **Personalized Adaptive Learning using Neural Networks.** Chaplot, Rhim and Kim (2016). *Proceedings of the Third (2016) ACM Conference on Learning @ Scale*. [link](https://doi.org/10.1145/2876034.2893397) · listed in the repository
- ◆ **Confidence and Competence with Mathematical Procedures.** Foster (2016). *Educational Studies in Mathematics*. [link](https://doi.org/10.1007/s10649-015-9660-9) · listed in the repository
- ◆ **An empirical study of user perceived usefulness and preference of open learner model visualisations.** Law et al. (2016). *2016 IEEE Symposium on Visual Languages and Human-Centric Computing (VL/HCC)*. [link](https://doi.org/10.1109/vlhcc.2016.7739663) · listed in the repository
- ◆ **A Maximum Likelihood Based Offline Estimation of Student Capabilities and Question Difficulties with Guessing.** Moothedath, Chaporkar and Belur (2016). *Perspectives in Education*. [link](https://doi.org/10.38140/pie.v34i4.1981) · listed in the repository
- ◆ **Deep Learning vs. Bayesian Knowledge Tracing: Student Models for Interventions.** Mao, Lin and Chi (2018). *Journal of Educational Data Mining*. [link](https://doi.org/10.5281/zenodo.3554692) · listed in the repository
- ◆ **Diagnosing Reading Deficiencies of Adults with Low Literacy Skills in an Intelligent Tutoring System.** Shi et al. (2018). *Paper presented at the 14th International Conference on Intelligent Tutoring Systems (ITS 2018)*. [link](https://eric.ed.gov/?id=ED588068) · listed in the repository
- ◆ **Integrating Temporal Information Into Knowledge Tracing: A Temporal Difference Approach.** Zhu et al. (2018). *IEEE Access*. [link](https://doi.org/10.1109/access.2018.2833874) · listed in the repository
- ◆ **A computerized adaptive test for measuring the physics critical thinking skills in high school students.** Abidin et al. (2019). *International Journal of Evaluation and Research in Education (IJERE)*. [link](https://doi.org/10.11591/ijere.v8i3.19642) · listed in the repository
- ◆ **Detecting At-Risk Students with Early Interventions Using Machine Learning Techniques.** Al-Shabandar et al. (2019). *IEEE Access*. [link](https://doi.org/10.1109/ACCESS.2019.2943351) · listed in the repository
- ◆ **Analyzing Student Process Data in Game-Based Assessments with Bayesian Knowledge Tracing and Dynamic Bayesian Networks.** Cui, Chu and Chen (2019). *Journal of Educational Data Mining*. [link](https://doi.org/10.5281/zenodo.3554752) · listed in the repository
- ◆ **Developing IRT-Based Physics Critical Thinking Skill Test: A CAT to Answer 21st Century Challenge.** Istiyono et al. (2019). *International Journal of Instruction*. [link](https://doi.org/10.29333/iji.2019.12417a) · listed in the repository
- ◆ **Time-Series Insights into the Process of Passing or Failing Online University Courses Using Neural-Induced Interpretable Student States.** Jeon et al. (2019). *Proceedings of the 12th International Conference on Educational Data Mining*. [link](https://eric.ed.gov/?id=ED599234) · listed in the repository
- ◆ **Deep Knowledge Tracing and Engagement with MOOCs.** Mongkhonvanit, Kanopka and Lang (2019). *Proceedings of the 9th International Conference on Learning Analytics & Knowledge*. [link](https://doi.org/10.1145/3303772.3303830) · listed in the repository
- ◆ **On-the-Fly Estimation of Person and Item Parameters in Adaptive Testing.** Shengyu Jiang (2019). *Proceedings of the 2019 AERA Annual Meeting*. [link](https://doi.org/10.3102/1508839) · listed in the repository
- ◆ **Quality Meets Diversity: A Model-Agnostic Framework for Computerized Adaptive Testing.** Bi et al. (2020). *2020 IEEE International Conference on Data Mining*. [link](https://doi.org/10.1109/icdm50108.2020.00013) · listed in the repository
- ◆ **Utilizing Game Analytics to Inform and Validate Digital Game-based Assessment with Evidence-centered Game Design: A Case Study.** Chen, Cui and Chu (2020). *International Journal of Artificial Intelligence in Education*. [link](https://doi.org/10.1007/s40593-020-00202-6) · listed in the repository
- ◆ **What Time Is It? Student Modeling Needs to Know.** Mao et al. (2020). *Proceedings of the 13th International Conference on Educational Data Mining*. [link](https://eric.ed.gov/?id=ED608054) · listed in the repository
- ◆ **Towards Suggesting Actionable Interventions for Wheel-Spinning Students.** Mu, Jetten and Brunskill (2020). *Proceedings of the 13th International Conference on Educational Data Mining*. [link](https://eric.ed.gov/?id=ED608061) · listed in the repository
- ◆ **Adapting cognitive diagnosis computerized adaptive testing item selection rules to traditional item response theory.** Sorrel et al. (2020). *PLOS ONE*. [link](https://doi.org/10.1371/journal.pone.0227196) · listed in the repository
- ◆ **New Item Selection Methods for Polytomous Cognitive Diagnosis Computerized Adaptive Testing.** Gao, Wang and Gong (2021). *Journal of Psychological Science*. [link](https://doi.org/10.16719/j.cnki.1671-6981.20210329) · listed in the repository
- ◆ **PAKES: A Reinforcement Learning-Based Personalized Adaptability Knowledge Extraction Strategy for Adaptive Learning Systems.** Islam et al. (2021). *IEEE Access*. [link](https://doi.org/10.1109/ACCESS.2021.3128578) · listed in the repository
- ◆ **Linking Dialogue with Student Modelling to Create an Adaptive Tutoring System for Conceptual Physics.** Katz et al. (2021). *International Journal of Artificial Intelligence in Education*. [link](https://doi.org/10.1007/s40593-020-00226-y) · listed in the repository
- ◆ **Collaborating with Mature English Language Learners to Combine Peer and Automated Feedback: a User-Centered Approach to Designing Writing Support.** Liaqat, Munteanu and Demmans Epp (2021). *International Journal of Artificial Intelligence in Education*. [link](https://doi.org/10.1007/s40593-020-00204-4) · listed in the repository
- ◆ **Improving Accuracy and Usage by Correctly Selecting: The Effects of Model Selection in Cognitive Diagnosis Computerized Adaptive Testing.** Sorrel, Abad and Nájera (2021). *Applied Psychological Measurement*. [link](https://doi.org/10.1177/0146621620977682) · listed in the repository
- ◆ **cdcatR: An R Package for Cognitive Diagnostic Computerized Adaptive Testing.** Sorrel, Nájera and Abad (2021). *Psych*. [link](https://doi.org/10.3390/psych3030028) · listed in the repository
- ◆ **A New Method to Balance Measurement Accuracy and Attribute Coverage in Cognitive Diagnostic Computerized Adaptive Testing.** Sun, Andersson and Xin (2021). *Applied Psychological Measurement*. [link](https://doi.org/10.1177/01466216211040489) · listed in the repository
- ◆ **Educational Question Mining at Scale: Prediction, Analysis and Personalization.** Wang et al. (2021). *Proceedings of the AAAI Conference on Artificial Intelligence*. [link](https://doi.org/10.1609/aaai.v35i17.17846) · listed in the repository
- ◆ **Effects of Algorithmic Transparency in Bayesian Knowledge Tracing on Trust and Perceived Accuracy.** Williamson and Kizilcec (2021). *Proceedings of the 14th International Conference on Educational Data Mining*. [link](https://eric.ed.gov/?id=ED615541) · listed in the repository
- ◆ **How Days Between Tests Impacts Alternate Forms Reliability in Computerized Adaptive Tests.** Wyse (2021). *Educational and Psychological Measurement*. [link](https://doi.org/10.1177/0013164420979656) · listed in the repository
- ◆ **An adaptive Metalearner-based flow: a tool for reducing anxiety and increasing self-regulation.** Jebur, Al-Samarraie and Alzahrani (2022). *User Modeling and User-Adapted Interaction*. [link](https://doi.org/10.1007/s11257-022-09330-1) · listed in the repository
- ◆ **Detecting threshold concepts through Bayesian knowledge tracing: examining research skill development in biological sciences at the doctoral level.** Kang et al. (2022). *Instructional Science*. [link](https://doi.org/10.1007/s11251-022-09578-5) · listed in the repository
- ◆ **Educational Process Mining for Discovering Students' Problem-Solving Ability in Computer Programming Education.** Liu et al. (2022a). *IEEE Transactions on Learning Technologies*. [link](https://doi.org/10.1109/tlt.2022.3216276) · listed in the repository
- ◆ **Modelling Assessment Rubrics through Bayesian Networks: A Pragmatic Approach.** Mangili et al. (2022). *2022 International Conference on Software, Telecommunications and Computer Networks (SoftCOM)*. [link](https://doi.org/10.23919/softcom55329.2022.9911432) · listed in the repository
- ◆ **Simulated computer adaptive testing method choices for ability estimation with empirical evidence.** Oladele, Ndlovu and Spangenberg (2022). *International Journal of Evaluation and Research in Education (IJERE)*. [link](https://doi.org/10.11591/ijere.v11i3.21986) · listed in the repository
- ◆ **Measuring language ability of students with compensatory multidimensional CAT: A post-hoc simulation study.** Ozdemir and Gelbal (2022). *Education and Information Technologies*. [link](https://doi.org/10.1007/s10639-021-10853-0) · listed in the repository
- ◆ **Dynamic Key-Value Memory Networks with Rich Features for Knowledge Tracing.** Sun et al. (2022). *IEEE Transactions on Cybernetics*. [link](https://doi.org/10.1109/tcyb.2021.3051028) · listed in the repository
- ◆ **Adaptive formative assessment system based on computerized adaptive testing and the learning memory cycle for personalized learning.** Yang, Flanagan and Ogata (2022). *Computers and Education: Artificial Intelligence*. [link](https://doi.org/10.1016/j.caeai.2022.100104) · listed in the repository
- ◆ **Balancing Test Accuracy and Security in Computerized Adaptive Testing.** Feng et al. (2023). *Artificial Intelligence in Education (AIED 2023)*. [link](https://doi.org/10.1007/978-3-031-36272-9_60) · listed in the repository
- ◆ **Incorporating test-taking engagement into the item selection algorithm in low-stakes computerized adaptive tests.** Gorgun and Bulut (2023). *Large-scale Assessments in Education*. [link](https://doi.org/10.1186/s40536-023-00177-5) · listed in the repository
- ◆ **A novel computerized adaptive testing framework with decoupled learning selector.** Ma et al. (2023). *Complex & Intelligent Systems*. [link](https://doi.org/10.1007/s40747-023-01019-1) · listed in the repository
- ◆ **Mathematics intelligent tutoring system for learning multiplication and division of fractions based on diagnostic teaching.** Shih et al. (2023). *Education and Information Technologies*. [link](https://doi.org/10.1007/s10639-022-11553-z) · listed in the repository
- ◆ **Investigating the Performance of Item Selection Algorithms in Cognitive Diagnosis Computerized Adaptive Testing.** Aşiret and Ömür Sünbül (2024). *Eğitimde ve Psikolojide Ölçme ve Değerlendirme Dergisi*. [link](https://doi.org/10.21031/epod.1456094) · listed in the repository
- ◆ **Interpretable Knowledge Tracing via Response Influence-based Counterfactual Reasoning.** Cui et al. (2024). *2024 IEEE 40th International Conference on Data Engineering*. [link](https://doi.org/10.1109/icde60146.2024.00090) · listed in the repository
- ◆ **Duration versus Accuracy—What Matters for Computerised Adaptive Testing in Schools?** Ebenbeck et al. (2024). *Journal of Computer Assisted Learning*. [link](https://doi.org/10.1111/jcal.13074) · listed in the repository
- ◆ **Optimizing Educational Assessment: The Practicality of Computer Adaptive Testing (CAT) with an Item Response Theory (IRT) Approach.** Huda et al. (2024). *JOIV: International Journal on Informatics Visualization*. [link](https://doi.org/10.62527/joiv.8.1.2217) · listed in the repository
- ◆ **Using Large Language Models to Diagnose Math Problem-Solving Skills at Scale.** Jin et al. (2024). *Proceedings of the Eleventh ACM Conference on Learning @ Scale*. [link](https://doi.org/10.1145/3657604.3664697) · listed in the repository
- ◆ **Advanced Knowledge Tracing: Incorporating Process Data and Curricula Information via an Attention-Based Framework for Accuracy and Interpretability.** Lu, Tong and Cheng (2024). *Journal of Educational Data Mining*. [link](https://doi.org/10.5281/zenodo.13712553) · listed in the repository
- ◆ **Multidimensional Hybrid Computerized Adaptive Testing Based on Multidimensional Item Response Theory.** Shao et al. (2024). *IEEE Access*. [link](https://doi.org/10.1109/access.2024.3492188) · listed in the repository
- ◆ **SingPAD: A Knowledge Tracing Dataset Based on Music Performance Assessment.** Zhang et al. (2024). *Proceedings of the 17th International Conference on Educational Data Mining*. [link](https://doi.org/10.5281/zenodo.12729828) · listed in the repository
- ◆ **BLCU-ICALL at BEA 2025 Shared Task: Multi-Strategy Evaluation of AI Tutors.** An et al. (2025). *Proceedings of the 20th Workshop on Innovative Use of NLP for Building Educational Applications*. [link](https://doi.org/10.18653/v1/2025.bea-1.84) · listed in the repository
- ◆ **Language Bottleneck Models for Qualitative Knowledge State Modeling.** Berthon and van der Schaar (2025). *arXiv:2506.16982*. [link](https://arxiv.org/abs/2506.16982) · listed in the repository
- ◆ **Data-Driven Peer Recommendation in Higher Education: A Pilot Study on Academic Reading.** Liang et al. (2025). *Australasian Journal of Educational Technology*. [link](https://doi.org/10.14742/ajet.10411) · listed in the repository
- ◆ **A Generative Model for Next-Step Code Prediction toward Proactive Support.** Matsumoto, Shimada and Taniguchi (2025). *Proceedings of the 22nd International Conference on Cognition and Exploratory Learning in the Digital Age*. [link](https://doi.org/10.33965/celda2025_202509l024) · listed in the repository
- ◆ **From Adaptive Testing to Adaptive Learning: An NSF IUSE Project.** Morphew, Mehrabi and Dusen (2025). *2025 ASEE Annual Conference & Exposition*. [link](https://doi.org/10.18260/1-2--55603) · listed in the repository
- ◆ **Ken Utilization Layer: Hebbian Replay Within a Student's Ken for Adaptive Exercise Recommendation.** Kuling and Zitnik (2025). *arXiv:2507.00032*. [link](https://doi.org/10.48550/arxiv.2507.00032) · listed in the repository
- ◆ **Tracing Student Learning Outcome at Historically Black Colleges and Universities via Deep Knowledge Tracing.** Kuo et al. (2025b). *IEEE Access*. [link](https://doi.org/10.1109/access.2025.3557316) · listed in the repository
- ◆ **Improving Student Learning Outcome Tracing at HBCUs Using Tabular Generative AI and Deep Knowledge Tracing.** Kuo et al. (2025a). *IEEE Access*. [link](https://doi.org/10.1109/access.2025.3568171) · listed in the repository
- ◆ **A Fast-Adaptive Cognitive Diagnosis Framework for Computerized Adaptive Testing Systems.** Liu et al. (2025a). *Proceedings of the Thirty-Fourth International Joint Conference on Artificial Intelligence*. [link](https://doi.org/10.24963/ijcai.2025/648) · listed in the repository
- ◆ **Diffusion-Inspired Cold Start with Sufficient Prior in Computerized Adaptive Testing.** Ma et al. (2025a). *Proceedings of the 31st ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD '25)*. [link](https://doi.org/10.1145/3690624.3709317) · listed in the repository
- ◆ **Leveraging RAG with ACP & MCP for Adaptive Intelligent Tutoring.** Modran (2025). *Applied Sciences*. [link](https://doi.org/10.3390/app152111443) · listed in the repository
- ◆ **Designing Visual Explanations and Learner Controls to Engage Adolescents in AI-Supported Exercise Selection.** Ooge et al. (2025). *Proceedings of the 15th International Learning Analytics and Knowledge Conference*. [link](https://doi.org/10.1145/3706468.3706470) · listed in the repository
- ◆ **K-NLPers at BEA 2025 Shared Task: Evaluating the Quality of AI Tutor Responses with GPT-4.1.** Park et al. (2025). *Proceedings of the 20th Workshop on Innovative Use of NLP for Building Educational Applications*. [link](https://doi.org/10.18653/v1/2025.bea-1.90) · listed in the repository
- ◆ **AI-Driven Personalized Learning and Remedial Recommendation Through Knowledge Concept-Centric Evaluation.** Pradeesh et al. (2025). *IEEE Access*. [link](https://doi.org/10.1109/access.2025.3638427) · listed in the repository
- ◆ **NLIP at BEA 2025 Shared Task: Evaluation of Pedagogical Ability of AI Tutors.** Saha, Ganguli and Desarkar (2025). *Proceedings of the 20th Workshop on Innovative Use of NLP for Building Educational Applications*. [link](https://doi.org/10.18653/v1/2025.bea-1.99) · listed in the repository
- ◆ **FEAT: A Preference Feedback Dataset through a Cost-Effective Auto-Generation and Labeling Framework for English AI Tutoring.** Seo et al. (2025). *Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 2: Short Papers)*. [link](https://doi.org/10.18653/v1/2025.acl-short.45) · listed in the repository
- ◆ **Artificial Intelligence-Driven Adaptive Testing: A Psychometric Approach to Personalized Learning in Computer Science Education.** Srikanth (2025). *International Journal of Applied Mathematics*. [link](https://doi.org/10.12732/ijam.v38i9s.779) · listed in the repository
- ◆ **Selective Mixup for Debiasing Question Selection in Computerized Adaptive Testing.** Tian et al. (2025). *Proceedings of the 34th ACM International Conference on Information and Knowledge Management*. [link](https://doi.org/10.1145/3746252.3761121) · listed in the repository
- ◆ **Towards an AI tutor for undergraduate geotechnical engineering: a comparative study of evaluating the efficiency of large language model application programming interfaces.** Tophel et al. (2025). *Discover Computing*. [link](https://doi.org/10.1007/s10791-025-09580-8) · listed in the repository
- ◆ **AlignKT: Explicitly Modeling Knowledge State for Knowledge Tracing with Ideal State Alignment.** Xiao, You and Chen (2025). *2025 IEEE International Conference on Multimedia and Expo*. [link](https://doi.org/10.1109/icme59968.2025.11209278) · listed in the repository
- ◆ **Data Augmentation for Sparse Multidimensional Learning Performance Data Using Generative AI.** Zhang et al. (2025a). *IEEE Transactions on Learning Technologies*. [link](https://doi.org/10.1109/tlt.2025.3526582) · listed in the repository
- ◆ **Development of a Computerized Adaptive Assessment and Learning System for Mathematical Ability Based on Cognitive Diagnosis.** Zhang et al. (2025b). *Journal of Intelligence*. [link](https://doi.org/10.3390/jintelligence13090114) · listed in the repository
- ◆ **A Faculty-Constructed AI Tutor for Personalized Learning and Remediation in a U.S. PharmD Immunology Course: An “In-House” Evaluation of New Learning Technology.** Ashim Malhotra (2026). *Pharmacy*. [link](https://doi.org/10.3390/pharmacy14020059) · listed in the repository
- ◆ **Are Agents Ready to Teach? A Multi-Stage Benchmark for Real-World Teaching Workflows.** Chen et al. (2026a). *Advances in Neural Information Processing Systems 39*. [link](https://doi.org/10.48550/arxiv.2605.14322) · listed in the repository
- ◆ **Evidence-Decision-Feedback: Theory-Driven Adaptive Scaffolding for LLM Agents.** Cohn et al. (2026c). *Artificial Intelligence in Education (AIED 2026)*. [link](https://doi.org/10.1007/978-3-032-29744-0_1) · listed in the repository
- ◆ **A Theory-Guided LLM Pedagogical Agent Supporting Open-Ended STEM+C Learning.** Cohn et al. (2026a). *arXiv:2605.30539*. [link](https://doi.org/10.48550/arxiv.2605.30539) · listed in the repository
- ◆ **Large Language Models as Clinical Tutors: An Exploratory Pilot Study of Feasibility and Acceptability in Automated Clinical Note Evaluation and Student Feedback.** Da Gama et al. (2026). *REMUNOM*. [link](https://doi.org/10.66104/1wjgbn62) · listed in the repository
- ◆ **Do Large Language Models Mentalize When They Teach?** Harootonian et al. (2026). *arXiv:2604.01594*. [link](https://doi.org/10.48550/arxiv.2604.01594) · listed in the repository
- ◆ **Evaluating AI Tutor Interaction with Ambiguous Junior High Mathematics Questions Using Black-Box.** Islam et al. (2026). *RIGGS: Journal of Artificial Intelligence and Digital Business*. [link](https://doi.org/10.31004/riggs.v5i1.6363) · listed in the repository
- ◆ **Auditable Release Control for Pedagogical Leakage in LLM Tutors.** Kadir (2026). *arXiv:2608.00515*. [link](https://arxiv.org/abs/2608.00515) · listed in the repository
- ◆ **A Training-Free Large Reasoning Model-based Knowledge Tracing Framework for Unified Prediction and Prescription.** Lee et al. (2026a). *arXiv:2601.01708*. [link](https://doi.org/10.48550/arxiv.2601.01708) · listed in the repository
- ◆ **EduClaw-Bench: A Long-Horizon Benchmark for Pedagogical LLM Agents with Simulated Learners.** Lee et al. (2026b). *arXiv:2608.03206*. [link](https://doi.org/10.48550/arxiv.2608.03206) · listed in the repository
- ◆ **Deep Computerized Adaptive Testing.** Li, Gibbons and Ročková (2026). *Psychometrika*. [link](https://doi.org/10.1017/psy.2026.10106) · listed in the repository
- ◆ **MetaCLASS: Metacognitive Coaching for Learning with Adaptive Self-regulation Support.** Liu, Baraniuk and Sonkar (2026). *Findings of the Association for Computational Linguistics: EMNLP 2026*. [link](https://doi.org/10.18653/2026.findings-emnlp.2209) · listed in the repository
- ◆ **PBAT: A Profile-based Adaptive Testing Framework Powered by LLMs.** Mishra et al. (2026). *International Journal of Information and Education Technology*. [link](https://doi.org/10.18178/ijiet.2026.16.7.2641) · listed in the repository
- ◆ **Comparative Analysis of Cognitive Diagnostic Models in POMDP-Based Adaptive Testing.** Mubarok and Utomo (2026). *JITK (Jurnal Ilmu Pengetahuan dan Teknologi Komputer)*. [link](https://doi.org/10.33480/jitk.v11i4.7601) · listed in the repository
- ◆ **From Heuristics to Analytics: Forecasting Effort and Progress in Online Learning.** Qiu et al. (2026). *Proceedings of the 19th International Conference on Educational Data Mining*. [link](https://doi.org/10.5281/zenodo.21039912) · listed in the repository
- ◆ **Adaptive Test Model Enhancement Based on Salmon Salar Optimization and Partially Observable Markov Decision Process.** Saputro (2026). *Journal of Applied Data Sciences*. [link](https://doi.org/10.47738/jads.v7i1.1065) · listed in the repository
- ◆ **A Psychometric Framework for Context-Conditional Evaluation of LLM Tutoring in Programming Education.** Shin et al. (2026). *Proceedings of the 19th International Conference on Educational Data Mining*. [link](https://doi.org/10.5281/zenodo.21039780) · listed in the repository
- ◆ **Optimized Skill Mastery Prediction for Adaptive Test Decision-Making.** Wanti et al. (2026). *Journal of Innovation Information Technology and Application (JINITA)*. [link](https://doi.org/10.35970/jinita.v8i1.3171) · listed in the repository
- ◆ **SLOW: Strategic Logical-Inference Open Workspace for Cognitive Adaptation in AI Tutoring.** Wei, Li and Jiang (2026). *Artificial Intelligence in Education (AIED 2026)*. [link](https://doi.org/10.1007/978-3-032-29744-0_40) · listed in the repository
- ◆ **Evaluating Adaptive Personalization of Educational Readings with Simulated Learners.** Woo et al. (2026). *Proceedings of the 21st Workshop on Innovative Use of NLP for Building Educational Applications*. [link](https://doi.org/10.18653/v1/2026.bea-1.63) · listed in the repository
- ◆ **MH-SolKT: Hybrid State-Space and Recurrent Knowledge Tracing for Note-Level Sight-Singing Mastery Prediction.** Xu, Wang and Chen (2026). *IEEE Access*. [link](https://doi.org/10.1109/access.2026.3726069) · listed in the repository
- ◆ **TACT: Taxonomy-Aligned Post-Training for Pedagogically Adaptive English Tutoring.** Yang et al. (2026b). *arXiv:2608.03952*. [link](https://doi.org/10.48550/arxiv.2608.03952) · listed in the repository
- ◆ **Are AI tutors ready for the TCM classroom? A multimodal evaluation of large language models across cognitive levels in Chinese medicine education.** Yang et al. (2026a). *Frontiers in Medicine*. [link](https://doi.org/10.3389/fmed.2026.1893231) · listed in the repository
- ◆ **Confirming Correct, Missing the Rest: LLM Tutoring Agents Struggle Where Feedback Matters Most.** Yasir et al. (2026). *Proceedings of the 21st Workshop on Innovative Use of NLP for Building Educational Applications*. [link](https://doi.org/10.18653/v1/2026.bea-1.56) · listed in the repository
- ◆ **UTCKT: Knowledge Tracing with Uncertainty Perception and Temporal Content Contrast Enhancement.** Zhang et al. (2026). *IEEE Access*. [link](https://doi.org/10.1109/ACCESS.2026.3710569) · listed in the repository
- ◆ **SimPBL: A Multi-Agent Framework for Project-Based Learning.** Zhang-Li et al. (2026). *Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*. [link](https://doi.org/10.18653/v1/2026.acl-long.1512) · listed in the repository
- ◆ **DeepTutor: Towards Agentic Personalized Tutoring.** Zhao et al. (2026). *arXiv:2604.26962*. [link](https://arxiv.org/abs/2604.26962) · listed in the repository
- ◆ **Evaluating Answer Leakage Robustness of LLM Tutors against Adversarial Student Attacks.** Zhao, Knežević and Käser (2026). *Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*. [link](https://doi.org/10.18653/v1/2026.acl-long.1412) · listed in the repository
- ◆ **A GCN and Autoencoder-Based Framework for Fine-Grained Diagnosis of Learners' Cognitive Structures.** Zheng et al. (2026). *Applied Sciences*. [link](https://doi.org/10.3390/app16168072) · listed in the repository
- ◆ **AgentCAT: Simulating Computerized Adaptive Testing via Multi-Agent Large Language Models.** Zhou et al. (2026a). *arXiv:2606.21832*. [link](https://arxiv.org/abs/2606.21832) · listed in the repository
- ◆ **COIVis: Eye-Tracking-Based Visual Exploration of Concept Learning in MOOC Videos.** Zhou et al. (2026b). *IEEE Transactions on Visualization and Computer Graphics*. [link](https://doi.org/10.1109/tvcg.2026.3693055) · listed in the repository
