#!/usr/bin/env python3
"""Validate the CSA 1.01 companion folder: completeness, compilation,
and a real validator run on each reference solution."""
import pathlib
import py_compile
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent
REQUIRED = ["README.md", "EXERCISE.md", "mapping_template.csv",
            "atlas_reference.csv", "validate_mapping.py",
            "dossiers/dossier_a.txt", "dossiers/dossier_b.txt",
            "dossiers/dossier_c.txt",
            "reference_solution/mapping_a.csv",
            "reference_solution/mapping_b.csv",
            "reference_solution/mapping_c.csv",
            "reference_solution/rationales.md",
            "reference_solution/reference_run.txt",
            "dossiers/night_clinic.md", "TUTORIAL_EXERCISE.md",
            "reference_solution/night_clinic_mapping.csv",
            "reference_solution/night_clinic_hides_note.md"]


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
    nc = subprocess.run([sys.executable, str(ROOT / "validate_mapping.py"),
                         str(ROOT / "reference_solution" / "night_clinic_mapping.csv"),
                         str(ROOT / "dossiers" / "night_clinic.md")],
                        capture_output=True, text=True)
    if nc.returncode != 0:
        errors.append(f"validator failed on night_clinic: {nc.stdout} {nc.stderr}")
    for key, dossier in [("a", "dossier_a.txt"), ("b", "dossier_b.txt"), ("c", "dossier_c.txt")]:
        proc = subprocess.run([sys.executable, str(ROOT / "validate_mapping.py"),
                               str(ROOT / "reference_solution" / f"mapping_{key}.csv"),
                               str(ROOT / "dossiers" / dossier)],
                              capture_output=True, text=True)
        if proc.returncode != 0:
            errors.append(f"validator failed on mapping_{key}: {proc.stdout} {proc.stderr}")
    for p in ROOT.rglob("*"):
        if p.is_file() and "__pycache__" not in p.parts:
            text = p.read_text(encoding="utf-8", errors="ignore")
            if "<" in text and p.suffix == ".md" and "usage" in text:
                pass
    if errors:
        print("FAIL")
        for e in errors:
            print("-", e)
        return 1
    print("PASS: CSA 1.01 companion folder valid; validator passes on all three reference solutions")
    return 0


if __name__ == "__main__":
    sys.exit(main())
