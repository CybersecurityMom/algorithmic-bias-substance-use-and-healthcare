# Synthetic proxy validity lab

## Purpose

Demonstrate how a deliberately mismatched proxy can change an abstract allocation decision even when matched fictional records have the same reference label. Inspired by the mechanism discussed in Obermeyer et al. [R3](../research/references.md); it is not a replication, opioid-risk model, clinical measurement, or validation of NarxCare.

## Dataset

Eight constructed A/B pairs (16 fictional records). Both groups have exactly four reference-positive records and four reference-negative records. Spending values are intentionally different across groups to illustrate a hypothetical unequal-access mechanism. Groups A and B are abstract constructs, not proxies for actual racial, disability, recovery, or other identities. The values are arbitrary, do not represent dollars or patient records, and do not establish an actual relationship between spending and need.

| Field | Type | Meaning |
|---|---|---|
| record_id | string | Unique fictional record |
| pair_id | string | Matched pair identifier |
| access_group | A or B | Abstract simulated access pattern |
| reference_need | 0 or 1 | Constructed reference label, not clinical need or a diagnosis |
| spending_units | nonnegative integer | Arbitrary synthetic proxy |

## Method

Compare a spending rule (select if spending_units is at least 60) to a reference-label oracle (select exactly when the fixture's reference label is 1). The oracle is an explanatory upper-bound comparison; it reads ground truth by construction and is not a trained or deployable model. The threshold and values were designed for an illustrative contrast, not estimated from a population.

## Running the lab

First follow the [complete project setup instructions](../README.md#quick-start) for macOS/Linux or Windows. They include prerequisites, cloning or ZIP download, checking the current directory, and troubleshooting. You must run the following commands from the **repository root** (the folder containing `README.md` and `experiments/`), not your home directory or the `experiments/` subfolder.

### macOS / Linux

```sh
python3 experiments/evaluate_proxy.py
python3 -m unittest discover -s experiments -p 'test_*.py' -v
```

### Windows PowerShell

```powershell
py -3 experiments/evaluate_proxy.py
py -3 -m unittest discover -s experiments -p 'test_*.py' -v
```

If Python is installed via a different Windows launcher, use `python` instead of `py -3` after confirming it is Python 3.9 or newer.

The default run reports selection rates of 62.5% and 12.5% for synthetic groups A and B under the spending-proxy rule, and 50% for each under the reference oracle. The test suite should print `Ran 6 tests` and `OK`.

An alternate illustrative threshold can be supplied with `--threshold`. Threshold changes are not clinical recommendations. Do not replace the synthetic CSV with actual patient information in this repository.

The script calculates confusion matrices, selection rates, recall, false-positive rates, precision, F1, directional subgroup gaps, and matched-pair disagreements. See [protocol](../methodology/evaluation-protocol.md) for definitions and [results](results.md) for the executed default fixture.

## Interpretation

A gap in this constructed fixture follows directly from how values and the rule were designed. It illustrates why selecting the right target and testing outcomes matters, but the sample cannot support inferential statistics, generalization, or comparisons with real clinical systems. The experiment does not model stigma directly or reconstruct a proprietary scoring algorithm.
