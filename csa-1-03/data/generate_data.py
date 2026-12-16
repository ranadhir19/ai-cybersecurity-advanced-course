#!/usr/bin/env python3
"""Generate the Gatepost held-out badge-feature set (fully synthetic).

Each row is six numeric features for one fictional badge image, drawn
from one of two class centres with Gaussian scatter. Fixed seed, so
the published held-out set reproduces byte for byte. No real badge,
person or photograph is involved at any point: the features are
numbers drawn by this script, for this course.
"""
import csv
import pathlib
import random

SEED = 20261214
N_PER_CLASS = 20
SCATTER = 0.55
CENTRES = {
    1: [1.6, 1.4, 1.7, 0.4, 1.5, 1.3],   # genuine
    0: [0.2, 0.5, 0.1, 1.5, 0.3, 0.6],   # altered
}
FEATURES = ["edge_sharpness", "print_texture", "colour_match",
            "layout_offset", "hologram_response", "contrast_balance"]
OUT = pathlib.Path(__file__).resolve().parent / "heldout.csv"


def main():
    rng = random.Random(SEED)
    rows = []
    for label in (1, 0):
        for _ in range(N_PER_CLASS):
            feats = [round(rng.gauss(c, SCATTER), 4) for c in CENTRES[label]]
            rows.append(feats + [label])
    rng.shuffle(rows)
    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(FEATURES + ["true_class"])
        w.writerows(rows)
    print(f"wrote {len(rows)} rows to {OUT.name} (seed {SEED})")


if __name__ == "__main__":
    main()
