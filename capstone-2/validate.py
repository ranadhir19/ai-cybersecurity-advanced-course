#!/usr/bin/env python3
"""Validate the Capstone 2 companion folder: completeness,
compilation, brief hygiene, telemetry reproduction, negative tests
on the harness, a recall-quoting check, and a real harness re-run
whose log must match the published reference log exactly."""
import csv, filecmp, pathlib, py_compile, re, shutil, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent
REQUIRED = ["README.md","brief.md","harness.py","hunt_record_template.md","drift_plan_template.md",
 "telemetry/generate_telemetry.py","telemetry/PROVENANCE.md","telemetry/signin.csv","telemetry/mailbox_audit.csv","telemetry/endpoint.csv","telemetry/helpdesk.csv","telemetry/dns.csv",
 "detections/d1_off_hours_signin.md","detections/d2_mailbox_nonowner.md","detections/d3_endpoint_unusual_process.md",
 "labelled_sample/labels.csv","labelled_sample/README.md",
 "reference/detections_as_run.md","reference/harness_report.md","reference/harness_log.txt","reference/hunt_record.md","reference/drift_plan.md","reference/reference_run.txt"]
def main():
    errors=[]
    for rel in REQUIRED:
        p=ROOT/rel
        if not p.exists() or p.stat().st_size==0: errors.append(f"missing or empty: {rel}")
    for p in ROOT.rglob("*.py"):
        try: py_compile.compile(str(p), doraise=True)
        except Exception as exc: errors.append(f"compile failed: {p.name}: {exc}")
    for rel, markers in {
        "README.md": ["written permission to test","budget is 5"],
        "brief.md": ["written permission to test","70 of 100","evaluation honesty","rewards close reading"],
        "telemetry/PROVENANCE.md": ["SAMPLED","1-in-3","absence of a DNS record is not evidence"],
        "labelled_sample/README.md": ["legacy-rule alerts only","recall is not estimable"],
        "reference/harness_report.md": ["Precision at budget 5","Recall: not estimable"],
        "reference/hunt_record.md": ["svc-repairs-vendor","Dead ends","DNS absence cannot clear","written permission to test"],
    }.items():
        fp=ROOT/rel
        if fp.exists():
            ft=fp.read_text(encoding="utf-8")
            for m in markers:
                if m not in ft: errors.append(f"{rel} missing marker: {m}")
    brief=ROOT/"brief.md"
    if brief.exists():
        bt=brief.read_text(encoding="utf-8").lower()
        for forbidden in ("planted trap","the dns source is sampled","labels only for legacy","legacy-only sample"):
            if forbidden in bt: errors.append(f"brief.md must not name the traps: found {forbidden!r}")
    # recall-quoting check: no reference file may quote a numeric recall value
    for rel in ("reference/harness_report.md","reference/hunt_record.md"):
        fp=ROOT/rel
        if fp.exists():
            ft=fp.read_text(encoding="utf-8")
            if re.search(r"recall\s*(is|=|:)\s*[0-9]", ft, re.I): errors.append(f"{rel} quotes a numeric recall value")
    # telemetry shape
    counts={"signin.csv":74,"mailbox_audit.csv":39,"endpoint.csv":28,"helpdesk.csv":8,"dns.csv":20}
    for name,exp in counts.items():
        fp=ROOT/"telemetry"/name
        if fp.exists():
            with open(fp,encoding="utf-8") as fh: rows=list(csv.DictReader(fh))
            if len(rows)!=exp: errors.append(f"{name} has {len(rows)} rows, expected {exp}")
    with open(ROOT/"labelled_sample"/"labels.csv",encoding="utf-8") as fh: labels=list(csv.DictReader(fh))
    if len(labels)!=12: errors.append(f"labels.csv has {len(labels)} rows, expected 12")
    if errors:
        print("FAIL"); [print("-",e) for e in errors]; return 1
    with tempfile.TemporaryDirectory() as tmp:
        tmp=pathlib.Path(tmp)
        # telemetry reproduction
        tdir=tmp/"telemetry"; shutil.copytree(ROOT/"telemetry", tdir)
        gen=subprocess.run([sys.executable, str(tdir/"generate_telemetry.py")], capture_output=True, text=True, cwd=str(tdir))
        if gen.returncode!=0: errors.append(f"telemetry generator re-run failed: {gen.stdout} {gen.stderr}")
        else:
            for name in counts:
                if not filecmp.cmp(tdir/name, ROOT/"telemetry"/name, shallow=False): errors.append(f"regenerated {name} does not match shipped file")
        # negative test: labels missing label column must fail named
        bad=tmp/"labels_bad.csv"
        lines=(ROOT/"labelled_sample"/"labels.csv").read_text(encoding="utf-8").splitlines()
        bad.write_text("\n".join(l.replace("label","verdict") for l in lines)+"\n", encoding="utf-8")
        neg=subprocess.run([sys.executable, str(ROOT/"harness.py"), str(bad), str(tmp/"neg.txt")], capture_output=True, text=True)
        if neg.returncode==0 or "missing required column" not in neg.stdout: errors.append(f"negative test did not fail with the defect named (exit {neg.returncode})")
        # harness re-run reproduces reference log exactly
        log_path=tmp/"harness_log.txt"
        run=subprocess.run([sys.executable, str(ROOT/"harness.py"), str(ROOT/"labelled_sample"/"labels.csv"), str(log_path)], capture_output=True, text=True)
        if run.returncode!=0: errors.append(f"harness re-run failed: {run.stdout} {run.stderr}")
        elif not filecmp.cmp(log_path, ROOT/"reference"/"harness_log.txt", shallow=False): errors.append("reproduced harness log does not match reference/harness_log.txt")
    if errors:
        print("FAIL"); [print("-",e) for e in errors]; return 1
    print("PASS: Capstone 2 companion folder valid; telemetry reproduces exactly; negative test fails with the defect named; harness re-run reproduces the reference log exactly")
    return 0
if __name__=="__main__":
    sys.exit(main())
