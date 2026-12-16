#!/usr/bin/env python3
"""Generate the Parcelmark datasets (train.csv and heldout.csv).

The data is synthetic and course-original: each row is drawn from a
class centre in the six-feature space, plus Gaussian scatter, using a
fixed seed so every learner and every re-run gets the same files.
The centres are teaching choices, recorded in PROVENANCE.md; they are
not measurements of any real parcel stream.

Usage: python3 generate_data.py
Writes train.csv (120 rows) and heldout.csv (40 rows) beside this file.
"""
import csv
import pathlib
import random

HERE = pathlib.Path(__file__).resolve().parent
SEED = 20261213
SCATTER = 0.8
CENTRES = {
    "standard": [1.2, 0.3, -0.5, -0.3, 0.6, 0.1],
    "fragile": [-0.3, 0.9, 1.4, -0.5, 0.1, -0.3],
    "perishable": [-0.5, -0.1, -0.3, 1.4, 0.3, 0.9],
}
CLASSES = ["standard", "fragile", "perishable"]


def make_rows(rng, counts):
    rows = []
    idx = 0
    for cls in CLASSES:
        centre = CENTRES[cls]
        for _ in range(counts[cls]):
            feats = [round(c + rng.gauss(0.0, SCATTER), 4) for c in centre]
            rows.append([f"pm-{idx:04d}", cls] + feats)
            idx += 1
    rng.shuffle(rows)
    return rows


def write_csv(path, rows):
    header = ["example_id", "true_class", "ink_density", "edge_contrast",
              "symbol_score_a", "symbol_score_b", "text_line_count_norm",
              "colour_balance"]
    with open(path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(header)
        writer.writerows(rows)


def main():
    rng = random.Random(SEED)
    write_csv(HERE / "train.csv",
              make_rows(rng, {"standard": 40, "fragile": 40, "perishable": 40}))
    write_csv(HERE / "heldout.csv",
              make_rows(rng, {"standard": 14, "fragile": 13, "perishable": 13}))
    print("wrote train.csv (120 rows) and heldout.csv (40 rows)")


if __name__ == "__main__":
    main()
