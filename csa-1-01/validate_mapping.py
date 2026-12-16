#!/usr/bin/env python3
"""Form-only validator for CSA 1.01 dossier mappings.

This script checks FORM, not truth. It confirms that every ATLAS tactic
and technique identifier in a mapping exists in the bundled reference
list, that no mandatory field is empty, and that every beat of the
dossier is covered exactly once. It cannot judge whether a placement
is correct; a passing mapping is only well-formed enough to be
disagreed with precisely.

Lab model: provided fictional data only; only systems you own, or
systems you hold written permission to test.
"""
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
MANDATORY = ["beat_id", "beat_summary", "taxonomy_tag", "spine_phase",
             "atlas_tactic", "atlas_technique", "seam_note",
             "testable_mitigation", "hides_note"]


def load_reference():
    tactics, techniques = set(), set()
    with open(HERE / "atlas_reference.csv", newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            (tactics if row["kind"] == "tactic" else techniques).add(row["identifier"])
    return tactics, techniques


def dossier_beats(path):
    beats = []
    for line in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
        parts = line.split("|")
        if len(parts) == 3 and parts[0].strip().isalnum() and len(parts[0].strip()) <= 3:
            beats.append(parts[0].strip())
    return beats


def validate(mapping_path, dossier_path):
    tactics, techniques = load_reference()
    expected = dossier_beats(dossier_path)
    errors, seen = [], []
    with open(mapping_path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    for i, row in enumerate(rows, start=2):
        for field in MANDATORY:
            if not (row.get(field) or "").strip():
                errors.append(f"row {i}: mandatory field empty: {field}")
        if row.get("atlas_tactic", "").strip() not in tactics:
            errors.append(f"row {i}: unknown tactic identifier: {row.get('atlas_tactic')}")
        if row.get("atlas_technique", "").strip() not in techniques:
            errors.append(f"row {i}: unknown technique identifier: {row.get('atlas_technique')}")
        seen.append((row.get("beat_id") or "").strip())
    if sorted(seen) != sorted(expected):
        errors.append(f"beat coverage mismatch: mapping covers {sorted(seen)}, dossier has {sorted(expected)}")
    if len(seen) != len(set(seen)):
        errors.append("a beat is covered more than once")
    return errors, len(rows)


def main(argv):
    if len(argv) != 3:
        print("usage: validate_mapping.py <mapping.csv> <dossier.txt>")
        return 2
    errors, n = validate(argv[1], argv[2])
    name = pathlib.Path(argv[1]).name
    if errors:
        print(f"FAIL {name}")
        for e in errors:
            print("-", e)
        return 1
    print(f"PASS {name}: {n} rows, form valid, every dossier beat covered exactly once")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
