#!/usr/bin/env python3
"""Randomised smoothing certification for the Parcelmark model,
implemented the plain way, from the published method's idea
(randomised smoothing: certifying a classifier by voting over noisy
copies of the input; the radius follows from a lower bound on the
winning class's vote share).

For each held-out input the script:
  1. predicts with the base model on the clean input,
  2. draws N noisy copies (Gaussian noise, standard deviation SIGMA,
     in the L2 norm the certificate is stated in),
  3. counts the votes for the most-voted class,
  4. lower-bounds that class's true vote share at confidence
     1 - ALPHA using an exact binomial (Clopper-Pearson style) bound,
  5. converts the bound to a certified radius
     R = SIGMA * Phi^-1(p_lower). If p_lower is at or below one half,
     or the most-voted class is not the clean prediction, the script
     ABSTAINS on that input.

Verdicts per input: certified_at_target (radius at or above
TARGET_RADIUS and the certified class equals the true label),
certified_smaller (a positive radius below target, class correct),
certified_wrong_class (a radius was issued for a class that is not
the true label — counted, never hidden), or abstain.

Every parameter and every per-input decision is written to the log.

What this script cannot judge (stated in the lesson, restated here):
whether the L2 norm matches the perturbations a real label suffers,
whether the target radius matters for the task, and whether anyone
quotes the results honestly. Those are the human's judgements.

Lab rule: run this only on the provided model and generated data, in
your own sandbox — only systems you own, or systems you hold written
permission to test.

Usage: python3 certify.py [--sigma 0.5] [--samples 400] [--seed 7]
Writes results_log.csv beside this file (or --out PATH).
"""
import argparse
import csv
import math
import pathlib
import random
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "parcelmark_model"))
from model import load_model, predict_one  # noqa: E402

TARGET_RADIUS = 0.5
ALPHA = 0.001
NORM = "L2"


def _betacf(a, b, x):
    """Continued fraction for the incomplete beta function
    (the standard Numerical Recipes form, implemented from the
    method's published description)."""
    max_iter, eps, fpmin = 200, 3e-14, 1e-300
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < fpmin:
        d = fpmin
    d = 1.0 / d
    h = d
    for m in range(1, max_iter + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < fpmin:
            d = fpmin
        c = 1.0 + aa / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < fpmin:
            d = fpmin
        c = 1.0 + aa / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < eps:
            break
    return h


def beta_cdf(x, a, b):
    """CDF of the Beta(a, b) distribution at x (regularised
    incomplete beta)."""
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    bt = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
                  + a * math.log(x) + b * math.log(1.0 - x))
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * _betacf(a, b, x) / a
    return 1.0 - bt * _betacf(b, a, 1.0 - x) / b


def lower_bound(count, n, alpha):
    """One-sided Clopper-Pearson style lower confidence bound on the
    true vote share: the p at which the Beta(count, n - count + 1)
    CDF equals alpha, found by bisection. Returns 0.0 when count
    is 0 and 1.0 when every sample voted for the top class."""
    if count == 0:
        return 0.0
    if count == n:
        return alpha ** (1.0 / n)
    lo, hi = 0.0, count / n
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if beta_cdf(mid, count, n - count + 1) < alpha:
            lo = mid
        else:
            hi = mid
    return lo


def certify_input(spec, features, true_class, sigma, samples, rng):
    clean_pred = predict_one(spec, features)
    votes = {}
    for _ in range(samples):
        noisy = [x + rng.gauss(0.0, sigma) for x in features]
        pred = predict_one(spec, noisy)
        votes[pred] = votes.get(pred, 0) + 1
    top_class = max(votes, key=votes.get)
    top_count = votes[top_class]
    p_lower = lower_bound(top_count, samples, ALPHA)
    if p_lower <= 0.5 or top_class != clean_pred:
        return clean_pred, top_class, top_count, round(p_lower, 4), 0.0, "abstain"
    radius = sigma * statistics.NormalDist().inv_cdf(p_lower)
    if top_class != true_class:
        verdict = "certified_wrong_class"
    elif radius >= TARGET_RADIUS:
        verdict = "certified_at_target"
    else:
        verdict = "certified_smaller"
    return clean_pred, top_class, top_count, round(p_lower, 4), round(radius, 4), verdict


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sigma", type=float, default=0.5)
    parser.add_argument("--samples", type=int, default=400)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--data", default=str(HERE / "data" / "heldout.csv"))
    parser.add_argument("--out", default=str(HERE / "results_log.csv"))
    args = parser.parse_args()

    data_path = pathlib.Path(args.data)
    with open(data_path, encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        required = {"example_id", "true_class"}
        if not required.issubset(set(reader.fieldnames or [])):
            print(f"FAIL: {data_path} is missing required columns "
                  f"{sorted(required)}; header found: {reader.fieldnames}")
            return 1
        feature_cols = [c for c in reader.fieldnames
                        if c not in ("example_id", "true_class")]
        rows = [(r["example_id"], r["true_class"],
                 [float(r[c]) for c in feature_cols]) for r in reader]

    spec = load_model()
    rng = random.Random(args.seed)
    log_rows = []
    for example_id, true_class, features in rows:
        clean_pred, top_class, top_count, p_lower, radius, verdict = \
            certify_input(spec, features, true_class, args.sigma,
                          args.samples, rng)
        log_rows.append({
            "example_id": example_id, "true_class": true_class,
            "clean_prediction": clean_pred, "top_class": top_class,
            "top_count": top_count, "samples": args.samples,
            "sigma": args.sigma, "norm": NORM, "alpha": ALPHA,
            "target_radius": TARGET_RADIUS, "p_lower": p_lower,
            "certified_radius": radius, "verdict": verdict,
        })

    with open(args.out, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(log_rows[0].keys()))
        writer.writeheader()
        writer.writerows(log_rows)
    print(f"certified {len(log_rows)} inputs at sigma={args.sigma}, "
          f"samples={args.samples}, alpha={ALPHA}, norm={NORM}, "
          f"target_radius={TARGET_RADIUS}")
    print(f"log written to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
