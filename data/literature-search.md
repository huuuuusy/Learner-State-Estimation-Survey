# Literature search

Section 1.2 of the survey summarizes how the literature was collected. This file gives the queries.

Four sources were searched for work published from January 2015 to August 2026: IEEE Xplore, the ACM Digital Library, and ERIC on 31 August 2026, and OpenAlex on 1 September 2026. Google Scholar searches on 1 September 2026, citation tracing, and targeted searches added further work. Each of IEEE Xplore, the ACM Digital Library, and ERIC was searched with the same five query families (P1 to P5), run separately, and the results were merged and deduplicated. The counts in Figure 1 come from separate per-task OpenAlex queries, listed in [`trend-openalex.json`](trend-openalex.json).

## Query families P1 to P5 (IEEE Xplore form)

Field: Abstract, via Command Search. Filters: publication year 2015–2026; journals and conferences.

**P1-diagnostic-validity-action**

```
(("Abstract":"learner model*" OR "Abstract":"student model*" OR "Abstract":"knowledge tracing" OR "Abstract":"knowledge state*" OR "Abstract":"learner state*" OR "Abstract":"student state*" OR "Abstract":"cognitive diagnos*" OR "Abstract":"computerized adaptive test*" OR "Abstract":"computerised adaptive test*" OR "Abstract":"adaptive assessment*") AND ("Abstract":"diagnostic valid*" OR "Abstract":"construct valid*" OR "Abstract":calibrat* OR "Abstract":"uncertainty" OR "Abstract":"expert agreement" OR "Abstract":"expert annotation" OR "Abstract":"transfer validation" OR "Abstract":"cross-domain" OR "Abstract":counterfactual* OR "Abstract":intervention* OR "Abstract":"item selection" OR "Abstract":"question selection" OR "Abstract":"information gain" OR "Abstract":"diagnostic feedback" OR "Abstract":"error identification" OR "Abstract":"error localization" OR "Abstract":"state correction" OR "Abstract":"learner control" OR "Abstract":"behavioral test*" OR "Abstract":"black-box test*" OR "Abstract":"model behavior*")) AND ("Abstract":education* OR "Abstract":learner* OR "Abstract":"student learning" OR "Abstract":"student performance" OR "Abstract":"intelligent tutor*" OR "Abstract":"intelligent tutoring system*" OR "Abstract":"adaptive learning" OR "Abstract":"educational assessment*" OR "Abstract":"online learning")
```

**P2-process-evidence-state**

```
("Abstract":"educational process mining" OR "Abstract":"learning process mining" OR "Abstract":"student process data" OR "Abstract":"learner process data" OR "Abstract":"problem-solving process*" OR "Abstract":"problem solving process*" OR "Abstract":"intermediate solution*" OR "Abstract":"solution step*" OR "Abstract":"reasoning trace*" OR "Abstract":"learning trace*" OR "Abstract":"help seeking" OR "Abstract":"help-seeking" OR "Abstract":"multimodal learning analytics" OR "Abstract":"eye tracking" OR "Abstract":"physiological signal*" OR "Abstract":"learning dialogue*") AND ("Abstract":"knowledge state*" OR "Abstract":"state of learner knowledge" OR "Abstract":"learner knowledge" OR "Abstract":"knowledge level*" OR "Abstract":mastery OR "Abstract":proficiency OR "Abstract":misconception* OR "Abstract":"error pattern*" OR "Abstract":metacognit* OR "Abstract":"help need*" OR "Abstract":"cognitive state*") AND ("Abstract":education* OR "Abstract":student* OR "Abstract":learner* OR "Abstract":"intelligent tutor*" OR "Abstract":"adaptive learning" OR "Abstract":"educational assessment*" OR "Abstract":"online learning") AND ("Abstract":"machine learning" OR "Abstract":"deep learning" OR "Abstract":neural* OR "Abstract":transformer* OR "Abstract":algorithm* OR "Abstract":classifier* OR "Abstract":"process mining" OR "Abstract":"learning analytics" OR "Abstract":"knowledge tracing" OR "Abstract":"cognitive diagnos*" OR "Abstract":bayesian* OR "Abstract":"hidden Markov")
```

**P3-active-probe-update**

```
("Abstract":"learner model*" OR "Abstract":"student model*" OR "Abstract":"knowledge tracing" OR "Abstract":"cognitive diagnos*" OR "Abstract":"knowledge state*" OR "Abstract":"learner state*" OR "Abstract":"student state*" OR "Abstract":"adaptive assessment*" OR "Abstract":"computerized adaptive test*" OR "Abstract":"computerised adaptive test*") AND ("Abstract":"item selection" OR "Abstract":"question selection" OR "Abstract":"selection strateg*" OR "Abstract":"information gain" OR "Abstract":"adaptive test*" OR "Abstract":probe* OR "Abstract":intervention* OR "Abstract":counterfactual* OR "Abstract":"state correction" OR "Abstract":"learner control") AND ("Abstract":education* OR "Abstract":student* OR "Abstract":learner* OR "Abstract":"intelligent tutor*" OR "Abstract":"adaptive learning" OR "Abstract":"educational assessment*" OR "Abstract":"online learning")
```

