"""Synthetic educational allocation comparison; never use for clinical decisions."""
import argparse
import csv
from pathlib import Path

DEFAULT_DATA = Path(__file__).with_name("synthetic_patients.csv")


def load_records(path=DEFAULT_DATA):
    with open(path, newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))
    if not rows:
        raise ValueError("Dataset is empty")
    seen = set()
    for r in rows:
        r["reference_need"] = int(r["reference_need"])
        r["spending_units"] = int(r["spending_units"])
        if (r["record_id"] in seen or r["access_group"] not in {"A", "B"}
                or r["reference_need"] not in {0, 1} or r["spending_units"] < 0):
            raise ValueError("Invalid synthetic record")
        seen.add(r["record_id"])
    pairs = {}
    for r in rows:
        pairs.setdefault(r["pair_id"], []).append(r)
    for pair in pairs.values():
        if (len(pair) != 2 or {r["access_group"] for r in pair} != {"A", "B"}
                or len({r["reference_need"] for r in pair}) != 1):
            raise ValueError("Each pair must contain A/B and the same reference label")
    return rows


def ratio(numerator, denominator):
    return numerator / denominator if denominator else None


def proxy_rule(record, threshold=60):
    return int(record["spending_units"] >= threshold)


def reference_rule(record):
    # Oracle comparison only: directly reads the constructed reference label.
    # This is not a realistic validated predictor.
    return record["reference_need"]


def metrics(rows, rule):
    tp = fp = tn = fn = 0
    for r in rows:
        y, d = r["reference_need"], rule(r)
        if y == 1 and d == 1:
            tp += 1
        elif y == 0 and d == 1:
            fp += 1
        elif y == 0 and d == 0:
            tn += 1
        else:
            fn += 1
    return dict(n=len(rows), tp=tp, fp=fp, tn=tn, fn=fn,
                selected=ratio(tp + fp, len(rows)),
                recall=ratio(tp, tp + fn), fpr=ratio(fp, fp + tn),
                precision=ratio(tp, tp + fp), f1=ratio(2 * tp, 2 * tp + fp + fn))


def pair_disagreement(rows, rule):
    pairs = {}
    for r in rows:
        pairs.setdefault(r["pair_id"], []).append(rule(r))
    return sum(len(set(values)) > 1 for values in pairs.values()), len(pairs)


def pct(value):
    return "N/A" if value is None else f"{100 * value:.1f}%"


def report(rows, rule, label):
    print(label)
    print("group n TP FP TN FN selection recall FPR precision F1")
    by_group = {}
    for group in ("ALL", "A", "B"):
        m = metrics([r for r in rows if group == "ALL" or r["access_group"] == group], rule)
        by_group[group] = m
        print(group, m["n"], m["tp"], m["fp"], m["tn"], m["fn"],
              *(pct(m[k]) for k in ("selected", "recall", "fpr", "precision", "f1")))
    for key in ("selected", "recall", "fpr"):
        a, b = by_group["A"][key], by_group["B"][key]
        print(f"A minus B {key}: " + ("N/A" if a is None or b is None else f"{100 * (a-b):+.1f} pp"))
    disagree, total = pair_disagreement(rows, rule)
    print(f"Matched pair disagreement: {disagree}/{total}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--threshold", type=int, default=60)
    args = parser.parse_args()
    if args.threshold < 0:
        parser.error("threshold must be non-negative")
    rows = load_records(args.data)
    print("SYNTHETIC EDUCATIONAL FIXTURE — NOT CLINICAL EVIDENCE")
    report(rows, lambda r: proxy_rule(r, args.threshold), f"Spending proxy (threshold {args.threshold})")
    print()
    report(rows, reference_rule, "Reference-label oracle (not a predictive model)")


if __name__ == "__main__":
    main()
