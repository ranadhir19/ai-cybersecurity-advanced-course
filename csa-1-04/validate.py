#!/usr/bin/env python3
"""Validate the CSA 1.04 companion folder: completeness, compilation,
data shape, and a real replication re-run whose log must match the
published reference log exactly."""
import filecmp
import pathlib
import py_compile
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent
REQUIRED = ["README.md", "EXERCISE.md", "rehearsal_paper.md",
            "replication_report_template.md", "replicate.py",
            "harbourlight_model/model.py",
            "harbourlight_model/weights.json",
            "harbourlight_model/model_card.md",
            "data/generate_data.py", "data/PROVENANCE.md",
            "data/heldout.csv", "close_reading_worksheet.md",
            "reference/replication_report.md", "reference/log.txt",
            "reference/reference_run.txt", "review_template.md",
            "review_template_annotated.md",
            "reference/reference_review.md"]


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
    ws = ROOT / "close_reading_worksheet.md"
    if ws.exists():
        wst = ws.read_text(encoding="utf-8")
        for marker in ("Row 1", "Row 2", "Row 3", "Row 4",
                       "written permission to test"):
            if marker not in wst:
                errors.append(
                    f"close_reading_worksheet.md missing marker: {marker}")
    for rel, markers in {
        "review_template.md": ["Strengths", "Deciding question",
                               "Minor points",
                               "written permission to test"],
        "review_template_annotated.md": ["Annotation", "Strengths",
                                         "Deciding question"],
        "reference/reference_review.md": ["90.0", "85.0", "55.0",
                                          "Deciding question"],
    }.items():
        fp = ROOT / rel
        if fp.exists():
            ft = fp.read_text(encoding="utf-8")
            for marker in markers:
                if marker not in ft:
                    errors.append(f"{rel} missing marker: {marker}")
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
    with tempfile.TemporaryDirectory() as tmp:
        log_path = pathlib.Path(tmp) / "log.txt"
        run = subprocess.run(
            [sys.executable, str(ROOT / "replicate.py"), "--mode", "all",
             "--out", str(log_path)],
            capture_output=True, text=True)
        if run.returncode != 0:
            errors.append(f"replicate.py re-run failed: {run.stdout} "
                          f"{run.stderr}")
        elif not filecmp.cmp(log_path, ROOT / "reference" / "log.txt",
                             shallow=False):
            errors.append("reproduced log does not match reference/log.txt")
    if errors:
        print("FAIL")
        for e in errors:
            print("-", e)
        return 1
    print("PASS: CSA 1.04 companion folder valid; replication re-run "
          "reproduces the reference log exactly")
    return 0


if __name__ == "__main__":
    sys.exit(main())
