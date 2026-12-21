#!/usr/bin/env python3
"""The hand-off ledger: appended by the build as it runs.

Each stage appends one JSON line recording the stage, what
entered, what left, and the versions that did the work.
Packaging refuses while the ledger has a gap: a missing stage,
or a stage whose output does not match the next stage's input.
"""
import json, pathlib
STAGES = ["ingest", "clean", "train", "package"]

def append_ledger(path, stage, entered, left, versions):
    line = {"stage": stage, "entered": entered, "left": left,
            "versions": versions}
    with open(path, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(line, sort_keys=True) + "\n")

def read_ledger(path):
    rows = []
    for line in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows

def ledger_gaps(path, expected=None):
    rows = read_ledger(path)
    gaps = []
    seen = [r["stage"] for r in rows]
    for stage in (expected if expected is not None else STAGES):
        if stage not in seen:
            gaps.append(f"missing stage: {stage}")
    for prev, nxt in zip(rows, rows[1:]):
        if prev["left"] != nxt["entered"]:
            gaps.append(
                f"hand-off gap: {prev['stage']} left {prev['left']} "
                f"but {nxt['stage']} entered {nxt['entered']}")
    return gaps
