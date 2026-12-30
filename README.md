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
| [Execution evidence](evidence/README.md) | Original terminal screenshots from a successful macOS reproduction, with evidence descriptions |
| [Change history](CHANGELOG.md) | Project evolution |
| [Rights and usage](LICENSE) | Rights reserved for original repository materials |

## Quick start

The Python lab requires Python 3.9 or newer and only the standard library. Git is needed for the cloning method below; alternatively, use the ZIP download method. No package installation, API keys, paid services, or patient data are needed.

**Important:** The files live inside this GitHub repository. Download the repository to your computer and change into its root directory before running the Python commands. Running the Python commands from your home directory will cause a file-not-found error.

### macOS (Terminal) or Linux (shell)

**1. Check prerequisites**

```sh
git --version
python3 --version
```

**2. Clone the repository and enter the project folder** (first-time setup)

```sh
cd ~
git clone https://github.com/CybersecurityMom/algorithmic-bias-substance-use-and-healthcare.git
cd algorithmic-bias-substance-use-and-healthcare
```

If you already cloned it elsewhere, change into that existing project folder instead; do not clone again. For example, if you cloned into Documents, run `cd ~/Documents/algorithmic-bias-substance-use-and-healthcare`. To update an existing clone with no conflicting local edits, run `git pull --ff-only` from inside that folder.

**3. Verify your location**

```sh
pwd
ls
```

You should see `README.md`, `experiments`, `methodology`, and `research` in the current folder.

**4. Run the experiment**

```sh
python3 experiments/evaluate_proxy.py
```

**5. Run the automated tests**

```sh
python3 -m unittest discover -s experiments -p 'test_*.py' -v
```

### Windows (PowerShell)

Open PowerShell or the PowerShell profile in Windows Terminal.

**1. Check prerequisites**

```powershell
git --version
py -3 --version
```

If `py` is not recognized but `python --version` reports Python 3.9 or newer, use `python` instead of `py -3` in every command below.

**2. Clone and enter the project folder** (first-time setup)

```powershell
Set-Location $HOME
git clone https://github.com/CybersecurityMom/algorithmic-bias-substance-use-and-healthcare.git
Set-Location .\algorithmic-bias-substance-use-and-healthcare
```

If you already cloned the repository elsewhere, use `Set-Location` with your existing project path instead. To update an existing clone with no conflicting local edits, run `git pull --ff-only` inside the project.

**3. Verify your location**

```powershell
Get-Location
Get-ChildItem
```

Look for `README.md`, `experiments`, `methodology`, and `research`.

**4. Run the experiment**

```powershell
py -3 experiments/evaluate_proxy.py
```

**5. Run the automated tests**

```powershell
py -3 -m unittest discover -s experiments -p 'test_*.py' -v
```

### Alternative if Git is not installed

On the [repository page](https://github.com/CybersecurityMom/algorithmic-bias-substance-use-and-healthcare), choose **Code → Download ZIP**. Extract the ZIP completely. Open Terminal or PowerShell in the extracted project folder (typically named `algorithmic-bias-substance-use-and-healthcare-main`), verify the files using the appropriate location commands above, then run Steps 4 and 5 for your operating system. Do not run the files from inside the compressed archive.

For prerequisites, use the official [Python downloads](https://www.python.org/downloads/) and [Git downloads](https://git-scm.com/downloads).

### Expected output

The default synthetic experiment produces these headline results:

| Measure | Spending proxy | Reference-label oracle |
|---|---:|---:|
| Group A selection | 62.5% | 50.0% |
| Group B selection | 12.5% | 50.0% |
| A minus B selection | +50.0 percentage points | 0.0 percentage points |
| A minus B recall | +75.0 percentage points | 0.0 percentage points |
| Matched pair disagreement | 4/8 | 0/8 |

The test suite should conclude with:

```text
Ran 6 tests ...
OK
```

The elapsed time may vary. See [full observed results](experiments/results.md) for the confusion matrices and metrics.

### Troubleshooting

| Error | What to check |
|---|---|
| Can't open file or No such file or directory | Confirm the repository is downloaded and you are in its root folder. Run the location and listing commands in Step 3. |
| ImportError: Start directory is not importable: 'experiments' | Verify that the `experiments` directory appears in the listing. Change into the repository root and use the exact test command. |
| Destination path already exists | You already have a folder with that name. Enter the existing clone rather than cloning over it. Do not delete local changes. |
| Git command not found | Install Git using its official site or use Download ZIP. |
| Python command not found or wrong version | Install Python 3.9+ and reopen the terminal. On Windows try `py -3` or `python`; on macOS/Linux use `python3`. |
| Tests run but report a failure | Copy the entire output, note the Python version, and check that the original synthetic fixture and scripts were not modified. |

Compare the results for each simulated access group against the synthetic reference label. This lab evaluates an abstract allocation rule; it is not a clinical screening, prescribing, diagnosis, triage, or treatment tool.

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
