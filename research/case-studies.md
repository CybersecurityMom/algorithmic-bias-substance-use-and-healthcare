# Research case analyses

These analyses extend the original [November 3, 2026 article](https://aqscorner.com/2026/11/03/before-bias-becomes-an-algorithm-it-begins-with-us/). Sources are identified by IDs in the [reference register](references.md). They are a focused narrative synthesis, not a systematic review, clinical trial, or product audit.

## A. Substance use stigma and the origin of a data point

**Context:** The public health training that prompted the original article included a fictional care scenario in which a person's history of recovery affected how staff interpreted new symptoms. The article uses the scenario to raise a technical question: how might a subjective interpretation become a durable record that influences later decisions? Ginther and McNally [R2] discuss the consequences of stigma in care, including the significance of language in documentation.

**Potential mechanism (hypothesis):** An unverified characterization may be recorded as if it were an observed fact. If a downstream system uses the record without context, a prior judgment can become a feature, training label, eligibility rule, or cue to a human reviewer. Missing corrections or incomplete histories may compound the risk. This is a plausible pathway, not proof that any named model collects or uses such a field.

**Questions to evaluate:** Who authored the record? Is its provenance available? Does it distinguish reported history, observation, and inference? Can patients and authorized reviewers correct factual errors? Are context and uncertainty preserved? If irrelevant language changes a model's output, can reviewers explain why?

**Evidence boundary:** This case is not a real patient record; no training materials are reproduced. The review supplies public health context, not quantitative evidence of a particular algorithm's discrimination.

## B. Population-health spending as a proxy

**Source:** Obermeyer et al. (2019) [R3].

**Problem:** Identify patients likely to benefit from additional health support. The study examined a widely used commercial algorithm whose prediction target was healthcare expenditure, not illness itself.

**Published result:** At comparable assigned scores, Black patients exhibited greater illness burden than White patients. The authors attributed the disparity to the mismatch between spending and need in a setting of unequal access; they estimated that remedying it would raise the Black share of patients receiving additional assistance from 17.7% to 46.5%.

**Evaluation implication:** A model may be accurate against its chosen proxy while performing poorly against its intended social objective. Examine target validity before optimizing predictive metrics. Review the relationship between the target and the intended outcome within affected populations, not just overall.

**Boundary:** This was a distinct population-health allocation model. The published percentages belong to that study, not to AQ’S CORNER, NarxCare, or any opioid-scoring product. The repository's synthetic lab illustrates an abstract proxy mismatch, without replicating the study or assigning fictional access groups to real racial groups.

## C. NarxCare and opioid-related decision support

**Context:** NarxCare is a proprietary prescription-related clinical decision-support system associated with Prescription Drug Monitoring Programs (PDMPs). Distinguish prescription-monitoring inputs, risk-scoring outputs, and the clinician or institutional decision made after viewing them. Do not conflate a score with a diagnosis or assume the system is generative AI.

### C1. Development, incentives and governance

Kabella et al. (2025) [R4] conducted a qualitative analysis of archived industry documents and other records regarding decision-support tools in pain management. Their research investigated how pharmaceutical industry involvement shaped the development and implementation of such tools, including NarxCare.

**Evaluation implication:** Document the objectives selected by a system's developers and purchasers, the parties influencing those objectives, and the evidence supporting their validity. Ask for independent validation and disclose relevant conflicts. Do not reduce governance to a numerical accuracy score.

**Boundary:** This historical and qualitative work is not a direct test of deployment-level model precision or individual clinical outcomes.

### C2. Reconstruction and validation transparency

Wang et al. (2026) [R5] reconstructed opioid risk-scoring models using disclosed technical information and separate PDMP and claims data sources. Across their reconstructions, precision ranged from 0.01 to 0.32 compared with a reported benchmark of 0.75; F1 ranged from 0.02 to 0.39 compared with 0.65. These metrics depend on dataset composition, labels, decision thresholds and reconstruction fidelity.

**Evaluation implication:** Request versioned specifications, population definitions, validation data provenance, outcome definitions, thresholds, subgroup results, uncertainty estimates, missingness analysis and independent replication procedures. Assess whether comparisons actually use the same tasks, populations, definitions, and time horizons.

**Boundary:** These were reconstructed models, not direct tests of every proprietary NarxCare deployment. Their findings raise important questions about reproducibility and external validity, but they do not establish that all deployed versions perform at those rates, that any particular patient was harmed, or that the reported differences have the same cause as the 2019 spending-proxy case.

## D. Cross-case synthesis

| Mechanism | Candidate evidence | What would constitute a test? |
|---|---|---|
| Stigmatizing documentation | Record provenance, correction history, labeling guidance | Compare otherwise equivalent fictional inputs while varying only irrelevant phrasing; investigate unexpected differences |
| Proxy mismatch | Design objectives, target definition, access patterns | Compare performance against both the chosen proxy and an independently justified reference outcome |
| Unequal data coverage | Missingness and representation by group | Measure coverage and error rates on appropriately authorized data; inspect denominator and uncertainty |
| Limited external validity | Versioned model and validation records | Independently evaluate under comparable definitions across populations and sites |
| Automation overreliance | Workflow documentation and reviewer records | Test explanation, override, escalation, and correction workflows |

These are evaluation hypotheses, not demonstrated product defects. The synthetic proxy lab covers the second mechanism only. All other suggested tests remain proposed.
