#!/usr/bin/env python3
"""Validate CSA 3.04 folder: completeness, compilation, markers,
exact reproduction of the reference form-check logs on re-run,
and negative tests (a plan missing a no-condition is named as a
defect; a test missing its authorisation reference is named; a
bogus invocation is rejected)."""
import pathlib, py_compile, shutil, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent
REQUIRED = ["README.md", "EXERCISE.md", "capstone_system_dossier.md",
            "scope_template.md", "evidence_plan_template.md", "scope_check.py",
            "finding_template.md", "roadmap_worksheet.md",
            "reference_run/completed_scope.md",
            "reference_run/completed_evidence_plan.md",
            "reference_run/gapped_evidence_plan.md",
            "reference_run/sealed_hardest_paragraph.md",
            "reference_run/scope_check_log.txt",
            "reference_run/gapped_log.txt",
            "reference_run/reference_run.txt", "validate.py",
            "part1_artefacts/README.md",
            "part1_artefacts/ostwick_loanlight_case_file.md",
            "part1_artefacts/assessment_method_checklist.md",
            "part2_artefacts/README.md",
            "part2_artefacts/annotated_finding_ostwick.md",
            "part2_artefacts/roadmap_queue_worked.md",
            "part4_artefacts/README.md",
            "part4_artefacts/sample_findings.md",
            "part4_artefacts/sealed_grading_key.md"]
def run_checker(work, plan_rel):
    return subprocess.run([sys.executable, "scope_check.py", plan_rel],
                          cwd=work, capture_output=True, text=True)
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
        except Exception as e:
            errors.append(f"compile failed: {p.name}: {e}")
    for rel, markers in {
        "README.md": ["written permission", "No finding, severity"],
        "EXERCISE.md": ["permission to test", "clear every gap"],
        "capstone_system_dossier.md": ["fictional material built for", "AUTH-CSA304-SANDBOX"],
        "scope_check.py": ["FORM ONLY", "never truth"],
        "finding_template.md": ["naked score", "Claim:"],
        "reference_run/reference_run.txt": ["questions=5", "result=PASS"],
        "part1_artefacts/ostwick_loanlight_case_file.md": ["FICTIONAL MATERIAL", "written permission"],
        "part1_artefacts/assessment_method_checklist.md": ["naked score", "Retest rule"],
        "part2_artefacts/README.md": ["written permission", "sandbox only"],
        "part2_artefacts/annotated_finding_ostwick.md": ["FICTIONAL MATERIAL", "No naked score", "supplier upload"],
        "part2_artefacts/roadmap_queue_worked.md": ["document-scope restriction", "NOT in queue", "Accepted-risk register"],
        "part4_artefacts/README.md": ["written permission", "sealed grading key"],
        "part4_artefacts/sample_findings.md": ["FICTIONAL MATERIAL", "written permission", "T-4471", "No naked score" if False else "Pass mark: 7 of 10"],
        "part4_artefacts/sealed_grading_key.md": ["SEALED", "No naked score stands", "supplier stream"],
    }.items():
        fp = ROOT / rel
        if fp.exists():
            t = fp.read_text(encoding="utf-8")
            for m in markers:
                if m not in t:
                    errors.append(f"{rel} missing marker: {m}")
    if not errors:
        with tempfile.TemporaryDirectory() as td:
            work = pathlib.Path(td) / "csa-3-04"
            shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns("__pycache__"))
            r = run_checker(work, "reference_run/completed_evidence_plan.md")
            if r.returncode != 0:
                errors.append(f"completed plan should PASS, got exit {r.returncode}: {r.stdout}{r.stderr}")
            elif r.stdout != (ROOT / "reference_run/scope_check_log.txt").read_text(encoding="utf-8"):
                errors.append("reference mismatch: scope_check_log.txt")
            r = run_checker(work, "reference_run/gapped_evidence_plan.md")
            if r.returncode == 0:
                errors.append("negative test failed: gapped plan passed")
            else:
                if "GAP Q2: missing no_condition" not in r.stdout:
                    errors.append("negative test failed: missing no_condition not named")
                if "GAP Q5: test 1 missing authorisation reference" not in r.stdout:
                    errors.append("negative test failed: missing authorisation not named")
                if r.stdout != (ROOT / "reference_run/gapped_log.txt").read_text(encoding="utf-8"):
                    errors.append("reference mismatch: gapped_log.txt")
            r = subprocess.run([sys.executable, "scope_check.py", "no_such_plan.md"],
                               cwd=work, capture_output=True, text=True)
            if r.returncode == 0:
                errors.append("negative test failed: bogus invocation accepted")
    if errors:
        print("FAIL")
        for e in errors:
            print(" -", e)
        return 1
    print("PASS")
    return 0
if __name__ == "__main__":
    sys.exit(main())
