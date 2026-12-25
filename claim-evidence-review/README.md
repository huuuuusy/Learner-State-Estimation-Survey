# Claim–evidence review

Six questions for reading one study of learner state estimation, or for reporting your own. They follow Section 7.1 and
Table 5 of the survey: a claim about what a learner knows calls for its meaning, the observations, and the inference to
be aligned.

**Usage.** Work through the six questions, then fill in the table under [Result](#result), one table per claim; later
tables can point back to the first for shared evidence. Give the place in the source for every entry; where the source is
silent, write “not reported” and leave the place as “—”. The table can go into an
appendix as it stands. There is no score: studies ask different questions, and an empty cell shows what is still open.
To run the review with an AI assistant, see [With an assistant](#with-an-assistant). A filled-in table:
[one algebra tutor, three models](example-algebra-tutor.md).

## The six questions

### 1. What is claimed about the learner?

- [ ] Quote what the study says its estimate, diagnosis, or display is about.
- [ ] Record the knowledge content and level of detail (a skill, a misconception, overall ability).
- [ ] Record the time it refers to, and the conditions of application: with or without help, after a delay, on new tasks.
- [ ] Separate this from claims about the model (it predicts well) and about the system (learners gain).
- [ ] If the study uses an estimate to make decisions without claiming that it is right, write “no explicit claim” and
      record what the estimate is taken to mean.
- [ ] If the study compares judges, such as teachers or LLMs, the claim is the diagnosis they assign: record its
      categories and how they are defined.

### 2. How did the evidence come about?

- [ ] Who chose the tasks: designers in advance, teachers, learners, or the system from its own estimate?
- [ ] What was recorded: responses, attempts, timing, hints, teaching between responses?
- [ ] How are hints and repeated attempts coded? Some releases score a hint request as an incorrect response.
- [ ] What did preprocessing drop, merge, or split?
- [ ] If the system acts on its estimates, does the record link each estimate to its time, the action that followed, and
      later observations? Without this, a change in knowledge is hard to separate from a correction of the estimate.

### 3. Can the observations tell competing accounts of knowledge apart? (question *a*)

- [ ] Name at least one rival account of the same responses: a guess, a hint, a different missing skill.
- [ ] Look for a direct check: validation of the Q-matrix or skill model, an identifiability result, the accuracy of
      mastery classification, or a consistency check (do identical responses receive the same estimate?). Note also
      whether the tasks were designed so that the rivals predict different responses.
- [ ] Note what the check assumes. Most hold only if the assumed model does.

### 4. Do the estimates keep their intended meaning after fitting? (question *b*)

- [ ] Find where the study states what its parameters, states, or categories mean. If it states none, as with many learned
      representations, record “no meaning stated”; there is nothing yet to check.
- [ ] Look for a direct check: fitted values against the range their meaning allows, or behavior when the
      specification is wrong.

### 5. Does the inference account for the conditions of observation? (question *c*)

- [ ] Compare the conditions recorded under question 2 with what the model receives.
- [ ] If assistance, teaching, or item selection enters the model, ask how that part was checked. Better prediction shows
      that the information is useful, not that an assisted response is read correctly.

### 6. What was checked, and how far does it reach?

- [ ] List every check, with the data it used.
- [ ] Match each check to the claim it can support, with the table below.
- [ ] Look for a *reference*: an observation neither selected on an estimate of the learner nor used to fit or update the
      estimate being examined (Section 3.2). Does it match the content, time, and conditions of the claim? Expert labels of
      the same responses give judges a common standard (Section 6.2), but add no new observation of the learner.
- [ ] State the gap: what evidence would the claim still need?

## What each check can support

| Check | Can support | Leaves open |
|---|---|---|
| Response prediction (AUC, RMSE, calibration) | Forecasts of responses under that protocol | Whether the state behind the forecast is right, or means what it is said to mean |
| Model fit; classification accuracy | How closely the model reproduces the responses; how accurately it would classify learners if it holds | Whether the specified skills capture what learners know |
| Agreement with labels | The model finds the behaviors or categories the labels define | What those labels say about knowledge |
| Recovery of simulated states | The estimator works under the assumptions that generated the data | Whether real responses follow those assumptions |
| Correlation with an outside test | How well estimates reflect differences across learners | Whether one learner's estimate is right; that needs a reference matched in content, time, and conditions |
| Items set aside at random during use | The estimates, in aggregate, against answers the estimator did not choose (Section 7.2) | Whether one learner's estimate is right |
| Ratings of tutoring responses | The quality of the help, or of the diagnosis it conveys | A diagnosis the response does not show |
| Use of a displayed estimate | How learners and teachers monitor and act on it | Whether the displayed estimate is right |
| Learning outcomes in a trial | The tutoring, or the strategy that was compared | The accuracy of the estimates behind it |
| Direct checks of *a* and *b* | The property that was tested, under the assumed model | An individual learner's estimate at a given time |

Examples of each: [Examples of each check](../tables/README.md#examples-of-each-check) and Figure 7 of the survey.

## Result

One table per claim. For *a*, *b*, and *c*, “checked” takes one of four entries: *directly*; *only through* (name the usual check); *not
reported*; *not applicable* (say why).

| | Entry | Place in the source |
|---|---|---|
| Claim about the learner | | |
| Content, level of detail, time, conditions | | |
| Data | | |
| Who chose the tasks | | |
| What was recorded | | |
| Help, teaching, and how they are coded | | |
| Preprocessing | | |
| *a* Competing accounts told apart: checked | | |
| *b* Intended meaning kept: checked | | |
| *c* Conditions accounted for: checked | | |
| Checks used, and what each supports (one row per check) | | |
| Reference for the estimate | | |
| Gap: evidence the claim still needs | | |

Close with one sentence: *The evidence supports … ; it does not yet show … .*

## Common misreadings

- **Higher AUC read as better estimates of knowledge.** *Why:* models with similar forecasts can differ in what
  their parameters mean and in the decisions they lead to ([Rollinson and Brunskill 2015](https://educationaldatamining.org/EDM2015/proceedings/full179-186.pdf)).
- **AUC compared across papers.** *Why:* predicting a multi-skill question one skill at a time can leak its answer. On the two of
  four datasets with the most skills per question, this raised AUC by more than AKT gains over DKT (Section 6.1; [pyKT](https://doi.org/10.52202/068431-1347)).
- **`correct = 0` read as a wrong answer.** *Why:* ASSISTments and KDD Cup 2010 code a hint request the same way
  ([Schmucker et al. 2022](https://doi.org/10.5281/zenodo.6450190)).
- **A correlation across learners read as accuracy for one learner.** *Why:* estimates can rank learners well and still
  be wrong about a given learner, skill, or moment.
- **A learning gain credited to the diagnosis.** *Why:* most trials vary the whole tutor, not the estimate inside it.
- **“Not reported” read as “wrong”.** *Why:* a missing check says what is unknown, nothing more.

## With an assistant

[`SKILL.md`](SKILL.md) gives an AI assistant the same six questions and the rules for filling in the table. Copy this
folder into your assistant's skills folder, or attach `SKILL.md` and this page with the paper and ask for a claim–evidence review.
Check the quoted places yourself before using the table: assistants can misplace or misread them.
