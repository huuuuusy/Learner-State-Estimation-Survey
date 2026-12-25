# Example: one algebra tutor, three models

Joseph Rollinson and Emma Brunskill. 2015. [From Predictive Models to Instructional Policies](https://educationaldatamining.org/EDM2015/proceedings/full179-186.pdf).
In *Proceedings of the 8th International Conference on Educational Data Mining*, 179–186.

The survey introduces this study in Section 1. One set of logs separates three things that are often read as one:
forecasts, the meaning of parameters, and the decisions that follow. The paper is about when to stop practice; the review
asks what its evidence says about learners' knowledge. The paper calls performance factors analysis PFM.

| | Entry | Place in the source |
|---|---|---|
| Claim about the learner | No explicit claim that the estimates are right for given learners. BKT's state is read as mastery of a skill, and its guess and slip as probabilities of answering correctly without mastery and incorrectly with it | Sec. 2.1, p. 180 |
| Content, level of detail, time, conditions | One skill at a time, mastered or not, updated after each response; no forgetting. Performance after a delay or on new tasks: not reported | Sec. 2.1, p. 180; Sec. 5.2, p. 182 |
| Data | Algebra I 2008–2009 logs of Carnegie Learning's tutors (KDD Cup 2010): 3,292 students, 505 skills, 421,991 sequences | Sec. 5.2, p. 182 |
| Who chose the tasks | Not reported | — |
| What was recorded | Steps within problems, tagged with skills and used as sequences of correct and incorrect responses | Sec. 2.1, p. 180; Sec. 5.2, p. 182 |
| Help, teaching, and how they are coded | Not reported for these data. Other interactions, such as “tells” and worked examples, are left to future work | Sec. 8, p. 186 |
| Preprocessing | Rows with missing data and skills with fewer than 50 sequences removed; a step tagged with several skills counted once for each; skills are those of the SubSkills model | Sec. 5.2, p. 182 |
| *a* Competing accounts told apart: checked | Not reported. The skill model is taken as given | Sec. 5.2, p. 182 |
| *b* Intended meaning kept: checked | *Directly*, for BKT's parameters: guess and slip were both at most .5, the authors' criterion for meaningful parameters, for 218 skills and not for 283. The main results also held for BKT models fitted only over meaningful values. No such check for PFM and AFM | Sec. 5.4 and footnote 3, p. 183 |
| *c* Conditions accounted for: checked | Not reported | — |
| Checks used, and what each supports | Prediction in five folds: RMSE .353–.366 (BKT), .364–.369 (PFM), .368–.374 (AFM). Supports similar forecasts on these logs | Table 2, p. 183 |
| | Two stopping rules based on BKT: the practice they expect correlates at .95 for skills with meaningful parameters and at .55 for the rest. Supports that the two rules agree less where parameters lose their meaning (reviewer's reading) | Sec. 5.4, p. 183 |
| | One stopping rule on three models: it stops at once on 31 (6%), 130 (26%), and 295 (59%) skills for BKT, PFM, and AFM. Supports that similar forecasts can lead to different decisions | Sec. 5.5, p. 184 |
| Reference for the estimate | None. Held-out responses test prediction only, and the expected amount of practice is computed from the fitted models without student data | Sec. 5.1–5.2, p. 182 |
| Gap: evidence the claim still needs | Whether learners judged to need no more practice can solve problems on the skill without help. To evaluate stopping rules, the authors propose a trial that stops students after different amounts of practice and compares pretests and posttests; they also note that only one dataset was used | Sec. 8, p. 186 |

**In one sentence.** The evidence supports that models with similar forecasts can differ in what their parameters mean and
in the practice they would assign; it does not yet show which model, if any, is right about a given learner.

*Reviewer's reading.* The counts with and without meaningful parameters add up to 501 skills, against 505 in the data
section; the paper does not explain the difference. Another study reports that KDD Cup 2010 data code hint requests as
incorrect responses ([Schmucker et al. 2022](https://doi.org/10.5281/zenodo.6450190)), which bears on question *c*, but
this paper does not say how it treated them.
