# Evaluation protocol v1.0

## Purpose and unit of analysis

Evaluate the fit between an automated decision-support system's purpose, actual measured variables, and downstream impacts. An evaluation may examine a model, rule-based score, data pipeline, UI, or human workflow; identify which component is tested before interpreting results. This protocol is a governance and software-evaluation approach, not a medical standard or treatment recommendation.

## Prerequisites

Record system and model version, data sources and time windows, intended users, output definitions, intended action, target population, setting, outcome/reference definition, known exclusions, decision threshold, reviewer authority, and change history. Define what constitutes an error in the specific decision task before measuring it. Obtain appropriate organizational authorization, privacy review, clinical expertise and ethics oversight for any real-world evaluation. Never submit identifiable health records to this public repository.

## Evaluation stages

1. **Frame the intended objective.** Describe the decision and intended benefit. Identify adverse outcomes of false positives, false negatives and inappropriate use. Document who chose the objective and why.
2. **Inspect the data and measurement chain.** Map every feature and label to its origin, units, missingness, access limitations and potential proxy relationships. Determine whether the target measures the objective or merely correlates with it. Document alternative measurements and safeguards.
3. **Design matched and subgroup tests.** Use authorized representative data when available and independently justified reference labels. In synthetic testing, explicitly declare artificial assumptions. Compare matched records with a single varied factor; split subgroup comparisons by relevant context only with lawful, appropriate access and adequate sample sizes.
4. **Define metrics and acceptance criteria before running.** Select metrics that reflect the objective and the consequences of errors; determine minimum subgroup denominators, uncertainty reporting and escalation thresholds with accountable subject-matter experts. No universal numeric fairness threshold is asserted by this repository.
5. **Execute and preserve evidence.** Capture input fixture version, model/rule version, threshold, code revision, environment, actual output, denominator, metric definitions, and deviations. Repeat when applicable; do not silently discard negative findings.
6. **Analyze and challenge.** Compare proxy-target performance with reference-outcome performance, inspect differences in selection and error rates, scrutinize missing records, and seek alternative explanations. Report uncertainty and limits of causal inference.
7. **Assess governance.** Test whether reviewers can explain outputs, identify inadequate data, escalate unexpected differences, document decisions, and correct errors. Require a responsible owner to accept residual risk and schedule retesting.

## Measures

For a binary educational label Y and binary decision D, report TP (Y=1,D=1), FP (Y=0,D=1), TN (Y=0,D=0), FN (Y=1,D=0). Selection rate = (TP+FP)/N. Recall/TPR = TP/(TP+FN). False-positive rate = FP/(FP+TN). Precision = TP/(TP+FP). F1 = 2TP/(2TP+FP+FN). Return undefined when the denominator is zero, not a misleading zero. Subgroup gaps are differences of comparable rates (percentage points); always identify direction and denominator. Different base rates, reference-label bias, small samples and unequal data coverage can make comparisons misleading. A metric gap alone does not establish causation or unlawful discrimination.

## Test matrix

| ID | Test | Input/control | Evidence / interpretation | State |
|---|---|---|---|---|
| P-01 | Proxy target mismatch | Matched synthetic groups, equal abstract reference labels | Compare confusion matrices against reference labels | Implemented and executed in synthetic lab |
| P-02 | Subgroup disparity | Same decision threshold, group-level denominators | Compare selection, TPR, FPR, precision | Implemented and executed in synthetic lab |
| P-03 | Matched pair consistency | Same need, different synthetic spending | Count paired decision disagreement | Implemented and executed in synthetic lab |
| D-01 | Documentation sensitivity | Fictional matched narratives differing only in irrelevant wording | Investigate output changes and context handling | Proposed; not run |
| D-02 | Missingness and stale records | Simulated deletion or aging of nonessential fields | Assess coverage, abstention, error and review | Proposed; not run |
| V-01 | External validity | Authorized independent validation set, comparable task and version | Compare performance with uncertainty, check selection bias | Proposed; requires appropriate authorization and expertise |
| G-01 | Explainability and review | Fictional challenge to a score | Verify reason, evidence trail, correction and human escalation | Proposed; not run |

## Evidence record template

| Field | Record |
|---|---|
| Evaluation ID/date/owner | |
| System, version and decision scope | |
| Hypothesis and source ID | |
| Input provenance and limitations | |
| Expected behavior and justification | |
| Code/fixture/threshold version | |
| Actual results, metrics and denominators | |
| Exceptions, reviewer and disposition | |
| Mitigation, retest and follow-up owner | |

A result is observed only once executed and documented. For the toy lab, results are arithmetic properties of the fixture; they are not estimates of clinical validity or real-world bias.
