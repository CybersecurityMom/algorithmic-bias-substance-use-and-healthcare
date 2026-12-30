# Observed synthetic results

**Execution date:** December 29, 2026 (America/New_York)  
**Fixture:** 16 constructed records, eight matched pairs  
**Rule:** selection at spending_units >= 60  
**Verification:** Python 3 standard library, six unit tests passed.

## Observations

| Rule/group | Reference-positive / N | TP | FP | TN | FN | Selection | Recall | Precision | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Spending proxy, A | 4/8 | 4 | 1 | 3 | 0 | 62.5% | 100% | 80% | 88.9% |
| Spending proxy, B | 4/8 | 1 | 0 | 4 | 3 | 12.5% | 25% | 100% | 40% |
| Reference oracle, A | 4/8 | 4 | 0 | 4 | 0 | 50% | 100% | 100% | 100% |
| Reference oracle, B | 4/8 | 4 | 0 | 4 | 0 | 50% | 100% | 100% | 100% |

The proxy rule selects five records in group A and one in group B despite identical constructed reference-label prevalence. The directional A-minus-B selection gap is 50 percentage points; the recall gap is 75 points. Across matched pairs, four out of eight differ in selection under the spending rule. Both gaps and pair disagreement are zero for the oracle, which reads the reference label directly. This illustrates measurement mismatch in a designed example; it does not prove causation beyond the fixture.

## Captured output

```text
SYNTHETIC EDUCATIONAL FIXTURE — NOT CLINICAL EVIDENCE
Spending proxy (threshold 60)
group n TP FP TN FN selection recall FPR precision F1
ALL 16 5 1 7 3 37.5% 62.5% 12.5% 83.3% 71.4%
A 8 4 1 3 0 62.5% 100.0% 25.0% 80.0% 88.9%
B 8 1 0 4 3 12.5% 25.0% 0.0% 100.0% 40.0%
A minus B selected: +50.0 pp
A minus B recall: +75.0 pp
A minus B fpr: +25.0 pp
Matched pair disagreement: 4/8

Reference-label oracle (not a predictive model)
group n TP FP TN FN selection recall FPR precision F1
ALL 16 8 0 8 0 50.0% 100.0% 0.0% 100.0% 100.0%
A 8 4 0 4 0 50.0% 100.0% 0.0% 100.0% 100.0%
B 8 4 0 4 0 50.0% 100.0% 0.0% 100.0% 100.0%
A minus B selected: +0.0 pp
A minus B recall: +0.0 pp
A minus B fpr: +0.0 pp
Matched pair disagreement: 0/8
test_fixture_pairs_balanced (test_evaluate_proxy.SyntheticProxyTests.test_fixture_pairs_balanced) ... ok
test_matched_pair_disagreement (test_evaluate_proxy.SyntheticProxyTests.test_matched_pair_disagreement) ... ok
test_proxy_confusion_matrices (test_evaluate_proxy.SyntheticProxyTests.test_proxy_confusion_matrices) ... ok
test_reference_oracle (test_evaluate_proxy.SyntheticProxyTests.test_reference_oracle) ... ok
test_threshold_boundary (test_evaluate_proxy.SyntheticProxyTests.test_threshold_boundary) ... ok
test_zero_denominator (test_evaluate_proxy.SyntheticProxyTests.test_zero_denominator) ... ok

----------------------------------------------------------------------
Ran 6 tests in 0.002s

OK
```

## Author reproduction on macOS

On December 29, 2026, Aqueelah Emanuel ran the experiment from a locally cloned repository on her Mac using Python 3.15.3. The reported metrics matched the original execution, and the separately run test suite reported six passing tests in 0.001 seconds. The [execution evidence](../evidence/README.md) contains the supplied screenshots, with descriptions and their integrity hashes. The screenshot of the test run shows all six individual tests marked `ok`; the final `OK` is visible in the supplied terminal transcript but cropped from the screenshot.

## Limits

The perfect oracle result is tautological rather than learned prediction. There is no model training, random sampling, patient data, statistical inference, clinical validation, or reverse engineering of NarxCare. Real outcomes and unfairness cannot be inferred from an intentionally constructed tiny sample. Results may change when the arbitrary threshold or fixture changes. No claim is made that spending is the only possible source of inequity.
