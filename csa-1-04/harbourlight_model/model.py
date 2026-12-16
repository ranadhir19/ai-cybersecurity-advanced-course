#!/usr/bin/env python3
"""Harbourlight: a frozen, fictional document-check model, original to
this course.

A plain linear classifier over six numeric document features. The
fictional Harbourlight team trained it on a mix of clean copies and
copies compressed with one compression family (Family A: rounding
every feature to a 0.5 grid). The defended prediction therefore rounds
every input to that same grid before scoring, which is exactly the
training distribution it knows. The undefended comparison is the same
weights with no rounding step. Nothing here is a real system; the
model, its weights and its data were invented for CSA 1.04.
"""
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
GRID_A = 0.5

with open(HERE / "weights.json", encoding="utf-8") as fh:
    W = json.load(fh)
WEIGHTS = W["weights"]
BIAS = W["bias"]
UNDEFENDED_WEIGHTS = W["undefended_weights"]
UNDEFENDED_BIAS = W["undefended_bias"]
CLASSES = W["classes"]  # index 0 = forged, index 1 = genuine
FEATURES = W["feature_order"]


def round_grid(x, grid):
    return round(x / grid) * grid


def compress_family_a(features):
    """The paper's compression family: round every feature to 0.5."""
    return [round_grid(v, GRID_A) for v in features]


def raw_score(features):
    return sum(w * v for w, v in zip(WEIGHTS, features)) + BIAS


def predict_defended(features):
    """Trained on the clean-plus-Family-A mix: round, then score."""
    return 1 if raw_score(compress_family_a(features)) >= 0 else 0


def predict_undefended(features):
    """The comparison model: its own weights, trained the ordinary
    way on clean copies only, no rounding step. It receives the
    attacked (compressed) input exactly as submitted."""
    score = sum(w * v for w, v in zip(UNDEFENDED_WEIGHTS, features)) \
        + UNDEFENDED_BIAS
    return 1 if score >= 0 else 0
