#!/usr/bin/env python3
"""Sign the packaged artefact.

Sandbox demonstration only: the signing key below is printed in
the source on purpose, so a learner can recompute the signature
by hand. It protects nothing outside this exercise; a production
pipeline keeps its key in a managed key store.
"""
import hashlib, hmac, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent
DEMO_KEY = b"ternwick-sandbox-demo-key-not-a-secret"

def sign_file(artefact_path, manifest_path):
    data = pathlib.Path(artefact_path).read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    sig = hmac.new(DEMO_KEY, data, hashlib.sha256).hexdigest()
    manifest = {"artefact": pathlib.Path(artefact_path).name,
                "artefact_sha256": sha,
                "algorithm": "HMAC-SHA256 (sandbox demo key)",
                "signature": sig}
    pathlib.Path(manifest_path).write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n",
        encoding="utf-8")
    return manifest

def main():
    manifest = sign_file(ROOT / "artefact" / "artefact.json",
                         ROOT / "artefact" / "artefact.manifest.json")
    print(f"SIGNED {manifest['artefact']}")
    print(f"artefact_sha256: {manifest['artefact_sha256']}")
    print(f"signature: {manifest['signature']}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
