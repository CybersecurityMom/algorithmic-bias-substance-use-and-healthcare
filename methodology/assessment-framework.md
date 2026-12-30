# Three-question algorithmic accountability assessment

This is an original AQ’S CORNER research framework extending the three questions in the November 3 article. It is a proposed review tool, not a validated clinical instrument, a compliance certification, or a product rating.

## 1. Are we measuring the right thing?

- Define the decision objective in plain language; contrast it with the technical target, feature, score and operational action.
- Require provenance and measurement rationale for each material proxy or label. Identify how access, reporting practices, historical decisions and missing data could influence it.
- Compare against an independently justified reference outcome where feasible; assess tradeoffs if the objective cannot be observed directly.
- Evidence: requirements, data dictionary, lineage, model documentation, validation protocol, feature/label rationale, and review sign-off.

## 2. Have we evaluated who might be disadvantaged?

- Identify potentially affected populations and scenarios, including people seeking care or in recovery; avoid treating substance use history as automatic evidence of a particular present condition.
- Evaluate relevant groups with sufficient data and authorization. Review selection and error rates, missingness, uncertainty and intersectional limitations.
- Examine whether data reflect differences in opportunity, reporting or care access rather than the intended construct.
- Evidence: subgroup definitions, denominators, reproducible metrics, missingness analysis, external validation, matched-case tests and mitigation/retest records.

## 3. Can people understand and challenge consequential decisions?

- Identify who owns the decision and what a score means, does not mean, and is permitted to influence.
- Provide documentation in accessible language, version information, uncertainty and an appropriate process for review or correction.
- Test for automation overreliance, inappropriate use, escalation delays and the ability to record justified exceptions.
- Evidence: system documentation, workflow and role matrix, explanation examples, escalation procedures, reviewer records, change approvals and incident process.

## Assessment status rubric

Apply independently to each question. Do not average scores into a false claim of safety.

| Status | Meaning |
|---|---|
| Unknown | Required evidence not available; uncertainty is not proof of bias or safety |
| Gap identified | Specific evidence or control is inadequate, with rationale recorded |
| Partial evidence | Some supporting evidence exists; significant limitations remain |
| Evidence reviewed | Specified evidence supports the limited assessed claim; record scope and residual risk |
| Not applicable | Document why the question or subtest is outside the defined use |

Record evidence references, rationale, limitations, owner and retest date. Escalate unresolved consequential gaps before relying on a system. This framework does not decide anyone's eligibility or treatment.

## Example risk register (illustrative scenarios, not observed product findings)

| ID | Potential risk | Example detection | Candidate control | Evidence owner (example) |
|---|---|---|---|---|
| RISK-01 | Proxy does not represent the intended benefit | Target/reference divergence by subgroup | Revisit target and validate alternative measurement | Product and evaluation leads |
| RISK-02 | Context stripped from a stigmatizing record | Matched fictional text sensitivity test | Provenance, correction and contextual review | Data steward |
| RISK-03 | Incomplete data coverage | Missingness and error analysis | Document coverage; authorized independent evaluation | Data and evaluation leads |
| RISK-04 | Unclear validation or version change | Missing or incompatible evidence | Versioned documentation and retest gate | Model owner |
| RISK-05 | Automated score treated as decisive | Workflow challenge exercise | Meaningful review, escalation and documented rationale | Workflow owner |
| RISK-06 | Sensitive information exposed during testing | Data handling and access review | Synthetic fixtures; approved environment; least privilege | Privacy/security lead |

Actual severity and residual risk require context, likelihood, impact and accountable review. No severity ratings are assigned to named systems here.

## Conceptual alignment with NIST AI RMF 1.0

| Function | Application |
|---|---|
| GOVERN | Assign decision owners; document evidence, oversight, policy, accountability and risk tolerance |
| MAP | Establish system purpose, context, affected groups, assumptions and foreseeable impacts |
| MEASURE | Test proxy validity, data coverage, errors, subgroup performance, uncertainty and review workflows |
| MANAGE | Prioritize mitigation, escalation, retesting, monitoring and residual-risk decisions |

See [references](../research/references.md) R6–R7. This is a high-level independent mapping, not a formal NIST conformity assessment. The same methods can inform non-generative automated decision systems without labeling every scoring tool as generative AI.
