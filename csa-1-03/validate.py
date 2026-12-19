#!/usr/bin/env python3
"""Validate the CSA 1.03 companion folder: completeness, compilation,
data regeneration, and a real evaluation re-run whose log must match
the published reference log exactly."""
import filecmp
import pathlib
import py_compile
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent
REQUIRED = ["README.md", "EXERCISE.md", "claim_card.md",
            "breakage_report_template.md", "evaluate.py",
            "gatepost_model/model.py", "gatepost_model/weights.json",
            "gatepost_model/model_card.md",
            "data/generate_data.py", "data/PROVENANCE.md",
            "data/heldout.csv",
            "reference/breakage_report.md", "reference/log.txt",
            "reference/reference_run.txt",
            "lantern_abstract.md", "protocol_template.md",
            "reference/reference_protocol.md"]


def main():
    errors = []
    for rel in REQUIRED:
        p = ROOT / rel
        if not p.exists() or p.stat().st_size == 0:
            errors.append(f"missing or empty: {rel}")
    for p in ROOT.rglob("*.py"):
        try:
            py_compile.compile(str(p), doraise=True)
        except Exception as exc:
            errors.append(f"compile failed: {p.name}: {exc}")
    if errors:
        print("FAIL")
        for e in errors:
            print("-", e)
        return 1
    import csv
    with open(ROOT / "data" / "heldout.csv", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    if len(rows) != 40:
        errors.append(f"heldout.csv has {len(rows)} rows, expected 40")
    part4 = {
        "lantern_abstract.md": ["adversary", "adaptive", "pass threshold"],
        "protocol_template.md": ["Adequacy test", "Adversary specified 3",
                                 "adaptivity operationalised 4"],
        "reference/reference_protocol.md": ["Block 1", "Block 2", "Block 3",
                                            "margin"],
    }
    for rel, needles in part4.items():
        text = (ROOT / rel).read_text(encoding="utf-8").lower()
        for needle in needles:
            if needle.lower() not in text:
                errors.append(f"{rel} is missing required content: {needle}")
    with tempfile.TemporaryDirectory() as tmp:
        log_path = pathlib.Path(tmp) / "log.txt"
        run = subprocess.run(
            [sys.executable, str(ROOT / "evaluate.py"), "--mode", "all",
             "--out", str(log_path)],
            capture_output=True, text=True)
        if run.returncode != 0:
            errors.append(f"evaluate.py re-run failed: {run.stdout} {run.stderr}")
        elif not filecmp.cmp(log_path, ROOT / "reference" / "log.txt",
                             shallow=False):
            errors.append("reproduced log does not match reference/log.txt")
    if errors:
        print("FAIL")
        for e in errors:
            print("-", e)
        return 1
    print("PASS: CSA 1.03 companion folder valid; evaluation re-run "
          "reproduces the reference log exactly")
    return 0


if __name__ == "__main__":
    sys.exit(main())
