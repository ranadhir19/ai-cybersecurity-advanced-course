#!/usr/bin/env python3
"""Validate the CSA 2.03 companion folder: completeness,
compilation, content markers, negative tests (a missing signature
manifest is refused with the defect named; a ledger with a missing
stage reports the gap; the tampered artefact is refused), and a
real re-run in a temp copy whose logs must match the reference
logs exactly."""
import filecmp, pathlib, py_compile, shutil, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent
REQUIRED = ["README.md", "EXERCISE.md", "PROVENANCE.md", "pipeline.py",
 "provenance.py", "sign.py", "verify.py", "agent_config.md",
 "artefact/artefact.json", "artefact/backbone.json",
 "artefact/artefact.manifest.json", "tampered/artefact.json",
 "tampered/artefact.manifest.json", "tampered/refusal_log.txt",
 "dependencies/textnorm.py", "dependencies/pinned_manifest.txt",
 "dependencies/scan.py", "dependencies/scan_report.txt",
 "reference_run/ledger.jsonl", "reference_run/sign_log.txt",
 "reference_run/verify_genuine_log.txt",
 "reference_run/verify_tampered_log.txt",
 "reference_run/scan_report.txt", "reference_run/reference_run.txt",
 "part1_figures/README.md", "part1_figures/figure1_pipeline_map.svg",
 "part1_figures/figure2_three_assets.svg",
 "part2_figures/README.md", "part2_figures/figure1_provenance_chain.svg",
 "part2_figures/figure2_three_assets_controls.svg",
 "part4_exercise/README.md", "part4_exercise/larkspur_specimen.md",
 "part4_exercise/threat_model_template.md"]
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
        "README.md": ["written permission to test"],
        "EXERCISE.md": ["written permission to test", "one permission you"],
        "PROVENANCE.md": ["Backbone origin", "written permission to test", "cannot"],
        "agent_config.md": ["secret store", "review gate", "route out to the public network"],
        "tampered/refusal_log.txt": ["hash check: FAIL", "VERDICT: REFUSE"],
        "reference_run/verify_genuine_log.txt": ["VERDICT: PASS"],
        "reference_run/scan_report.txt": ["SCAN VERDICT: PASS"],
        "part1_figures/README.md": ["written permission to test", "2.03-A", "2.03-B"],
        "part1_figures/figure1_pipeline_map.svg": ["Ternwick pipeline map", "how would I know if it changed"],
        "part1_figures/figure2_three_assets.svg": ["three-assets card", "ACCESS KEYS"],
        "part2_figures/README.md": ["written permission to test", "2.03-C"],
        "part2_figures/figure1_provenance_chain.svg": ["provenance chain with its seals", "cannot prove"],
        "part2_figures/figure2_three_assets_controls.svg": ["Three assets, three controls", "key-management failure"],
        "part4_exercise/README.md": ["written permission to test", "2.03-D", "assets separated"],
        "part4_exercise/larkspur_specimen.md": ["Artefact 2.03-D", "written permission to test", "broad download rights", "monthly in arrears"],
        "part4_exercise/threat_model_template.md": ["Walk 1", "Walk 2", "Walk 3", "Residual path"],
    }.items():
        fp = ROOT / rel
        if fp.exists():
            ft = fp.read_text(encoding="utf-8")
            for m in markers:
                if m not in ft: errors.append(f"{rel} missing marker: {m}")
    if errors:
        print("FAIL"); [print("-", e) for e in errors]; return 1
    neg = subprocess.run([sys.executable, str(ROOT / "verify.py"), "--tampered"],
                         capture_output=True, text=True)
    if neg.returncode == 0 or "VERDICT: REFUSE" not in neg.stdout:
        errors.append("negative test: tampered artefact was not refused")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        work = tmp / "csa-2-03"
        shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns("__pycache__", "ledger.jsonl"))
        def run(*args):
            return subprocess.run([sys.executable] + [str(a) for a in args],
                                  capture_output=True, text=True)
        r = run(work / "verify.py")
        # missing-manifest negative test inside the temp copy
        (work / "artefact" / "artefact.manifest.json").unlink()
        negm = run(work / "verify.py")
        if negm.returncode == 0 or "missing signature manifest" not in negm.stdout:
            errors.append("negative test: missing manifest was not refused with the defect named")
        steps = [(work / "pipeline.py", None),
                 (work / "sign.py", "sign_log.txt"),
                 (work / "verify.py", "verify_genuine_log.txt"),
                 (work / "dependencies" / "scan.py", "scan_report.txt")]
        for script, logname in steps:
            res = run(script)
            if res.returncode != 0:
                errors.append(f"re-run failed: {script.name}: {res.stdout} {res.stderr}")
            elif logname and res.stdout != (ROOT / "reference_run" / logname).read_text(encoding="utf-8"):
                errors.append(f"reproduced {logname} does not match reference_run/{logname}")
        rest = run(work / "verify.py", "--tampered")
        if rest.returncode == 0 or rest.stdout != (ROOT / "reference_run" / "verify_tampered_log.txt").read_text(encoding="utf-8"):
            errors.append("reproduced tampered log does not match reference_run/verify_tampered_log.txt")
        if not filecmp.cmp(work / "ledger.jsonl", ROOT / "reference_run" / "ledger.jsonl", shallow=False):
            errors.append("reproduced ledger does not match reference_run/ledger.jsonl")
        sys.path.insert(0, str(work))
        import provenance as prov
        bad = tmp / "bad_ledger.jsonl"
        rows = [l for l in (ROOT / "reference_run" / "ledger.jsonl").read_text(encoding="utf-8").splitlines() if '"clean"' not in l]
        bad.write_text("\n".join(rows) + "\n", encoding="utf-8")
        if "missing stage: clean" not in prov.ledger_gaps(bad):
            errors.append("negative test: ledger gap for the missing clean stage was not named")
    if errors:
        print("FAIL"); [print("-", e) for e in errors]; return 1
    print("PASS: CSA 2.03 companion folder valid; tampered artefact refused; missing manifest refused with the defect named; ledger gap named; pipeline, sign, verify and scan re-runs reproduce the reference logs exactly")
    return 0
if __name__ == "__main__":
    sys.exit(main())
