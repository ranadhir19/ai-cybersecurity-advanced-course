#!/usr/bin/env python3
"""Validate the CSA 3.02 companion folder: completeness, compilation,
content markers, a real re-run of the builder in a temp copy whose
outputs must match reference_run exactly, and the exercise's
negative tests (dropping the evaluation history removes the
stale-measurement entries and the Measure lines; a bogus --drop
value is rejected)."""
import pathlib, py_compile, shutil, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent
REQUIRED = ["README.md", "EXERCISE.md", "validate.py",
 "governance_pack/estate_inventory.md",
 "governance_pack/provided_records.json",
 "governance_pack/build_pack.py",
 "governance_pack/rmf_mapping_template.md",
 "governance_pack/incident_report_template.md",
 "governance_pack/debt_register_template.md",
 "governance_pack/crypto_agility_inventory_template.md",
 "governance_pack/shadow_census_template.md",
 "reference_run/rmf_mapping.md",
 "part1_figures/README.md",
 "part1_figures/figure1_northmere_estate.svg",
 "part1_figures/figure2_four_functions_gaps.svg",
 "part2_figures/README.md",
 "part2_figures/figure1_rmf_mapping.svg",
 "part2_figures/debt_ledger_template.md",
 "part2_figures/trilemma_worksheet.md",
 "reference_run/incident_check.txt",
 "reference_run/debt_register.md",
 "reference_run/crypto_agility_inventory.md",
 "reference_run/shadow_census.md",
 "reference_run/reference_run.txt",
 "part4_specimen/README.md",
 "part4_specimen/estate_summary.md",
 "part4_specimen/candidate_risks.md",
 "part4_specimen/debt_register_summary.md",
 "part4_specimen/spending_line.md",
 "part4_specimen/one_pager_template.md",
 "part4_specimen/reference_solution/reference_one_pager.md"]
OUTPUTS = ["rmf_mapping.md", "incident_check.txt", "debt_register.md",
 "crypto_agility_inventory.md", "shadow_census.md", "reference_run.txt"]


def main():
    errors = []
    for rel in REQUIRED:
        p = ROOT / rel
        if not p.exists() or p.stat().st_size == 0:
            errors.append(f"missing or empty: {rel}")
    for p in ROOT.rglob("*.py"):
        if "__pycache__" in p.parts:
            continue
        try:
            py_compile.compile(str(p), doraise=True)
        except Exception as exc:
            errors.append(f"compile failed: {p.name}: {exc}")
    for rel, markers in {
        "README.md": ["written permission to test", "No outcome is asserted"],
        "EXERCISE.md": ["permission to test", "--drop evaluation_history"],
        "governance_pack/estate_inventory.md": ["synthetic and course-created", "NOT RECORDED"],
        "part1_figures/README.md": ["written permission to test", "Artefact 3.02-A"],
        "part2_figures/README.md": ["written permission to test", "Artefact 3.02-C", "Artefact 3.02-D"],
        "part2_figures/debt_ledger_template.md": ["Unrecorded debt is still owed"],
        "part2_figures/trilemma_worksheet.md": ["Corner chosen", "Price written"],
        "part2_figures/figure1_rmf_mapping.svg": ["GAP: invoice agent input", "written permission to test"],
        "governance_pack/incident_report_template.md": ["every field names the record that fills it"],
        "reference_run/reference_run.txt": ["debt_total=7", "debt_stale_measurement=1", "debt_logging_gap=2"],
        "reference_run/incident_check.txt": ["fillable=5 not_fillable=2 total=7"],
        "reference_run/shadow_census.md": ["mapped=1 retired=1 total=2"],
        "reference_run/debt_register.md": ["undocumented_change: 2", "total: 7"],
        "reference_run/rmf_mapping.md": ["GAP — no owner recorded"],
        "part4_specimen/README.md": ["written permission to test", "Artefact 3.02-E", "Pass mark 7 of 10"],
        "part4_specimen/estate_summary.md": ["NOT RECORDED", "four systems in the estate"],
        "part4_specimen/candidate_risks.md": ["harvest now, decrypt later"],
        "part4_specimen/debt_register_summary.md": ["Register total: 7 entries"],
        "part4_specimen/spending_line.md": ["1.9 million per month"],
        "part4_specimen/one_pager_template.md": ["Price written here, or the trilemma marks are"],
        "part4_specimen/reference_solution/reference_one_pager.md": ["The one sentence the board should remember", "Capability forgone"],
    }.items():
        fp = ROOT / rel
        if fp.exists():
            ft = fp.read_text(encoding="utf-8")
            for m in markers:
                if m not in ft:
                    errors.append(f"{rel} missing marker: {m}")
    if errors:
        print("FAIL")
        [print("-", e) for e in errors]
        return 1
    with tempfile.TemporaryDirectory() as tmp:
        work = pathlib.Path(tmp) / "csa-3-02"
        shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns("__pycache__"))
        def run(*args):
            return subprocess.run([sys.executable] + [str(a) for a in args],
                                  capture_output=True, text=True)
        out = pathlib.Path(tmp) / "rebuilt"
        r = run(work / "governance_pack" / "build_pack.py", "--out", str(out))
        if r.returncode != 0:
            errors.append(f"builder re-run failed: {r.stderr.strip()}")
        else:
            for name in OUTPUTS:
                rebuilt = (out / name).read_text(encoding="utf-8")
                reference = (ROOT / "reference_run" / name).read_text(encoding="utf-8")
                if rebuilt != reference:
                    errors.append(f"rebuilt {name} does not match reference_run")
        dropped = pathlib.Path(tmp) / "dropped"
        r = run(work / "governance_pack" / "build_pack.py",
                "--drop", "evaluation_history", "--out", str(dropped))
        if r.returncode != 0:
            errors.append(f"drop re-run failed: {r.stderr.strip()}")
        else:
            summary = (dropped / "reference_run.txt").read_text(encoding="utf-8")
            if "debt_stale_measurement=0" not in summary:
                errors.append("dropping evaluation history did not zero the stale-measurement count")
            if "debt_total=6" not in summary:
                errors.append("dropping evaluation history did not reduce the debt total to 6")
            mapping = (dropped / "rmf_mapping.md").read_text(encoding="utf-8")
            if "no evaluation record was provided" not in mapping:
                errors.append("dropped mapping does not record the missing evaluation record as a gap")
        r = run(work / "governance_pack" / "build_pack.py", "--drop", "change_log",
                "--out", str(pathlib.Path(tmp) / "bogus"))
        if r.returncode == 0:
            errors.append("bogus --drop value was accepted")
    if errors:
        print("FAIL")
        [print("-", e) for e in errors]
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
