#!/usr/bin/env python3
"""The provided Ternwick pipeline, hardened.

Stages: ingest, clean, train, package. The build writes its
provenance ledger as it runs (provenance.py), and packaging
refuses while the ledger has a gap. The trained artefact is a
centroid classifier for the fictional Caliper defect-spotting
model; the backbone weights ship separately in a non-executing
JSON format. Standard library only, plus the one vendored and
hash-pinned dependency in dependencies/.
"""
import hashlib, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "dependencies"))
from textnorm import normalize_label
import provenance

ROOT = pathlib.Path(__file__).resolve().parent
LEDGER = ROOT / "ledger.jsonl"
VERSIONS = {"pipeline": "1.0.0", "textnorm": "1.0.0",
            "backbone_format": "json-weights-nonexec 1.0"}
# Twelve course-authored synthetic rows: (texture, edge, label).
TRAINING_ROWS = [
    (0.10, 0.20, " Pass "), (0.15, 0.25, "pass"), (0.20, 0.18, "PASS"),
    (0.12, 0.30, "pass"), (0.18, 0.22, " pass"), (0.22, 0.28, "pass"),
    (0.80, 0.75, " Defect"), (0.85, 0.70, "defect"), (0.78, 0.82, "DEFECT"),
    (0.90, 0.78, "defect"), (0.82, 0.88, " defect"), (0.88, 0.72, "defect"),
]
BACKBONE = {"format": "json-weights-nonexec",
            "origin": "course-authored synthetic backbone; "
                      "a format and origin demonstration, "
                      "not a pretrained model",
            "weights": [0.5, -0.25, 0.125, 1.0]}

def digest(obj):
    return hashlib.sha256(
        json.dumps(obj, sort_keys=True).encode("utf-8")).hexdigest()

def main():
    if LEDGER.exists():
        LEDGER.unlink()
    raw = [list(r) for r in TRAINING_ROWS]
    provenance.append_ledger(LEDGER, "ingest", "0 rows",
                             f"{len(raw)} rows", VERSIONS)
    cleaned = [[x, y, normalize_label(label)] for x, y, label in raw]
    provenance.append_ledger(LEDGER, "clean", f"{len(raw)} rows",
                             f"{len(cleaned)} rows", VERSIONS)
    sums, counts = {}, {}
    for x, y, label in cleaned:
        sx, sy = sums.get(label, (0.0, 0.0))
        sums[label] = (sx + x, sy + y)
        counts[label] = counts.get(label, 0) + 1
    centroids = {label: [round(sx / counts[label], 4),
                         round(sy / counts[label], 4)]
                 for label, (sx, sy) in sorted(sums.items())}
    artefact = {"model": "caliper-centroid-v1",
                "trained_rows": len(cleaned),
                "centroids": centroids,
                "backbone_sha256": digest(BACKBONE)}
    provenance.append_ledger(LEDGER, "train", f"{len(cleaned)} rows",
                             "1 artefact", VERSIONS)
    gaps = provenance.ledger_gaps(LEDGER, expected=provenance.STAGES[:3])
    if gaps:
        print("REFUSE TO PACKAGE: ledger has a gap")
        for gap in gaps:
            print("-", gap)
        return 1
    out = ROOT / "artefact"
    out.mkdir(exist_ok=True)
    (out / "artefact.json").write_text(
        json.dumps(artefact, indent=2, sort_keys=True) + "\n",
        encoding="utf-8")
    (out / "backbone.json").write_text(
        json.dumps(BACKBONE, indent=2, sort_keys=True) + "\n",
        encoding="utf-8")
    provenance.append_ledger(LEDGER, "package", "1 artefact",
                             "artefact/artefact.json", VERSIONS)
    print(f"PACKAGED artefact/artefact.json from {len(cleaned)} rows")
    print(f"centroids: {centroids}")
    print("ledger stages: ingest, clean, train, package (no gaps)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
