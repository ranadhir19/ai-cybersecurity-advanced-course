"""Vendored dependency, version 1.0.0.

Normalises a training-row label to lower case with whitespace
collapsed. Vendored (copied into this folder and pinned by hash)
so the pipeline's inheritance is small enough to read in full.
"""
def normalize_label(label):
    return " ".join(str(label).strip().lower().split())
