# Before Bias Becomes an Algorithm, It Begins With Us

## Algorithmic Bias in Substance Use, Opioid Risk Scoring, and Healthcare

**Independent research and evaluation initiative | AQ’S CORNER LLC**  
**Research lead:** Aqueelah Emanuel, Founder & CEO  
**Original article:** November 3, 2026 | **Repository research foundation:** December 29, 2026  
**Status:** v1.0 — research documentation and educational synthetic evaluation

[Read the original AQ’S CORNER article](https://aqscorner.com/2026/11/03/before-bias-becomes-an-algorithm-it-begins-with-us/)

## Executive summary

A score can look objective even when the decisions behind its inputs, labels, and intended outcomes reflect unequal access to care or unexamined assumptions. This independent research project explores how substance use stigma and institutional decisions intersect with healthcare data, opioid-related risk scoring, and consequential automated decision-support systems. Its central concern is not whether every algorithm is biased, but whether an organization can demonstrate that its measurements represent the intended objective, evaluate who may be disadvantaged, and provide meaningful accountability.

The project grew out of Aqueelah Emanuel’s November 2, 2026 attendance at a public health training on stigma and bias in substance use presented by the Cumberland County Department of Public Health in Fayetteville, North Carolina. The published article was an independent reflection and subsequent technology research, not a report produced on behalf of the training organizers. This repository extends that original analysis into a technical evaluation framework, documented evidence, and a transparent educational experiment.

The research connects three complementary areas:

- **Human and institutional decisions:** How assumptions about people living with substance use disorders or in recovery can affect documentation, labels, and subsequent decision-making.
- **Proxy validity and healthcare equity:** How predicting an easier-to-measure variable instead of the actual objective can systematically disadvantage people.
- **Opioid risk-scoring transparency:** How model documentation, independent validation, data limitations, and human oversight matter when clinical decision-support scores influence care.

## Research questions

These questions come directly from the original article and form the organizing principles of the repository.

1. **Are we measuring the right thing?** What is the intended outcome, what does the model actually measure, and what happens when those are not equivalent?
2. **Have we evaluated who might be disadvantaged?** What disparities, missing data, error rates, or contextual differences could be concealed by aggregate performance?
3. **Can people understand and challenge consequential decisions?** Is there meaningful documentation, accountability, review, correction, and escalation when a score affects someone?

## Evidence and case studies

| Evidence | What it contributes | Important boundary |
|---|---|---|
| Obermeyer et al. (2019), *Science* | Published empirical example of healthcare cost as an inadequate proxy for medical need; the authors estimated that correcting the disparity would change the share of Black patients receiving extra assistance from 17.7% to 46.5%. | This was a population-health algorithm, not NarxCare, and not an opioid risk-scoring experiment. |
| Ginther & McNally (2024), *American Journal of Nursing* | Review of substance use stigma and implications for healthcare interactions and clinical documentation. | Does not establish the performance of any particular algorithm. |
| Kabella et al. (2025), *Journal of General Internal Medicine* | Qualitative historical analysis of industry involvement in clinical decision-support development, including NarxCare. | This is not an independent numerical performance test of NarxCare. |
| Wang et al. (2026), *npj Digital Medicine* | Reconstruction of opioid risk-scoring models; reported lower precision and F1 than previously reported benchmarks. | Reconstruction on other datasets is not direct validation of every proprietary deployment. |
| NIST SP 1270 and AI RMF 1.0 | Guidance for examining sources of bias and organizing risk-management work. | The repository's mapping is an independent application of guidance, not a certification or endorsement. |

See [case analyses](research/case-studies.md) and the [source register](research/references.md) for methods, references, limitations, and appropriate interpretation.

## From human assumptions to measurable risk

```mermaid
flowchart TD
  A[Human and institutional decisions] --> B[Data collection and documentation]
  B --> C[Labels, variables and missing records]
  C --> D[Model objective and proxy selection]
  D --> E[Score or recommendation]
  E --> F[Human decision and downstream outcome]
  F --> G[New records and feedback]
  G --> B
  H[Independent evaluation, transparency and human oversight] -.-> C
  H -.-> E
  H -.-> F
```

This conceptual pathway identifies points at which risk can enter a system. It is not a claim that any specific product uses all these mechanisms.

## Repository guide

| File | Purpose |
|---|---|
| [Case studies](research/case-studies.md) | Evidence-grounded discussion of stigma, healthcare proxies, and opioid risk scoring |
| [Reference register](research/references.md) | Original article, scholarly references, source checks and evidence boundaries |
| [Evaluation protocol](methodology/evaluation-protocol.md) | Repeatable evaluation workflow, test design, metrics, and limitations |
| [Assessment framework](methodology/assessment-framework.md) | Three-question governance assessment, evidence requirements, risk register and decision gates |
| [Synthetic data and lab](experiments/README.md) | Data dictionary, instructions, assumptions and interpretation |
| [Synthetic dataset](experiments/synthetic_patients.csv) | Fictional paired records; no patient data |
| [Python evaluator](experiments/evaluate_proxy.py) | Deterministic comparison of two illustrative allocation rules |
| [Test suite](experiments/test_evaluate_proxy.py) | Automated checks of inputs, metrics and counterfactual behavior |
| [Lab results](experiments/results.md) | Observed output and limits of the synthetic demonstration |
| [Change history](CHANGELOG.md) | Project evolution |
| [Rights and usage](LICENSE) | Rights reserved for original repository materials |

## Quick start

The Python lab requires Python 3.9+ and only the standard library. It illustrates proxy choice using deliberately constructed fictional records and arbitrary units. No external API or dataset is accessed.

```sh
python3 experiments/evaluate_proxy.py
python3 -m unittest discover -s experiments -p 'test_*.py' -v
```

Compare the results for each simulated access group and against the synthetic reference label. The lab is about evaluating an abstract allocation rule; it is not a clinical screening, prescribing, diagnosis, triage, or treatment tool.

## Scope and research integrity

This is independent, non-clinical technology research. It does not claim access to NarxCare source code, proprietary scoring logic, patient records, or live clinical systems. It does not reproduce the cited researchers' experiments, estimate real-world group disparities from the synthetic data, or recommend clinical decisions. The educational dataset is intentionally small and constructed to demonstrate a mechanism, not representative of patients or demographic groups. A discussion of potential risk is not a finding of misconduct or a statement that every deployment exhibits the same failure.

The November article, peer-reviewed research, NIST guidance, and original synthetic demonstration are distinct evidence types. Future work may investigate documentation bias and missingness, threshold sensitivity, and an assessment application; these are proposed directions, not completed clinical validation.

## Roadmap

- [x] Preserve the original research article and date; establish reciprocal links.
- [x] Document literature, problem scope, evaluation methodology and evidence requirements.
- [x] Build a deterministic, synthetic demonstration of proxy selection and subgroup impact.
- [ ] Extend the toy evaluation to missingness, documentation context, and threshold sensitivity.
- [ ] Develop a structured technology bias assessment application.
- [ ] Seek interdisciplinary feedback before expanding beyond educational simulations.

**Citation:** Emanuel, A. (2026, November 3). *Before Bias Becomes an Algorithm, It Begins With Us*. AQ’S CORNER LLC. [Original article](https://aqscorner.com/2026/11/03/before-bias-becomes-an-algorithm-it-begins-with-us/). Research repository foundation dated December 29, 2026.

© 2026 AQ’S CORNER LLC. All rights reserved. Third-party works retain their own rights and attribution.
