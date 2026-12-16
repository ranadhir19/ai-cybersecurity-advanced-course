#!/usr/bin/env python3
"""Parcelmark base classifier: a frozen linear model over six numeric
features extracted from a parcel label. Deliberately plain: the score
for a class is the dot product of the feature vector with that class's
weight vector, plus the class bias; the prediction is the highest
score. No training happens here; the weights ship frozen in
weights.json and the model card states the task and classes.
"""
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def load_model(weights_path=None):
    path = pathlib.Path(weights_path) if weights_path else HERE / "weights.json"
    with open(path, encoding="utf-8") as fh:
        spec = json.load(fh)
    return spec


def predict_one(spec, features):
    best_class, best_score = None, None
    for cls in spec["classes"]:
        w = spec["weights"][cls]
        score = sum(wi * xi for wi, xi in zip(w, features)) + spec["bias"][cls]
        if best_score is None or score > best_score:
            best_class, best_score = cls, score
    return best_class


def predict(spec, rows):
    return [predict_one(spec, row) for row in rows]
