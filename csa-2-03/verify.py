#!/usr/bin/env python3
"""Verify before any loading — and refuse on failure.

Reads the artefact and its signature manifest, recomputes the
hash and the signature, and writes a decision log line for the
verdict. A mismatch is a refusal, exit 1, with the defect named.
Deployment in this exercise means: verification first, loading
only on a pass.
"""
import hashlib, hmac, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from sign import DEMO_KEY

def verify(artefact_path, manifest_path):
    artefact_path, manifest_path = pathlib.Path(artefact_path), pathlib.Path(manifest_path)
    if not manifest_path.exists():
        return 1, [f"REFUSE {artefact_path.name}: missing signature manifest"]
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    data = artefact_path.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    lines = [f"artefact: {artefact_path.name}", f"artefact_sha256: {sha}"]
    if sha != manifest["artefact_sha256"]:
        lines.append("hash check: FAIL (artefact differs from the signed copy)")
        lines.append("VERDICT: REFUSE — do not load")
        return 1, lines
    lines.append("hash check: PASS")
    sig = hmac.new(DEMO_KEY, data, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig, manifest["signature"]):
        lines.append("signature check: FAIL")
        lines.append("VERDICT: REFUSE — do not load")
        return 1, lines
    lines.append("signature check: PASS")
    lines.append("VERDICT: PASS — may load")
    return 0, lines

def main(argv):
    tampered = "--tampered" in argv
    folder = ROOT / ("tampered" if tampered else "artefact")
    code, lines = verify(folder / "artefact.json",
                         folder / "artefact.manifest.json")
    for line in lines:
        print(line)
    return code

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
