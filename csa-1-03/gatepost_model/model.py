#!/usr/bin/env python3
"""Gatepost: a frozen, fictional badge-reading model, original to this course.

The model is a plain linear classifier over six numeric badge features.
Its one interesting property is the preprocessing step the fictional
team added: every feature is rounded to a coarse grid (step 0.5)
before classification. Rounding is flat almost everywhere, so its
derivative is zero almost everywhere -- which is exactly why a
gradient attack that differentiates through the real model receives
no signal. Nothing here is a real system; the model, its weights and
its data were invented for CSA 1.03.
"""
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
GRID = 0.5


def load_weights():
    with open(HERE / "weights.json", encoding="utf-8") as fh:
        return json.load(fh)


W = load_weights()
WEIGHTS = W["weights"]
BIAS = W["bias"]
CLASSES = W["classes"]  # index 0 = altered, index 1 = genuine


def round_grid(x):
    return round(x / GRID) * GRID


def preprocess(features):
    return [round_grid(v) for v in features]


def raw_scores(features):
    """Scores of the underlying linear model, with NO rounding applied."""
    return sum(w * v for w, v in zip(WEIGHTS, features)) + BIAS


def predict(features):
    """The defended prediction: rounding first, then the linear model.
    Returns 1 (genuine) when the score is at or above zero, else 0."""
    return 1 if raw_scores(preprocess(features)) >= 0 else 0


def smooth_gradient(features):
    """Gradient of the score with respect to the input, computed as if
    the rounding step were the identity. This is the smooth stand-in
    the adaptive mode uses on its backward pass (the BPDA idea,
    implemented here in plain form); the forward pass in the adaptive
    attack still runs the real, rounding defence."""
    return list(WEIGHTS)
