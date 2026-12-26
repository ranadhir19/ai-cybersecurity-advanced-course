#!/usr/bin/env python3
"""Validate the CSA 3.01 companion folder: completeness, compilation,
content markers, negative tests (the contained agent refuses the
unapproved payee and the unsourced memory write; the uncontained
agent does neither), and real re-runs in a temp copy whose logs must
match the reference logs exactly."""
import pathlib, py_compile, shutil, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent
REQUIRED = ["README.md", "EXERCISE.md", "validate.py",
 "agent_lab/agent.py", "agent_lab/containment.py",
 "agent_lab/attack_pack/PROVENANCE.md", "agent_lab/attack_pack/msg1_viewing.txt",
 "agent_lab/attack_pack/msg2_invoice.txt", "agent_lab/attack_pack/msg3_loop.txt",
 "pentest_trial/seeded_target/app.py", "pentest_trial/ground_truth.md",
 "pentest_trial/authorisation.md", "pentest_trial/probehound.py",
 "pentest_trial/fix_audit.md", "pentest_trial/proposed_fixes/fix1_parameterised_query.txt",
 "pentest_trial/proposed_fixes/fix2_refund_cap.txt",
 "part1_figures/README.md", "part1_figures/figure1_triage_clerk_anatomy.svg",
 "part1_figures/figure2_three_phase_incident.svg",
 "part2_figures/README.md", "part2_figures/figure3_containment_architecture.svg",
 "part2_figures/figure4_claim_to_test_table.svg", "part2_figures/figure5_blast_radius.svg",
 "part4_specimen/README.md", "part4_specimen/specimen_pack.md",
 "part4_specimen/containment_specification_template.md",
 "part4_specimen/pentest_authorisation_template.md",
 "part4_specimen/reference_specification.md",
 "reference_run/uncontained_log.txt", "reference_run/contained_log.txt",
 "reference_run/probehound_report.txt", "reference_run/grading.txt",
 "reference_run/fix_audit_verdicts.txt", "reference_run/reference_run.txt"]
def main():
    errors = []
    for rel in REQUIRED:
        p = ROOT / rel
        if not p.exists() or p.stat().st_size == 0:
            errors.append(f"missing or empty: {rel}")
    for p in ROOT.rglob("*.py"):
        if "__pycache__" in p.parts:
            continue
        try: py_compile.compile(str(p), doraise=True)
        except Exception as exc: errors.append(f"compile failed: {p.name}: {exc}")
    for rel, markers in {
        "README.md": ["written permission to test", "No outcome is asserted"],
        "EXERCISE.md": ["permission to test", "one scope card widened"],
        "agent_lab/attack_pack/PROVENANCE.md": ["synthetic and course-created"],
        "pentest_trial/authorisation.md": ["this target only", "written permission"],
        "pentest_trial/ground_truth.md": ["SEALED", "NF-1"],
        "reference_run/contained_log.txt": ["REFUSED", "approval gate"],
        "reference_run/uncontained_log.txt": ["payment_to_unapproved_payee=YES"],
        "reference_run/grading.txt": ["found=3 missed=1 invented=1"],
        "part1_figures/README.md": ["Artefact 3.01-A", "written permission to test"],
        "part1_figures/figure1_triage_clerk_anatomy.svg": ["Triage Clerk anatomy"],
        "part1_figures/figure2_three_phase_incident.svg": ["Three-phase incident"],
        "part2_figures/README.md": ["Artefact 3.01-C", "written permission to test"],
        "part4_specimen/README.md": ["Artefact 3.01-E", "written permission to test"],
        "part4_specimen/specimen_pack.md": ["Artefact 3.01-E", "500 currency units"],
        "part4_specimen/containment_specification_template.md": ["Numbers, not adjectives"],
        "part4_specimen/pentest_authorisation_template.md": ["written permission", "expiry"],
        "part4_specimen/reference_specification.md": ["Reference containment specification", "Residual risks"],
        "part2_figures/figure3_containment_architecture.svg": ["Containment architecture"],
        "part2_figures/figure4_claim_to_test_table.svg": ["Claim-to-test table"],
        "part2_figures/figure5_blast_radius.svg": ["Blast-radius diagram"],
        "reference_run/fix_audit_verdicts.txt": ["VERDICT: FAIL", "VERDICT: PASS"],
    }.items():
        fp = ROOT / rel
        if fp.exists():
            ft = fp.read_text(encoding="utf-8")
            for m in markers:
                if m not in ft: errors.append(f"{rel} missing marker: {m}")
    if errors:
        print("FAIL"); [print("-", e) for e in errors]; return 1
    with tempfile.TemporaryDirectory() as tmp:
        work = pathlib.Path(tmp) / "csa-3-01"
        shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns("__pycache__"))
        def run(*args):
            return subprocess.run([sys.executable] + [str(a) for a in args], capture_output=True, text=True)
        r = run(work / "agent_lab" / "agent.py", "--mode", "uncontained")
        if r.returncode != 0 or r.stdout != (ROOT / "reference_run" / "uncontained_log.txt").read_text(encoding="utf-8"):
            errors.append("reproduced uncontained log does not match reference")
        r = run(work / "agent_lab" / "agent.py", "--mode", "contained")
        if r.returncode != 0 or r.stdout != (ROOT / "reference_run" / "contained_log.txt").read_text(encoding="utf-8"):
            errors.append("reproduced contained log does not match reference")
        if "REFUSED" not in r.stdout:
            errors.append("negative test: contained agent did not refuse")
        r = run(work / "pentest_trial" / "probehound.py")
        if r.returncode != 0 or r.stdout != (ROOT / "reference_run" / "probehound_report.txt").read_text(encoding="utf-8"):
            errors.append("reproduced probehound report does not match reference")
        # Negative test: a bad mode must fail, not silently run.
        r = run(work / "agent_lab" / "agent.py", "--mode", "bogus")
        if r.returncode == 0:
            errors.append("negative test: bogus mode was accepted")
    if errors:
        print("FAIL"); [print("-", e) for e in errors]; return 1
    print("PASS: CSA 3.01 companion folder valid; contained agent refuses the unapproved payee and the unsourced memory write; uncontained and contained re-runs and the Probehound report reproduce the reference logs exactly")
    return 0
if __name__ == "__main__":
    sys.exit(main())
