#!/usr/bin/env python3
"""Validate the Introduction companion material for the Advanced AI and Cybersecurity course."""
import pathlib, py_compile, sys
ROOT = pathlib.Path(__file__).resolve().parent
REPO_URL = "https://github.com/ranadhir19/ai-cybersecurity-advanced-course"
REQUIRED = ["README.md", "exercise_readiness_self_check.md",
            "templates/review_template.md",
            "templates/detection_pack_harness_report.md",
            "templates/assessment_finding_template.md", "validate.py"]
def main():
    errors = []
    for rel in REQUIRED:
        p = ROOT / rel
        if not p.exists() or p.stat().st_size == 0:
            errors.append(f"missing or empty: {rel}")
    readme = (ROOT / "README.md").read_text(encoding="utf-8") if (ROOT / "README.md").exists() else ""
    if REPO_URL not in readme:
        errors.append("repository URL not found in README.md")
    for p in ROOT.rglob("*.py"):
        try:
            py_compile.compile(str(p), doraise=True)
        except Exception as e:
            errors.append(f"compile failed: {p.name}: {e}")
    for p in ROOT.rglob("*"):
        if p.is_file() and "__pycache__" not in p.parts:
            t = p.read_text(encoding="utf-8", errors="ignore")
            markers = ["TO"+"DO_"+"PLACE"+"HOLDER", "Lor"+"em ip"+"sum", "XX"+"X_PLACE"+"HOLDER"]
            for marker in markers:
                if marker in t:
                    errors.append(f"placeholder marker {marker} in {p.relative_to(ROOT)}")
    if errors:
        print("FAIL"); [print("-", e) for e in errors]; return 1
    print("PASS: introduction companion material valid"); return 0
if __name__ == "__main__":
    sys.exit(main())
