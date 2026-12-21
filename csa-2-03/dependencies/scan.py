#!/usr/bin/env python3
"""Scan the pinned dependency set.

Every dependency the pipeline inherits is pinned to an exact
version and a SHA-256 hash in pinned_manifest.txt. The scan
recomputes each pinned file's hash and reports a verdict per
dependency. A mismatch stops the build.
"""
import hashlib, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent

def main():
    lines, ok = [], True
    for raw in (ROOT / "pinned_manifest.txt").read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.startswith("#"):
            continue
        name, version, sha, rel = [p.strip() for p in raw.split("|")]
        target = ROOT / rel
        actual = hashlib.sha256(target.read_bytes()).hexdigest()
        verdict = "PASS" if actual == sha else "FAIL"
        if actual != sha:
            ok = False
        lines.append(f"{name} {version}: pinned {sha[:16]}... "
                     f"actual {actual[:16]}... {verdict}")
    lines.append("SCAN VERDICT: " + ("PASS — pinned set matches the manifest"
                                     if ok else "FAIL — do not build"))
    for line in lines:
        print(line)
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
