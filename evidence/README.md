# Execution evidence

**Date:** December 29, 2026 (America/New_York)  
**Environment:** Author's Mac, Terminal, Python 3.15.3 (observed in the supplied terminal transcript)  
**Source:** Original screenshots supplied by Aqueelah Emanuel after cloning the repository and running the Python lab and unit tests.

## 01 — Synthetic spending-proxy results

![Terminal output showing the synthetic spending-proxy experiment: group A selection 62.5%, group B 12.5%, selection gap 50 percentage points, recall gap 75 percentage points, and four of eight matched pairs disagreeing](01-synthetic-proxy-results.webp)

The original terminal output shows the default threshold of 60, the confusion matrices and derived metrics for the constructed dataset, and the matched-pair disagreement count.

## 02 — Reference-label oracle and unit tests

![Terminal output showing the reference-label oracle comparison and six successful automated tests](02-unit-test-results.webp)

The reference-label oracle shows equal selection rates and zero matched-pair disagreement by construction. All six tests are individually marked `ok`; the image shows the six-test count. The final `OK` line is cropped from the screenshot but was present in the supplied terminal transcript.

## Evidence integrity

The original WebP files are preserved without alteration. SHA-256 digests:

| File | SHA-256 |
|---|---|
| [01-synthetic-proxy-results.webp](01-synthetic-proxy-results.webp) | `34f903060a46155650e794bdecff532740e7fecafe2afd75484e0e5db17851e3` |
| [02-unit-test-results.webp](02-unit-test-results.webp) | `cd231cc25373d8e911d773fbd81c4738cec42480d380d63c95cc054ffe2233b0` |

See [observed results](../experiments/results.md) for the full numerical output and [quick start](../README.md#quick-start) for reproduction instructions. This is evidence of successful local execution of an educational synthetic fixture, not clinical evidence, a real-world model audit, or direct evaluation of NarxCare.
