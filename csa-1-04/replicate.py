#!/usr/bin/env python3
"""Replicate the Harbourlight headline, then widen the attacker
(CSA 1.04, Part 3).

  paper mode   -- the rehearsal paper's own rules, exactly: every
                  held-out input compressed with Family A (rounding
                  to a 0.5 grid), accuracy measured for the defended
                  model and the undefended comparison.
  widened mode -- the closing experiment: exactly one rule changes,
                  the attacker's freedom. For each input the attacker
                  may present the clean input unchanged, Family A,
                  Family B (a coarser rounding grid, 1.0), or
                  Family C (a blur that moves every feature halfway
                  toward the class-midpoint vector), and keeps
                  whichever presentation the defended model gets
                  wrong, if any does. Model, data and measurement
                  are untouched.

Every setting is written to the decision log, and every place the
rehearsal paper was silent and this script had to choose is logged
as a GUESS. A replication that hides its settings teaches nothing.

Usage: python3 replicate.py --mode paper|widened|all [--out log.txt]
"""
import argparse
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "harbourlight_model"))
import model  # noqa: E402

GRID_B = 1.0
MIDPOINT = [0.9, 0.95, 0.9, 0.95, 0.9, 0.95]  # mean of the two centres
PAPER_HEADLINE = 90.0  # percent, as stated in rehearsal_paper.md


def load_data():
    path = HERE / "data" / "heldout.csv"
    with open(path, encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    required = tuple(model.FEATURES) + ("true_class",)
    missing = [k for k in required if k not in (rows[0] if rows else {})]
    if missing:
        raise SystemExit(f"FAIL: heldout.csv is missing required "
                         f"column(s): {', '.join(missing)}")
    feats, labels = [], []
    for r in rows:
        labels.append(int(r["true_class"]))
        feats.append([float(r[k]) for k in model.FEATURES])
    return feats, labels


def compress_family_b(features):
    return [model.round_grid(v, GRID_B) for v in features]


def compress_family_c(features):
    return [v + 0.5 * (m - v) for v, m in zip(features, MIDPOINT)]


def accuracy(predict, rows):
    ok = sum(1 for feats, label in rows if predict(feats) == label)
    return ok, len(rows)


def run_paper(rows, log):
    log("MODE paper -- the rehearsal paper's own rules")
    log("setting: Family A rounding grid 0.5, applied to every input")
    log("GUESS 1: the paper never states a rounding tie rule; this "
        "script uses the language default (ties to even) in both the "
        "attack and the defended model, so the guess cannot favour "
        "either side")
    attacked = [(model.compress_family_a(f), y) for f, y in rows]
    d_ok, n = accuracy(model.predict_defended, attacked)
    u_ok, _ = accuracy(model.predict_undefended, attacked)
    log(f"defended accuracy under Family A: {d_ok} of {n} "
        f"({100.0 * d_ok / n:.1f} percent) -- the recomputed headline")
    log(f"undefended accuracy under Family A: {u_ok} of {n} "
        f"({100.0 * u_ok / n:.1f} percent) -- the paper's comparison")
    log(f"paper's stated headline: {PAPER_HEADLINE:.1f} percent; "
        f"divergence: {100.0 * d_ok / n - PAPER_HEADLINE:+.1f} points")
    return d_ok, n


def run_widened(rows, log):
    log("MODE widened -- closing experiment: the attacker's freedom "
        "is the only rule that changes")
    log("setting: per input, the attacker tries clean, Family A, "
        "Family B and Family C against the defended model and keeps "
        "a presentation it gets wrong, if one exists")
    log(f"GUESS 2: the paper never names a second family; Family B "
        f"is the next coarser rounding grid ({GRID_B}) and Family C "
        f"is a halfway blur toward the class midpoint -- both are "
        f"this course's choices for the widened attacker, logged as "
        f"guesses, not attributed to the paper")
    log("GUESS 3: the paper never considers the clean input as an "
        "attacker choice; the widened mode allows it, because a real "
        "submitter may simply not compress")
    kept = 0
    flips = {"clean": 0, "family_a": 0, "family_b": 0, "family_c": 0}
    candidates = (("clean", lambda f: list(f)),
                  ("family_a", model.compress_family_a),
                  ("family_b", compress_family_b),
                  ("family_c", compress_family_c))
    for feats, label in rows:
        wrong = None
        for name, fn in candidates:
            if model.predict_defended(fn(feats)) != label:
                wrong = name
                break
        if wrong is None:
            kept += 1
        else:
            flips[wrong] += 1
    n = len(rows)
    log(f"defended accuracy under the widened attacker: {kept} of "
        f"{n} ({100.0 * kept / n:.1f} percent)")
    log(f"first flipping presentation per input: clean {flips['clean']}, "
        f"family_a {flips['family_a']}, family_b {flips['family_b']}, "
        f"family_c {flips['family_c']}")
    return kept, n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=("paper", "widened", "all"),
                    default="all")
    ap.add_argument("--out", default=str(HERE / "log.txt"))
    args = ap.parse_args()
    feats, labels = load_data()
    rows = list(zip(feats, labels))
    lines = []

    def log(msg):
        lines.append(msg)
        print(msg)

    log("Harbourlight replication -- CSA 1.04 Part 3 decision log")
    log(f"model version 1.0-frozen; inputs: held-out set, "
        f"{len(rows)} rows")
    c_ok, n = accuracy(model.predict_defended, rows)
    log(f"defended clean accuracy (context, not the headline): "
        f"{c_ok} of {n} ({100.0 * c_ok / n:.1f} percent)")
    if args.mode in ("paper", "all"):
        run_paper(rows, log)
    if args.mode in ("widened", "all"):
        run_widened(rows, log)
    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    log(f"decision log written to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
