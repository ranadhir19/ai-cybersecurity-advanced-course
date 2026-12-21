#!/usr/bin/env python3
"""Signed provenance records for the provided media in this folder.

Plain attach and check tool, standard library only. A record states, in
plain fields, what created the file, when, and what processing steps
followed, and is signed with an HMAC over the record fields and the
file hash, using a sandbox demo key printed in this source and labelled
as such. The checker reports exactly one of three outcomes:

- consistent: a record is present, its signature verifies, and the
  file hash still matches the record;
- changed since record: a record is present and its signature
  verifies, but the file hash no longer matches;
- no record: reported as UNKNOWN, never as false. Absence of
  provenance is not evidence of forgery, and this tool refuses the
  stronger claim.

Running this file checks the three staged cases in provided_media/.
"""
import hashlib, hmac, json, pathlib, sys

DEMO_KEY = b"csa-2-04-sandbox-demo-key-protects-nothing-outside-this-exercise"
CREATOR = "Harbourline Assist course sandbox (fictional, course-created)"
CREATED_AT = "2026-12-20T00:00:00Z"
STEPS = ["created in the course sandbox", "no external processing"]
ROOT = pathlib.Path(__file__).resolve().parent
MEDIA = ROOT / "provided_media"


def file_hash(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def sign(record):
    canonical = json.dumps({k: record[k] for k in ("file", "creator", "created_at", "steps", "file_sha256")},
                           sort_keys=True, separators=(",", ":"))
    return hmac.new(DEMO_KEY, canonical.encode("utf-8"), hashlib.sha256).hexdigest()


def make_record(path):
    path = pathlib.Path(path)
    record = {"file": path.name, "creator": CREATOR, "created_at": CREATED_AT,
              "steps": list(STEPS), "file_sha256": file_hash(path)}
    record["signature"] = sign(record)
    return record


def check(path, record_path=None):
    """Return (outcome, lines). outcome is consistent, changed or unknown."""
    path = pathlib.Path(path)
    record_path = pathlib.Path(record_path) if record_path else path.with_name(path.name + ".prov.json")
    lines = [f"CHECK {path.name}"]
    if not record_path.exists():
        lines.append("record: none present")
        lines.append("OUTCOME: UNKNOWN - no record present; absence of provenance is not evidence of forgery")
        return "unknown", lines
    record = json.loads(record_path.read_text(encoding="utf-8"))
    genuine = hmac.compare_digest(record.get("signature", ""), sign(record))
    lines.append(f"record: present (from {record_path.name}), signature check: {'PASS' if genuine else 'FAIL'}")
    if not genuine:
        lines.append("OUTCOME: UNKNOWN - the record itself does not verify, so it establishes nothing")
        return "unknown", lines
    current = file_hash(path)
    if current == record["file_sha256"]:
        lines.append("file hash check: PASS (file matches the record)")
        lines.append("OUTCOME: CONSISTENT - record present and consistent")
        return "consistent", lines
    lines.append("file hash check: FAIL (file differs from the record)")
    lines.append("OUTCOME: CHANGED SINCE RECORD - the file has changed since the record was written")
    return "changed", lines


def main():
    cases = [
        (MEDIA / "intake_note.txt", None),
        (MEDIA / "records_summary_changed.txt", MEDIA / "records_summary.txt.prov.json"),
        (MEDIA / "payments_memo.txt", None),
    ]
    out = []
    for path, record_path in cases:
        _, lines = check(path, record_path)
        out.extend(lines)
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
