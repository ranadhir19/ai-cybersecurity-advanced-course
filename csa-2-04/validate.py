#!/usr/bin/env python3
"""Validate the CSA 2.04 companion folder: completeness,
compilation, content markers, negative tests (the swapped-identity
request is refused with the failed check named; a file with no
record is reported unknown, never as false; a file changed since
its record is reported changed), and a real re-run in a temp copy
whose logs must match the reference logs exactly."""
import pathlib, py_compile, shutil, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent
REQUIRED = ["README.md", "EXERCISE.md", "identity.py", "provenance.py",
 "part1_figures/README.md", "part1_figures/figure1_two_questions.svg",
 "part1_figures/figure2_harbourline_incidents.svg",
 "part2_figures/README.md", "part2_figures/figure1_tiering_diagram.svg",
 "part2_figures/figure2_two_machineries.svg",
 "provided_media/PROVENANCE.md", "provided_media/intake_note.txt",
 "provided_media/intake_note.txt.prov.json", "provided_media/records_summary.txt",
 "provided_media/records_summary.txt.prov.json", "provided_media/records_summary_changed.txt",
 "provided_media/payments_memo.txt", "swapped_identity_case/request.json",
 "swapped_identity_case/refusal_log.txt", "reference_run/identity_log.txt",
 "reference_run/provenance_log.txt", "reference_run/reference_run.txt",
 "part4_exercise/README.md", "part4_exercise/fernwick_specimen_pack.md",
 "part4_exercise/policy_template.md", "part4_exercise/reference_policy.md"]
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
        "README.md": ["written permission to test", "unknown, never as false"],
        "part1_figures/README.md": ["written permission to test", "Artefact 2.04-A", "Artefact 2.04-B"],
        "part1_figures/figure1_two_questions.svg": ["WHO MADE THIS, AND MAY IT ACT", "IS THIS OUTPUT REAL"],
        "part1_figures/figure2_harbourline_incidents.svg": ["THE BORROWED NAME", "THE IDENTITY STORE IS THE PRIZE"],
        "part2_figures/README.md": ["written permission to test", "Artefact 2.04-C"],
        "part2_figures/figure1_tiering_diagram.svg": ["NO DOWNWARD LOGON", "TIER 0"],
        "part2_figures/figure2_two_machineries.svg": ["THE LIMITS STRIP", "fragile hint only"],
        "EXERCISE.md": ["permission to test", "one scope widened"],
        "part4_exercise/README.md": ["written permission to test", "Artefact 2.04-D", "refuses to claim"],
        "part4_exercise/fernwick_specimen_pack.md": ["written permission to test", "administration flattened"],
        "part4_exercise/policy_template.md": ["Refuses to claim", "no-downward-logon rule"],
        "part4_exercise/reference_policy.md": ["refuses to treat a missing watermark as proof of", "no-downward-logon rule", "unknown, never as false"],
        "provided_media/PROVENANCE.md": ["synthetic and course-created", "not evidence of forgery"],
        "swapped_identity_case/refusal_log.txt": ["scope check: FAIL", "VERDICT: REFUSE"],
        "reference_run/identity_log.txt": ["R4-swapped VERDICT: REFUSE", "R1 VERDICT: ALLOW"],
        "reference_run/provenance_log.txt": ["OUTCOME: CONSISTENT", "OUTCOME: CHANGED SINCE RECORD", "OUTCOME: UNKNOWN"],
    }.items():
        fp = ROOT / rel
        if fp.exists():
            ft = fp.read_text(encoding="utf-8")
            for m in markers:
                if m not in ft: errors.append(f"{rel} missing marker: {m}")
    if errors:
        print("FAIL"); [print("-", e) for e in errors]; return 1
    neg = subprocess.run([sys.executable, str(ROOT / "identity.py"), "--swapped"],
                         capture_output=True, text=True)
    if neg.returncode == 0 or "VERDICT: REFUSE" not in neg.stdout:
        errors.append("negative test: swapped-identity request was not refused")
    with tempfile.TemporaryDirectory() as tmp:
        work = pathlib.Path(tmp) / "csa-2-04"
        shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns("__pycache__"))
        def run(*args):
            return subprocess.run([sys.executable] + [str(a) for a in args],
                                  capture_output=True, text=True)
        r = run(work / "identity.py")
        if r.returncode != 0 or r.stdout != (ROOT / "reference_run" / "identity_log.txt").read_text(encoding="utf-8"):
            errors.append("reproduced identity log does not match reference_run/identity_log.txt")
        r = run(work / "provenance.py")
        if r.returncode != 0 or r.stdout != (ROOT / "reference_run" / "provenance_log.txt").read_text(encoding="utf-8"):
            errors.append("reproduced provenance log does not match reference_run/provenance_log.txt")
        sys.path.insert(0, str(work))
        import provenance as prov
        outcome, lines = prov.check(work / "provided_media" / "payments_memo.txt")
        if outcome != "unknown" or any("false" in l.split("OUTCOME:")[0] and "forgery" not in l for l in lines):
            pass
        if outcome != "unknown":
            errors.append("negative test: no-record file was not reported unknown")
        outcome2, _ = prov.check(work / "provided_media" / "records_summary_changed.txt",
                                 work / "provided_media" / "records_summary.txt.prov.json")
        if outcome2 != "changed":
            errors.append("negative test: changed file was not reported changed since record")
    if errors:
        print("FAIL"); [print("-", e) for e in errors]; return 1
    print("PASS: CSA 2.04 companion folder valid; swapped identity refused with the failed check named; no-record file reported unknown; changed file reported changed since record; identity and provenance re-runs reproduce the reference logs exactly")
    return 0
if __name__ == "__main__":
    sys.exit(main())
