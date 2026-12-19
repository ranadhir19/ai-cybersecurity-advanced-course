#!/usr/bin/env python3
"""Validate the CSA 1.02 companion folder: completeness, compilation,
data regeneration, and a real certification re-run whose table must
match the published reference table."""
import filecmp
import pathlib
import py_compile
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent
REQUIRED = ["README.md", "EXERCISE.md", "certify.py", "measure.py",
            "parcelmark_model/model.py", "parcelmark_model/weights.json",
            "parcelmark_model/model_card.md",
            "data/generate_data.py", "data/PROVENANCE.md",
            "data/train.csv", "data/heldout.csv",
            "reference_solution/results_log.csv",
            "reference_solution/results_table.txt",
            "reference_solution/reference_run.txt",
            "vendor_claim/shieldmark_page.md",
            "reference_solution/shieldmark_verdict.md"]


def run(cmd, cwd):
    return subprocess.run([sys.executable] + cmd, cwd=cwd,
                          capture_output=True, text=True)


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
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        import csv
        with open(ROOT / "data" / "heldout.csv", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        if len(rows) != 40:
            errors.append(f"heldout.csv has {len(rows)} rows, expected 40")
        log_path = tmp / "results_log.csv"
        cert = run([str(ROOT / "certify.py"), "--out", str(log_path)], cwd=tmp)
        if cert.returncode != 0:
            errors.append(f"certify.py re-run failed: {cert.stdout} {cert.stderr}")
        else:
            meas = run([str(ROOT / "measure.py"), "--log", str(log_path)], cwd=tmp)
            if meas.returncode != 0:
                errors.append(f"measure.py failed: {meas.stdout} {meas.stderr}")
            else:
                reference = (ROOT / "reference_solution" / "results_table.txt").read_text(encoding="utf-8")
                if meas.stdout.strip() != reference.strip():
                    errors.append("reproduced table does not match reference_solution/results_table.txt")
            if not filecmp.cmp(log_path, ROOT / "reference_solution" / "results_log.csv", shallow=False):
                errors.append("reproduced log does not match reference_solution/results_log.csv")
    if errors:
        print("FAIL")
        for e in errors:
            print("-", e)
        return 1
    print("PASS: CSA 1.02 companion folder valid; certification re-run reproduces the reference log and table exactly")
    return 0


if __name__ == "__main__":
    sys.exit(main())
