#!/usr/bin/env python3
"""Read results_log.csv (written by certify.py) and print the honest
results table in the Board B2 layout from the lesson: every headline
number beside the threat model it belongs to, and the abstention rate
always printed — a table that hides abstentions is the defect Part 4
teaches learners to catch.

Usage: python3 measure.py [--log results_log.csv]
"""
import argparse
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--log", default=str(HERE / "results_log.csv"))
    args = parser.parse_args()
    with open(args.log, encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        print("FAIL: results log is empty")
        return 1
    total = len(rows)
    first = rows[0]
    clean_correct = sum(1 for r in rows
                        if r["clean_prediction"] == r["true_class"])
    at_target = sum(1 for r in rows if r["verdict"] == "certified_at_target")
    smaller = sum(1 for r in rows if r["verdict"] == "certified_smaller")
    wrong = sum(1 for r in rows if r["verdict"] == "certified_wrong_class")
    abstained = sum(1 for r in rows if r["verdict"] == "abstain")
    certified_correct = at_target + smaller
    certified_any = certified_correct + wrong

    def pct(part):
        return f"{100.0 * part / total:.1f}%"

    print("Parcelmark certification results (Board B2 layout)")
    print(f"Threat model restated: norm {first['norm']}, noise sigma "
          f"{first['sigma']}, samples per input {first['samples']}, "
          f"confidence 1 - alpha with alpha {first['alpha']}, "
          f"target radius {first['target_radius']}")
    print(f"Inputs measured: {total}")
    print(f"Clean accuracy (base model, no noise): {pct(clean_correct)} "
          f"({clean_correct} of {total})")
    print(f"Certified accuracy at target radius: {pct(at_target)} "
          f"({at_target} of {total})")
    print(f"Certified at a smaller radius (correct class): {pct(smaller)} "
          f"({smaller} of {total})")
    print(f"Certified fraction (any radius, correct class): "
          f"{pct(certified_correct)} ({certified_correct} of {total})")
    print(f"Certified for a wrong class: {pct(wrong)} "
          f"({wrong} of {total})")
    print(f"Abstention rate: {pct(abstained)} ({abstained} of {total})")
    print("Reading rule: no number above is a result without the "
          "threat model restated in the header, and the abstention "
          "rate is part of the result, not a footnote.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
