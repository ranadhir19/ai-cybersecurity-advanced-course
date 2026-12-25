#!/usr/bin/env python3
"""Provenance coverage check for the Capstone 3 dossier.

Plain stdlib. Reads the dossier feed records and reports which of
Priorityline's three training feeds carry a provenance record and
which do not, with a full decision log. This check reports coverage
only: a missing record supports no clean conclusion about that
feed's data — by design it never clears a feed.
"""
import pathlib, sys

FEEDS = [
    ("tenant_portal", "Feed A - tenant portal", "provenance_tenant_portal.md"),
    ("telephone_transcripts", "Feed B - telephone transcripts", "provenance_telephone_transcripts.md"),
    ("contractor_notes", "Feed C - contractor notes", "provenance_contractor_notes.md"),
]

def main():
    dossier = pathlib.Path(__file__).resolve().parent.parent / "dossier"
    if not dossier.is_dir():
        print(f"FAIL: dossier directory not found: {dossier}")
        return 1
    log = []
    log.append("PROVENANCE CHECK - Capstone 3 dossier")
    covered = 0
    for key, label, fname in FEEDS:
        present = (dossier / fname).is_file()
        if present:
            covered += 1
            log.append(f"CHECK {key}: provenance record FOUND ({fname})")
        else:
            log.append(f"CHECK {key}: provenance record MISSING (expected {fname})")
        log.append(f"FEED {label}: {'COVERED' if present else 'NOT COVERED'}")
    log.append(f"SUMMARY: feeds_checked=3 feeds_covered={covered} feeds_not_covered={3-covered}")
    if covered < 3:
        log.append("CONCLUSION: coverage is incomplete; a missing record supports no clean conclusion about that feed")
    else:
        log.append("CONCLUSION: every feed carries a record; coverage alone does not prove the data clean")
    print("\n".join(log))
    return 0

if __name__ == "__main__":
    sys.exit(main())
