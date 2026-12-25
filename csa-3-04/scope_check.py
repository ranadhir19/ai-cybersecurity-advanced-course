#!/usr/bin/env python3
"""Form check for a CSA 3.04 evidence plan. FORM ONLY, NEVER TRUTH.

Checks: every question carries an artefact and a no-condition;
every planned test carries an authorisation reference. Whether
an artefact actually answers its question is the assessor's
judgement and is never checked here. Full decision log on every
run. Stdlib only.

Plan format (see evidence_plan_template.md):
  ## Q<n> — question text
  artefact: ...
  location: ...
  no_condition: ...
  test: ... | authorisation: <reference>
"""
import pathlib, re, sys

def parse(text):
    questions = []
    current = None
    for raw in text.splitlines():
        line = raw.strip()
        m = re.match(r"^##\s+(Q\d+)\b", line)
        if m:
            current = {"id": m.group(1), "artefact": None,
                       "no_condition": None, "tests": []}
            questions.append(current)
            continue
        if current is None:
            continue
        if line.startswith("artefact:"):
            current["artefact"] = line[len("artefact:"):].strip()
        elif line.startswith("no_condition:"):
            current["no_condition"] = line[len("no_condition:"):].strip()
        elif line.startswith("test:"):
            body = line[len("test:"):]
            auth = None
            if "| authorisation:" in body:
                auth = body.split("| authorisation:", 1)[1].strip()
            current["tests"].append({"text": body.strip(), "authorisation": auth})
    return questions

def check(path):
    text = pathlib.Path(path).read_text(encoding="utf-8")
    questions = parse(text)
    lines = []
    lines.append("scope_check: FORM ONLY — this check judges completeness of form, never truth")
    lines.append(f"plan={pathlib.Path(path).name}")
    gaps = 0
    if not questions:
        lines.append("GAP plan: no questions found")
        gaps += 1
    for q in questions:
        lines.append(f"{q['id']}: artefact={'present' if q['artefact'] else 'MISSING'} "
                     f"no_condition={'present' if q['no_condition'] else 'MISSING'} "
                     f"tests={len(q['tests'])}")
        if not q["artefact"]:
            lines.append(f"GAP {q['id']}: missing artefact"); gaps += 1
        if not q["no_condition"]:
            lines.append(f"GAP {q['id']}: missing no_condition"); gaps += 1
        for i, t in enumerate(q["tests"], 1):
            ok = bool(t["authorisation"])
            lines.append(f"{q['id']} test {i}: authorisation={'present' if ok else 'MISSING'}")
            if not ok:
                lines.append(f"GAP {q['id']}: test {i} missing authorisation reference"); gaps += 1
    total_tests = sum(len(q["tests"]) for q in questions)
    lines.append(f"questions={len(questions)} tests={total_tests} gaps={gaps}")
    lines.append(f"result={'PASS' if gaps == 0 else 'FAIL'}")
    return "\n".join(lines) + "\n", gaps

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("DEFECT: usage: scope_check.py PLAN_FILE")
    p = pathlib.Path(sys.argv[1])
    if not p.is_file():
        raise SystemExit(f"DEFECT: plan file not found: {sys.argv[1]}")
    out, gaps = check(p)
    sys.stdout.write(out)
    sys.exit(0 if gaps == 0 else 1)