**P4-ai-tutor-explicit-diagnosis**

```
(("Abstract":"AI tutor*" OR "Abstract":"intelligent tutor*" OR "Abstract":"intelligent tutoring system*" OR "Abstract":"LLM tutor*" OR "Abstract":"large language model*" OR "Abstract":"conversational tutor*" OR "Abstract":"conversational agent*" OR "Abstract":"pedagogical agent*") AND ("Abstract":"learner state*" OR "Abstract":"student state*" OR "Abstract":"knowledge state*" OR "Abstract":"misconception diagnos*" OR "Abstract":"learner diagnos*" OR "Abstract":"student diagnos*" OR "Abstract":"cognitive diagnos*" OR "Abstract":"diagnostic feedback" OR "Abstract":"diagnostic of" OR "Abstract":"diagnosis of")) AND ("Abstract":education* OR "Abstract":learner* OR "Abstract":"student learning" OR "Abstract":"student performance" OR "Abstract":"intelligent tutor*" OR "Abstract":"adaptive learning" OR "Abstract":"educational assessment*" OR "Abstract":"online learning")
```

**P5-inspection-correction**

```
(("Abstract":"open learner model*" OR "Abstract":"open student model*" OR "Abstract":"negotiated learner model*" OR "Abstract":"inspectable learner model*") OR (("Abstract":"teacher in the loop" OR "Abstract":"teacher-in-the-loop" OR "Abstract":"human in the loop" OR "Abstract":"human-in-the-loop") AND ("Abstract":"learner state*" OR "Abstract":"student state*" OR "Abstract":"knowledge state*" OR "Abstract":"student model*" OR "Abstract":"learner model*" OR "Abstract":"cognitive diagnos*"))) AND ("Abstract":feedback OR "Abstract":correct* OR "Abstract":revis* OR "Abstract":uncertainty OR "Abstract":disagreement OR "Abstract":inspect* OR "Abstract":explain*)
```

## ACM Digital Library

The same five expressions without the IEEE field prefix, in Advanced Search within Abstract (ACM Full-Text collection); 2015–2026; research articles and proceedings papers, with reviews kept for comparison. P5 was run as a bounded search on exact word forms.

## ERIC

The same five expressions with each IEEE field prefix replaced by `description:`, through the official ERIC API, with `publicationdateyear:[2015 TO 2026] AND peerreviewed:T AND language:English` and publication types Journal Articles, Speeches/Meeting Papers, Reports - Research, or Information Analyses.

## OpenAlex

OpenAlex query language, publication dates 2015-01-01 to 2026-08-28; record types article, conference-paper, review; English-language works. These three families cover prior reviews, evaluations of AI tutors, and active assessment across publishers.

**C1a-review-map**

```
works where ((title has (stemmed "learner model" or stemmed "student model" or stemmed "knowledge tracing" or stemmed "cognitive diagnosis" or stemmed "adaptive assessment" or stemmed "computerized adaptive test" or stemmed "multimodal learning analytics") and title has (review or survey or synthesis)) or (title has (stemmed "learner model") and title/abstract has ("SLR"))) and year >= (2015) and year <= (2026) and type is (article or conference-paper or review)
```

**C1b-ai-tutor-evaluation**

```
works where (title has (stemmed "AI tutor" or stemmed "LLM tutor" or stemmed "LLM tutoring") or (title has (stemmed "large language model") and title has (tutor or tutoring))) and title has (evaluation or taxonomy or benchmark or feedback or "diagnos*") and year >= (2018) and year <= (2026) and type is (article or conference-paper or review)
```

**C1c-active-assessment**

```
works where title has (stemmed "adaptive test" or stemmed "item selection" or stemmed "question selection") and title/abstract has (stemmed "cognitive diagnosis" or stemmed "knowledge tracing" or stemmed "learner state" or stemmed "student knowledge" or stemmed "online education" or stemmed "adaptive learning" or stemmed "educational assessment") and year >= (2015) and year <= (2026) and type is (article or conference-paper or review)
```

## Google Scholar (supplement)

**GS-S1-diagnostic-learner-state** (years 2015–2026)

```
"learner state" diagnosis process evidence educational AI
```

**GS-S2-active-question-selection** (years 2015–2026)

```
"knowledge tracing" "information gain" "question selection"
```
