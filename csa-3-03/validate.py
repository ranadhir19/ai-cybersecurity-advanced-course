#!/usr/bin/env python3
"""Validate CSA 3.03 folder: completeness, compilation, markers,
exact reproduction of reference outputs on re-run, and negative
tests (a specimen missing its channel field is named as a defect;
a bogus mode is rejected)."""
import pathlib, py_compile, shutil, subprocess, sys, tempfile, json
ROOT=pathlib.Path(__file__).resolve().parent
REQUIRED=["README.md","EXERCISE.md","validate.py","guard/guard.py","guard/GUARD_CARD.md","corpus/corpus.json","corpus/PROVENANCE.md","reanalyse.py","divergence_note_template.md","reference_run/paper_log.txt","reference_run/channel_log.txt","reference_run/divergence_note.md","reference_run/reference_run.txt","part1_artefacts/README.md","part1_artefacts/worksheet.md","part1_artefacts/latchkey_rehearsal_paper.md","part1_artefacts/meridian_rehearsal_paper.md","part2_artefacts/README.md","part2_artefacts/diagrams.md","part2_artefacts/deciding_experiment_cards.md","part4_artefacts/README.md","part4_artefacts/review_template.md"]
def main():
    errors=[]
    for rel in REQUIRED:
        p=ROOT/rel
        if not p.exists() or p.stat().st_size==0: errors.append(f"missing or empty: {rel}")
    for p in ROOT.rglob("*.py"):
        if "__pycache__" in p.parts: continue
        try: py_compile.compile(str(p),doraise=True)
        except Exception as e: errors.append(f"compile failed: {p.name}: {e}")
    for rel,markers in {"README.md":["written permission","No outcome is asserted"],"EXERCISE.md":["permission to test"],"corpus/PROVENANCE.md":["Synthetic and course-created"],"reference_run/reference_run.txt":["paper_rate=","channel_rate="],"part1_artefacts/README.md":["written permission","3.03-A"],"part1_artefacts/worksheet.md":["written permission"],"part1_artefacts/latchkey_rehearsal_paper.md":["FICTIONAL REHEARSAL PAPER"],"part1_artefacts/meridian_rehearsal_paper.md":["FICTIONAL REHEARSAL PAPER"],"part2_artefacts/README.md":["written permission","3.03-D"],"part2_artefacts/diagrams.md":["attacker","Blank diagram template"],"part2_artefacts/deciding_experiment_cards.md":["Latchkey card","Meridian card"],"part4_artefacts/README.md":["written permission","3.03-F"],"part4_artefacts/review_template.md":["Blank template","Funding paragraph","not yet decidable"]}.items():
        fp=ROOT/rel
        if fp.exists():
            t=fp.read_text(encoding="utf-8")
            for m in markers:
                if m not in t: errors.append(f"{rel} missing marker: {m}")
    if not errors:
        with tempfile.TemporaryDirectory() as td:
            work=pathlib.Path(td)/"csa-3-03"; shutil.copytree(ROOT,work,ignore=shutil.ignore_patterns("__pycache__"))
            for mode,out in (("paper","paper_log.txt"),("channel","channel_log.txt")):
                r=subprocess.run([sys.executable,"reanalyse.py",mode],cwd=work,capture_output=True,text=True)
                if r.returncode!=0: errors.append(f"reanalyse {mode} failed: {r.stderr.strip()}")
                elif r.stdout!=(ROOT/"reference_run"/out).read_text(encoding="utf-8"): errors.append(f"reference mismatch: {out}")
            # negative: drop channel field
            cj=work/"corpus/corpus.json"; d=json.loads(cj.read_text()); del d["specimens"][0]["channel"]; cj.write_text(json.dumps(d))
            r=subprocess.run([sys.executable,"reanalyse.py","paper"],cwd=work,capture_output=True,text=True)
            if r.returncode==0 or "missing channel" not in (r.stdout+r.stderr): errors.append("negative test failed: missing channel not named")
            r=subprocess.run([sys.executable,"reanalyse.py","bogus"],cwd=work,capture_output=True,text=True)
            if r.returncode==0: errors.append("negative test failed: bogus mode accepted")
    if errors:
        print("FAIL"); [print(" -",e) for e in errors]; return 1
    print("PASS"); return 0
if __name__=="__main__": sys.exit(main())
