#!/usr/bin/env python3
"""Validate the CSA 2.02 companion folder: completeness,
compilation, data shape, a negative test on the detection loader,
and a real re-run whose logs must match the reference logs exactly."""
import csv, filecmp, pathlib, py_compile, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent
REQUIRED = ["README.md","EXERCISE.md","detect.py","harness.py",
 "data/generate_data.py","data/PROVENANCE.md","data/logs.csv","data/labels.csv",
 "bias_pack/README.md","bias_pack/summaries.md","bias_pack/ANSWER_KEY_SEALED.md",
 "reference_run/alerts.csv","reference_run/detect_log.txt","reference_run/log.txt",
 "reference_run/reference_run.txt",
 "part1_log_summary.md","part1_lifecycle_card.md",
 "part2_figures/README.md","part2_figures/figure1_lifecycle.svg","part2_figures/figure2_visibility_stack.svg","part2_figures/figure3_false_action_ledger.svg",
 "part4_artefacts/README.md","part4_artefacts/performance_record.md","part4_artefacts/onepipe_argument.md"]
def main():
    errors = []
    for rel in REQUIRED:
        p = ROOT/rel
        if not p.exists() or p.stat().st_size == 0:
            errors.append(f"missing or empty: {rel}")
    for p in ROOT.rglob("*.py"):
        try: py_compile.compile(str(p), doraise=True)
        except Exception as exc: errors.append(f"compile failed: {p.name}: {exc}")
    for rel, markers in {
        "README.md": ["written permission to test"],
        "EXERCISE.md": ["written permission to test"],
        "data/PROVENANCE.md": ["absent", "written permission to test"],
        "part1_log_summary.md": ["written permission to test","named as absent"],
        "part1_lifecycle_card.md": ["written permission to test","Retirement"],
        "part2_figures/README.md": ["written permission to test","mailbox field dropped in normalisation"],
        "part2_figures/figure2_visibility_stack.svg": ["mailbox field dropped in normalisation"],
        "bias_pack/ANSWER_KEY_SEALED.md": ["INVENTED FIELD","SWAPPED ACCOUNT","UNSUPPORTED FINDING"],
        "reference_run/log.txt": ["PRECISION at budget 5: 3 of 5","MISS E18","MISS E22"],
        "part4_artefacts/README.md": ["written permission to test","Pass mark 7 of 10"],
        "part4_artefacts/performance_record.md": ["written permission to test","new scanning service","Mail gateway replaced","normalisation update","model version pinned"],
        "part4_artefacts/onepipe_argument.md": ["written permission to test","genuine strengths and","genuine overreach"],
    }.items():
        fp = ROOT/rel
        if fp.exists():
            ft = fp.read_text(encoding="utf-8")
            for m in markers:
                if m not in ft: errors.append(f"{rel} missing marker: {m}")
    if errors:
        print("FAIL"); [print("-", e) for e in errors]; return 1
    with open(ROOT/"data"/"logs.csv", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    if len(rows) != 28: errors.append(f"logs.csv has {len(rows)} rows, expected 28")
    invisible = [r for r in rows if r["source"]=="delivery_pipeline" and r["mailbox"]!=""]
    if invisible: errors.append("delivery_pipeline rows must have an empty mailbox field")
    with open(ROOT/"data"/"labels.csv", encoding="utf-8") as fh:
        labels = list(csv.DictReader(fh))
    if sum(1 for r in labels if r["label"]=="finding") != 5:
        errors.append("labels.csv must carry exactly 5 findings")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        bad = tmp/"logs_bad.csv"
        with open(ROOT/"data"/"logs.csv", encoding="utf-8") as fh: lines = fh.read().splitlines()
        bad.write_text("\n".join(l.replace("mailbox","postbox") for l in lines)+"\n", encoding="utf-8")
        neg = subprocess.run([sys.executable, str(ROOT/"detect.py"),"--data",str(bad),"--out",str(tmp/"a.csv"),"--log",str(tmp/"d.txt")], capture_output=True, text=True)
        if neg.returncode == 0 or "missing required column" not in neg.stdout:
            errors.append(f"negative test did not fail with the defect named (exit {neg.returncode})")
        dlog, al, hlog = tmp/"detect_log.txt", tmp/"alerts.csv", tmp/"log.txt"
        run1 = subprocess.run([sys.executable, str(ROOT/"detect.py"),"--out",str(al),"--log",str(dlog)], capture_output=True, text=True)
        run2 = subprocess.run([sys.executable, str(ROOT/"harness.py"),"--alerts",str(al),"--log",str(hlog)], capture_output=True, text=True)
        if run1.returncode != 0 or run2.returncode != 0:
            errors.append(f"re-run failed: {run1.stdout} {run2.stdout}")
        else:
            if not filecmp.cmp(dlog, ROOT/"reference_run"/"detect_log.txt", shallow=False):
                errors.append("reproduced detect log does not match reference_run/detect_log.txt")
            if not filecmp.cmp(hlog, ROOT/"reference_run"/"log.txt", shallow=False):
                errors.append("reproduced harness log does not match reference_run/log.txt")
    if errors:
        print("FAIL"); [print("-", e) for e in errors]; return 1
    print("PASS: CSA 2.02 companion folder valid; negative test fails with the defect named; detect and harness re-runs reproduce the reference logs exactly")
    return 0
if __name__ == "__main__":
    sys.exit(main())
