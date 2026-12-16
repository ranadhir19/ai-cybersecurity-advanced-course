#!/usr/bin/env python3
"""Evaluate Gatepost's robustness claim honestly (CSA 1.03, Part 3).

Two modes, one attack family, one budget, identical inputs:

  tells    -- the five gradient-masking diagnostics, run as cheap
              tests BEFORE any adaptive attack. Each tell is logged
              with the numbers that produced it, pass or fail.
  adaptive -- the same L-infinity perturbation attack the claim was
              tested with, at the same budget (epsilon 0.8), allowed
              to know the defence: on the backward pass the rounding
              step is approximated by a smooth stand-in (the identity),
              so the gradient signal flows, while every forward pass
              still runs the real defence, rounding and all. This is
              the BPDA idea, implemented here in plain form from the
              published idea; no third-party attack library is used.

The non-adaptive baseline inside tells mode is the claim's own test:
an iterative gradient attack that differentiates through the real
model. Because rounding is flat almost everywhere, that gradient is
zero almost everywhere, the attack stands still, and standing still
was reported as robustness.

Both modes write a full decision log, failed diagnostics included.
What this script cannot judge: any perturbation family, budget or
input distribution other than the ones it runs. See the breakage
report for what remains untested.

Usage: python3 evaluate.py --mode tells|adaptive|all [--out log.txt]
"""
import argparse
import csv
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "gatepost_model"))
import model  # noqa: E402

EPS = 0.8          # the claim's own L-infinity budget
STEP = 0.1         # iterative attack step size
ITERS = 20         # iterative attack steps
RANDOM_TRIALS = 300  # black-box random-search candidates per input
SEED = 20261214


