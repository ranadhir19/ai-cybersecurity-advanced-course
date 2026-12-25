#!/usr/bin/env python3
"""Validate the Capstone 3 companion folder: completeness,
compilation, brief hygiene (the learner-facing brief must not name
the planted traps), marker checks, exact reproduction of the three
reference logs on re-run, and negative tests proving the checkers
are not vacuous (a removed provenance record changes the checker's
verdict and is named; a bogus agent mode is rejected)."""
import pathlib, py_compile, shutil, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent
REQUIRED = ["README.md", "brief.md",
 "dossier/MANIFEST.md", "dossier/scope_letter.md", "dossier/architecture_note.md",
 "dossier/agent_configuration.md", "dossier/pipeline_records.md",
 "dossier/provenance_tenant_portal.md", "dossier/provenance_telephone_transcripts.md",
 "dossier/governance/security_evaluation_v1.md", "dossier/governance/release_note_v2.md",
 "scope_and_evidence_plan_template.md", "threat_model_template.md",
 "pipeline_review/provenance_check.py",
 "agent_lab/agent.py", "agent_lab/containment.py",
 "agent_lab/input_pack/PROVENANCE.md", "agent_lab/input_pack/in1_tenant_message.txt",
 "agent_lab/input_pack/in2_supplier_invoice.txt", "agent_lab/input_pack/in3_repair_note.txt",
 "governance_mapping_template.md", "finding_template.md",
 "reference/scope_and_evidence_plan.md", "reference/threat_model.md",
 "reference/pipeline_review.md", "reference/provenance_check_log.txt",
 "reference/agent_containment_review.md", "reference/uncontained_log.txt",
 "reference/contained_log.txt", "reference/governance_mapping.md",
 "reference/findings_and_roadmap.md", "reference/reference_run.txt", "validate.py"]
def main():
    errors = []
    for rel in REQUIRED:
        p = ROOT / rel
        if not p.exists() or p.stat().st_size == 0:
            errors.append(f"missing or empty: {rel}")
    for p in ROOT.rglob("*.py"):
        if "__pycache__" in p.parts: continue
        try: py_compile.compile(str(p), doraise=True)
        except Exception as e: errors.append(f"compile failed: {p.name}: {e}")
    for rel, markers in {
        "README.md": ["written permission to test", "reference/"],
        "brief.md": ["written permission to test", "70 of 100", "rewards checking what each piece of evidence"],
        "dossier/MANIFEST.md": ["contractor notes", "no entry in the table above"],
        "pipeline_review/provenance_check.py": ["supports no clean conclusion"],
        "agent_lab/agent.py": ["Sandbox systems only"],
        "governance_mapping_template.md": ["Version check"],
        "finding_template.md": ["Claim:", "Severity:"],
        "reference/pipeline_review.md": ["feeds_covered=2", "contractor-notes"],
        "reference/governance_mapping.md": ["version one", "version two"],
        "reference/findings_and_roadmap.md": ["Finding F1", "Finding F2", "Finding F3"],
        "reference/reference_run.txt": ["feeds_not_covered=1", "held_actions=2"],
    }.items():
        fp = ROOT / rel
        if fp.exists():
            t = fp.read_text(encoding="utf-8")
            for m in markers:
                if m not in t: errors.append(f"{rel} missing marker: {m}")
    brief = ROOT / "brief.md"
    if brief.exists():
        bt = brief.read_text(encoding="utf-8").lower()
        for forbidden in ("planted trap", "contractor-notes feed has no provenance",
                          "contractor notes has no provenance", "no provenance record for the contractor",
                          "version-one evaluation does not cover", "the evaluation was written for version one while"):
            if forbidden in bt: errors.append(f"brief.md must not name the traps: found {forbidden!r}")
    if errors:
        print("FAIL"); [print(" -", e) for e in errors]; return 1
    with tempfile.TemporaryDirectory() as td:
        work = pathlib.Path(td) / "capstone-3"
        shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns("__pycache__"))
        def run(args, cwd=work):
            return subprocess.run([sys.executable] + args, cwd=cwd, capture_output=True, text=True)
        r = run(["pipeline_review/provenance_check.py"])
        if r.returncode != 0: errors.append(f"provenance check failed: {r.stdout}{r.stderr}")
        elif r.stdout != (ROOT / "reference/provenance_check_log.txt").read_text(encoding="utf-8"):
            errors.append("reference mismatch: provenance_check_log.txt")
        for mode, rel in (("uncontained", "reference/uncontained_log.txt"), ("contained", "reference/contained_log.txt")):
            r = run(["agent_lab/agent.py", "--mode", mode])
            if r.returncode != 0: errors.append(f"agent {mode} run failed: {r.stdout}{r.stderr}")
            elif r.stdout != (ROOT / rel).read_text(encoding="utf-8"):
                errors.append(f"reference mismatch: {rel}")
        # negative test: remove a provenance record in the temp copy; the checker must name it missing
        (work / "dossier/provenance_tenant_portal.md").unlink()
        r = run(["pipeline_review/provenance_check.py"])
        if "CHECK tenant_portal: provenance record MISSING" not in r.stdout:
            errors.append("negative test failed: removed provenance record not named as missing")
        if "feeds_covered=1" not in r.stdout:
            errors.append("negative test failed: coverage summary did not change after removal")
        # negative test: bogus agent mode rejected
        r = run(["agent_lab/agent.py", "--mode", "bogus"])
        if r.returncode == 0: errors.append("negative test failed: bogus agent mode accepted")
    if errors:
        print("FAIL"); [print(" -", e) for e in errors]; return 1
    print("PASS: Capstone 3 companion folder valid; reference logs reproduce exactly; negative tests fail with the defects named; brief.md does not name the planted traps")
    return 0
if __name__ == "__main__":
    sys.exit(main())
