#!/usr/bin/env python3
"""Validate the CSA 2.01 companion folder: completeness,
compilation, data shape, a negative test on the hunt loader, and
a real re-run whose log must match the reference log exactly."""
import csv
import filecmp
import pathlib
import py_compile
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent
REQUIRED = ["README.md", "EXERCISE.md", "hunt.py",
            "alderwick_brief.md", "exercise_part4.md",
            "hunt_record_template.md", "delegation_table.md",
            "data/generate_data.py", "data/PROVENANCE.md",
            "data/sessions.csv",
            "reference_run/ranked.csv", "reference_run/log.txt",
            "reference_run/hunt_record.md",
            "reference_run/reference_run.txt"]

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
    for rel, markers in {
        "README.md": ["written permission to test"],
        "EXERCISE.md": ["written permission to test"],
        "delegation_table.md": ["Never delegable",
                                "written permission to test"],
        "alderwick_brief.md": ["written permission to test",
                               "does NOT exist", "visibility request"],
        "exercise_part4.md": ["written permission to test",
                              "visibility request", "7 of 10",
                              "Part 1"],
        "reference_run/hunt_record.md": ["1 of 5", "VEND-104",
                                         "DEAD END"],
    }.items():
        fp = ROOT / rel
        if fp.exists():
            ft = fp.read_text(encoding="utf-8")
            for m in markers:
                if m not in ft:
                    errors.append(f"{rel} missing marker: {m}")
    if errors:
        print("FAIL"); [print("-", e) for e in errors]; return 1
    with open(ROOT / "data" / "sessions.csv", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    if len(rows) != 47:
        errors.append(f"sessions.csv has {len(rows)} rows, expected 47")
    hunt_rows = [r for r in rows if r["period"] == "hunt_week"]
    if len(hunt_rows) != 15:
        errors.append(f"hunt_week rows {len(hunt_rows)}, expected 15")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        bad = tmp / "sessions_bad.csv"
        with open(ROOT / "data" / "sessions.csv", encoding="utf-8") as fh:
            lines = fh.read().splitlines()
        bad.write_text("\n".join(l.replace("period", "epoch") for l in lines) + "\n", encoding="utf-8")
        neg = subprocess.run([sys.executable, str(ROOT / "hunt.py"),
                              "--data", str(bad), "--out", str(tmp / "n.csv"),
                              "--log", str(tmp / "n.txt")],
                             capture_output=True, text=True)
        if neg.returncode == 0 or "missing required column" not in neg.stdout:
            errors.append(f"negative test did not fail with the defect named (exit {neg.returncode})")
        log_path = tmp / "log.txt"
        run = subprocess.run([sys.executable, str(ROOT / "hunt.py"),
                              "--budget", "5", "--out", str(tmp / "ranked.csv"),
                              "--log", str(log_path)],
                             capture_output=True, text=True)
        if run.returncode != 0:
            errors.append(f"hunt.py re-run failed: {run.stdout} {run.stderr}")
        elif not filecmp.cmp(log_path, ROOT / "reference_run" / "log.txt", shallow=False):
            errors.append("reproduced log does not match reference_run/log.txt")
    if errors:
        print("FAIL"); [print("-", e) for e in errors]; return 1
    print("PASS: CSA 2.01 companion folder valid; negative test fails with the defect named; hunt re-run reproduces the reference log exactly")
    return 0

if __name__ == "__main__":
    sys.exit(main())
