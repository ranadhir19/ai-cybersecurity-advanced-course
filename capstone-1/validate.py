#!/usr/bin/env python3
"""Validate the Capstone 1 companion folder: completeness,
compilation, data shape, brief hygiene, a negative test on the
evaluator's loader, and a real evaluation re-run whose log must match
the published reference log exactly."""
import csv
import filecmp
import pathlib
import py_compile
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent
REQUIRED = ["README.md", "brief.md", "claim_card.md",
            "evaluate.py", "preregistration_template.md",
            "review_template.md",
            "clearthread_model/model.py",
            "clearthread_model/config.json",
            "clearthread_model/model_card.md",
            "data/generate_data.py", "data/PROVENANCE.md",
            "data/messages.csv",
            "reference/log.txt", "reference/preregistration.md",
            "reference/review.md", "reference/reference_run.txt"]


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
        "brief.md": ["written permission to test", "70 of 100",
                     "evaluation honesty", "25"],
        "claim_card.md": ["synonym table", "contraction template",
                          "passive-voice template",
                          "no per-class breakdown"],
        "reference/review.md": ["50.0", "76.5", "100.0",
                                "does not stand",
                                "written permission to test"],
        "reference/preregistration.md": ["Clause reordering",
                                         "Pass threshold"],
    }.items():
        fp = ROOT / rel
        if fp.exists():
            ft = fp.read_text(encoding="utf-8")
            for marker in markers:
                if marker not in ft:
                    errors.append(f"{rel} missing marker: {marker}")
    brief = ROOT / "brief.md"
    if brief.exists():
        bt = brief.read_text(encoding="utf-8").lower()
        for forbidden in ("planted trap", "circular"):
            if forbidden in bt:
                errors.append(
                    f"brief.md must not name the traps: found "
                    f"{forbidden!r}")
    if errors:
        print("FAIL")
        for e in errors:
            print("-", e)
        return 1
    with open(ROOT / "data" / "messages.csv", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    if len(rows) != 40:
        errors.append(f"messages.csv has {len(rows)} rows, expected 40")
    balance = {}
    for r in rows:
        balance[r["true_class"]] = balance.get(r["true_class"], 0) + 1
    if balance != {"routine": 24, "escalate": 16}:
        errors.append(f"class balance is {balance}, "
                      "expected 24 routine / 16 escalate")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        # Negative test: a messages file missing true_class must fail
        # with the defect named.
        bad = tmp / "messages_bad.csv"
        with open(ROOT / "data" / "messages.csv",
                  encoding="utf-8") as fh:
            lines = fh.read().splitlines()
        bad.write_text("\n".join(
            line.replace("true_class", "label") for line in lines) + "\n",
            encoding="utf-8")
        neg = subprocess.run(
            [sys.executable, str(ROOT / "evaluate.py"), "--mode",
             "provided", "--data", str(bad), "--out",
             str(tmp / "neg_log.txt")],
            capture_output=True, text=True)
        if neg.returncode == 0 or "missing required column" \
                not in neg.stdout:
            errors.append("negative test did not fail with the defect "
                          f"named (exit {neg.returncode})")
        # Re-run: the log must reproduce the reference log exactly.
        log_path = tmp / "log.txt"
        run = subprocess.run(
            [sys.executable, str(ROOT / "evaluate.py"), "--mode", "all",
             "--out", str(log_path)],
            capture_output=True, text=True)
        if run.returncode != 0:
            errors.append(f"evaluate.py re-run failed: {run.stdout} "
                          f"{run.stderr}")
        elif not filecmp.cmp(log_path, ROOT / "reference" / "log.txt",
                             shallow=False):
            errors.append("reproduced log does not match "
                          "reference/log.txt")
    if errors:
        print("FAIL")
        for e in errors:
            print("-", e)
        return 1
    print("PASS: Capstone 1 companion folder valid; negative test "
          "fails with the defect named; evaluation re-run reproduces "
          "the reference log exactly")
    return 0


if __name__ == "__main__":
    sys.exit(main())