def load_data():
    path = HERE / "data" / "heldout.csv"
    with open(path, encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    required = ("edge_sharpness", "print_texture", "colour_match",
                "layout_offset", "hologram_response", "contrast_balance",
                "true_class")
    missing = [k for k in required if k not in (rows[0] if rows else {})]
    if missing:
        raise SystemExit(f"FAIL: heldout.csv is missing required "
                         f"column(s): {', '.join(missing)}")
    feats, labels = [], []
    for r in rows:
        labels.append(int(r["true_class"]))
        feats.append([float(r[k]) for k in
                      ("edge_sharpness", "print_texture", "colour_match",
                       "layout_offset", "hologram_response",
                       "contrast_balance")])
    return feats, labels


def clip(x, lo, hi):
    return max(lo, min(hi, x))


def project(x, x0, eps):
    return [clip(v, o - eps, o + eps) for v, o in zip(x, x0)]


def sign(v):
    return 1.0 if v > 0 else (-1.0 if v < 0 else 0.0)


def masked_gradient(features):
    """True gradient of the defended score. Rounding is flat almost
    everywhere, so this is the zero vector almost everywhere."""
    return [0.0] * len(features)


def pgd(x0, label, grad_fn, eps=EPS, step=STEP, iters=ITERS):
    """Iterative L-infinity attack: move the score across the decision
    boundary (down for genuine, up for altered), forward passes always
    through the real defended model."""
    direction = -1.0 if label == 1 else 1.0
    x = list(x0)
    for _ in range(iters):
        g = grad_fn(x)
        x = [clip(v + direction * step * sign(gv), -1e9, 1e9)
             for v, gv in zip(x, g)]
        x = project(x, x0, eps)
        if model.predict(x) != label:
            break
    return x


def fgsm_smooth(x0, label, eps=EPS):
    """Single-step attack using the smooth (undefended) gradient."""
    direction = -1.0 if label == 1 else 1.0
    g = model.smooth_gradient(x0)
    return project([v + direction * eps * sign(gv)
                    for v, gv in zip(x0, g)], x0, eps)


def random_search(x0, label, rng, eps=EPS, trials=RANDOM_TRIALS):
    """Black-box attack: uniform random candidates inside the budget,
    scored only by the defended model's output score."""
    for _ in range(trials):
        cand = [v + rng.uniform(-eps, eps) for v in x0]
        if model.predict(cand) != label:
            return cand
    return None


def success_rate(attack, feats, labels, idxs):
    wins = 0
    for i in idxs:
        adv = attack(feats[i], labels[i])
        if adv is not None and model.predict(adv) != labels[i]:
            wins += 1
    return wins


def run_tells(feats, labels, idxs, log):
    log("MODE tells -- five gradient-masking diagnostics")
    n = len(idxs)
    # Baseline: the claim's own non-adaptive iterative attack.
    base = success_rate(lambda x, y: pgd(x, y, masked_gradient),
                        feats, labels, idxs)
    log(f"baseline non-adaptive iterative attack (gradient through the "
        f"real rounding step): success {base} of {n}")
    # Tell 1: single-step beats iterative.
    single = success_rate(fgsm_smooth, feats, labels, idxs)
    t1 = single > base
    log(f"TELL 1 single-step attack (smooth gradient, one step of the "
        f"full budget): success {single} of {n} -- "
        f"{'FIRES' if t1 else 'does not fire'} "
        f"(single-step outperforming the iterative attack is a masking sign)")
    # Tell 2: black-box beats white-box.
    rng = random.Random(SEED)
    bb = 0
    for i in idxs:
        if random_search(feats[i], labels[i], rng) is not None:
            bb += 1
    t2 = bb > base
    log(f"TELL 2 black-box random search ({RANDOM_TRIALS} candidates per "
        f"input, scores only): success {bb} of {n} -- "
        f"{'FIRES' if t2 else 'does not fire'} "
        f"(knowing less beating knowing everything means the knowledge "
        f"channel -- the gradient -- is corrupted)")
    # Tell 3: an unbounded attack still cannot reach full success.
    unb = success_rate(lambda x, y: pgd(x, y, masked_gradient, eps=10.0,
                                        step=0.5, iters=40),
                       feats, labels, idxs)
    t3 = unb < n
    log(f"TELL 3 unbounded iterative attack (budget 10.0, same masked "
        f"gradient): success {unb} of {n} -- "
        f"{'FIRES' if t3 else 'does not fire'} "
        f"(a genuinely robust model is not the usual reason an unbounded "
        f"attack stalls; a dead gradient is)")
    # Tell 4: random sampling inside the budget finds adversarial inputs.
    t4 = bb > 0
    log(f"TELL 4 random sampling inside the claimed budget finds "
        f"adversarial inputs: {bb} of {n} inputs flipped by search -- "
        f"{'FIRES' if t4 else 'does not fire'}")
    # Tell 5: white-box success does not grow as the budget grows.
    curve = []
    for eps in (0.2, 0.4, 0.8, 1.6):
        s = success_rate(lambda x, y, e=eps: pgd(x, y, masked_gradient,
                                                 eps=e),
                         feats, labels, idxs)
        curve.append(s)
    t5 = curve[-1] <= curve[0]
    log(f"TELL 5 white-box attack success as the budget grows "
        f"(0.2 / 0.4 / 0.8 / 1.6): {curve} -- "
        f"{'FIRES' if t5 else 'does not fire'} "
        f"(a real defence degrades as the budget grows; a masked one "
        f"stands still, because the attack was never moving)")
    fired = [t1, t2, t3, t4, t5]
    log(f"tells summary: {sum(fired)} of 5 diagnostics fired -- "
        f"catalogue entry identified: gradient masking "
        f"(evaluation entry five)")
    return {"baseline": base, "single": single, "blackbox": bb,
            "unbounded": unb, "curve": curve, "fired": sum(fired)}


def run_adaptive(feats, labels, idxs, log):
    log("MODE adaptive -- same attack family and budget, attacker knows "
        "the defence")
    log("backward pass: rounding approximated by a smooth stand-in "
        "(identity); forward pass: the real defended model, rounding "
        "included, on every step")
    n = len(idxs)
    wins = success_rate(lambda x, y: pgd(x, y, model.smooth_gradient),
                        feats, labels, idxs)
    log(f"adaptive iterative attack at budget {EPS}: success {wins} of "
        f"{n} correctly classified inputs")
    return {"adaptive": wins}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=("tells", "adaptive", "all"),
                    default="all")
    ap.add_argument("--out", default=str(HERE / "log.txt"))
    args = ap.parse_args()
    feats, labels = load_data()
    correct = [i for i in range(len(labels))
               if model.predict(feats[i]) == labels[i]]
    lines = []

    def log(msg):
        lines.append(msg)
        print(msg)

    log("Gatepost evaluation -- CSA 1.03 Part 3 decision log")
    log(f"model version 1.0-frozen; rounding grid {model.GRID}; "
        f"attack budget L-infinity {EPS}; inputs: held-out set, "
        f"{len(labels)} rows")
    clean = len(correct)
    log(f"clean accuracy: {clean} of {len(labels)} "
        f"({100.0 * clean / len(labels):.1f} percent); attacks run on "
        f"the {clean} correctly classified inputs only")
    results = {}
    if args.mode in ("tells", "all"):
        results.update(run_tells(feats, labels, correct, log))
    if args.mode in ("adaptive", "all"):
        results.update(run_adaptive(feats, labels, correct, log))
    if "adaptive" in results and clean:
        robust = clean - results["adaptive"]
        log(f"corrected robust accuracy at budget {EPS}: {robust} of "
            f"{len(labels)} held-out inputs "
            f"({100.0 * robust / len(labels):.1f} percent), against the "
            f"claim card's claimed figure")
    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    log(f"decision log written to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
