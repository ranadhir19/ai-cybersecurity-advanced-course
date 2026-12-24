#!/usr/bin/env python3
"""Build the Northmere governance pack from the provided records.

Reads provided_records.json (the provided estate material) and writes
the five built documents into an output directory:

  rmf_mapping.md               Govern band, Map card, Measure line
                               and Manage queue per system. Silences
                               in the records are recorded as gaps,
                               never filled by invention.
  incident_check.txt           The incident-report template checked
                               field by field against the provided
                               sample incident record.
  debt_register.md             The register mined from the records:
                               undocumented changes, stale
                               measurements, unowned boundaries,
                               unpinned dependencies, logging gaps.
  crypto_agility_inventory.md  Where the estate's cryptography
                               lives, prioritised by the
                               confidentiality lifetime of the data.
  shadow_census.md             Each unapproved tool found in the
                               expense and survey records, with its
                               decision: mapped or retired.

Usage:
  python3 build_pack.py [--out DIR] [--drop evaluation_history]

--drop evaluation_history rebuilds the pack as if the evaluation
history record had never been provided (the Part 3 exercise): the
stale-measurement entries and the Measure lines that rest on the
evaluation record disappear, and the mapping records the absence.
Any other --drop value is rejected.
"""
import argparse, json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent


def load(drop=None):
    data = json.loads((HERE / "provided_records.json").read_text(encoding="utf-8"))
    if drop == "evaluation_history":
        data["evaluation_history"] = []
    return data


def system_name(data, sid):
    for s in data["systems"]:
        if s["id"] == sid:
            return s["name"]
    return sid


def build_mapping(data):
    lines = ["# Northmere Housing — RMF Mapping (built from the provided records)",
             "",
             "Framework: the NIST AI Risk Management Framework, named as a",
             "citation. Its functions are described in this course's own",
             "words. The framework is voluntary guidance; nothing in this",
             "mapping is a certification, and the framework has no pass mark.",
             "",
             "## Govern band (cross-cutting rules every function obeys)",
             "",
             "- Every system has a named owner, or the absence is a gap.",
             "- Every input boundary has a named owner, or the absence is a gap.",
             "- No change takes effect without a recorded approver.",
             "- A silence in the records is recorded as a gap, never filled",
             "  by invention.",
             ""]
    evals = {e["system"]: e for e in data["evaluation_history"]}
    for s in data["systems"]:
        lines.append(f"## {s['name']}")
        lines.append("")
        lines.append("Map card:")
        lines.append(f"- Owner: {s['owner']}")
        lines.append(f"- Purpose: {s['purpose']}")
        lines.append(f"- Inputs: {s['inputs']}")
        if s["boundary_owner"]:
            lines.append(f"- Input boundary owner: {s['boundary_owner']}")
        else:
            lines.append("- Input boundary owner: GAP — no owner recorded "
                         "for this boundary (see debt register D-UNOWNED).")
        lines.append("")
        lines.append("Measure line:")
        e = evals.get(s["id"])
        if e is None:
            lines.append("- GAP — no evaluation record was provided for "
                         "this system; its current performance is unknown "
                         "and no Measure claim is made.")
        else:
            lines.append(f"- Last measured: {e['last_measured']}.")
            lines.append(f"- Status: {e['status']}. Trigger: {e['trigger']}.")
            if e["status"] == "stale":
                lines.append("- This measurement is stale (see debt "
                             "register D-STALE).")
        lines.append("")
        lines.append("Manage queue:")
        queue = manage_entries(data, s["id"])
        if queue:
            for q in queue:
                lines.append(f"- {q}")
        else:
            lines.append("- No open register entries for this system.")
        lines.append("")
    return "\n".join(lines) + "\n"


def debt_entries(data):
    """Mine the register from the records. Returns list of dicts."""
    entries = []
    for ch in data["change_log"]:
        if ch["approver"] is None:
            entries.append({
                "category": "undocumented_change",
                "system": ch["system"],
                "liability": f"Change {ch['id']} ({system_name(data, ch['system'])}): {ch['description']} No approver is recorded.",
                "interest": "An unapproved change can silently move a safety-relevant boundary; nobody can say what the system was agreed to do.",
                "owner": "System owner of record",
                "paydown": "Reconstruct the change from the deployment record, record a retrospective approval or revert it, and require an approver field on every future change."})
    for e in data["evaluation_history"]:
        if e["status"] == "stale":
            entries.append({
                "category": "stale_measurement",
                "system": e["system"],
                "liability": f"{system_name(data, e['system'])} was measured {e['last_measured']}; its current error rate is unknown.",
                "interest": "Decisions are being ranked by a measurement of a population that no longer exists; the error falls on the cases least like the old ones.",
                "owner": "System owner of record",
                "paydown": "Re-measure against current records and set a re-measure trigger."})
    for s in data["systems"]:
        if s["boundary_owner"] is None:
            entries.append({
                "category": "unowned_boundary",
                "system": s["id"],
                "liability": f"{s['name']}: nobody owns the input boundary, so untrusted material enters with no named person responsible for what it may instruct.",
                "interest": "Injected instructions in supplier documents have no accountable checkpoint before the agent acts on them.",
                "owner": "To be named by the Govern band",
                "paydown": "Name a boundary owner and record the boundary rules they enforce."})
        for d in s["dependencies"]:
            if not d["pinned"]:
                entries.append({
                    "category": "unpinned_dependency",
                    "system": s["id"],
                    "liability": f"{s['name']}: the dependency '{d['name']}' is not pinned to a version.",
                    "interest": "A silent upstream change can alter scoring behaviour with no change record anywhere in the estate.",
                    "owner": "System owner of record",
                    "paydown": "Pin the dependency, record the version, and add a change trigger on upgrade."})
    for f in data["sample_incident"]["fields"]:
        if not f["available"]:
            entries.append({
                "category": "logging_gap",
                "system": "estate",
                "liability": f"The incident-report field '{f['field']}' cannot be filled: the {f['record']} does not exist or is not kept.",
                "interest": "An incident that cannot be reconstructed cannot be reported honestly, whatever the reporting duty turns out to be.",
                "owner": "Platform Engineer (recorded)",
                "paydown": f"Start keeping the {f['record']} and re-check the template against it."})
    return entries


def manage_entries(data, sid):
    out = []
    for e in debt_entries(data):
        if e["system"] == sid:
            out.append(f"[{e['category']}] {e['paydown']}")
    return out


def build_register(data):
    entries = debt_entries(data)
    lines = ["# Northmere Housing — Security Debt Register (built from the provided records)",
             "",
             "Mined from the change log, the evaluation history, the estate",
             "inventory and the sample incident check — not brainstormed.",
             "Each entry: liability, its security interest, its owner, its",
             "pay-down action, and the date it was recognised (the build",
             "date of this pack).",
             ""]
    cats = ["undocumented_change", "stale_measurement", "unowned_boundary",
            "unpinned_dependency", "logging_gap"]
    counts = {c: 0 for c in cats}
    n = 0
    for c in cats:
        for e in entries:
            if e["category"] == c:
                n += 1
                counts[c] += 1
                lines.append(f"## D-{n:02d} [{c}] {system_name(data, e['system'])}")
                lines.append(f"- Liability: {e['liability']}")
                lines.append(f"- Security interest: {e['interest']}")
                lines.append(f"- Owner: {e['owner']}")
                lines.append(f"- Pay-down action: {e['paydown']}")
                lines.append("- Date recognised: at this pack build.")
                lines.append("")
    lines.append("## Counts by category")
    for c in cats:
        lines.append(f"- {c}: {counts[c]}")
    lines.append(f"- total: {n}")
    lines.append("")
    return "\n".join(lines) + "\n", counts, n


def build_incident_check(data):
    lines = ["Northmere Housing — incident-report template check",
             "Template checked field by field against the provided sample",
             "incident record. A field no record can fill is a logging gap",
             "and is registered as debt; it is never filled by invention.",
             "",
             f"Sample incident: {data['sample_incident']['summary']}",
             ""]
    fillable = 0
    for f in data["sample_incident"]["fields"]:
        state = "FILLABLE" if f["available"] else "NOT FILLABLE"
        if f["available"]:
            fillable += 1
        lines.append(f"- {f['field']}: filled from the {f['record']} — {state}")
    total = len(data["sample_incident"]["fields"])
    lines.append("")
    lines.append(f"fillable={fillable} not_fillable={total - fillable} total={total}")
    return "\n".join(lines) + "\n"


def build_crypto(data):
    lines = ["# Northmere Housing — Crypto-Agility Inventory (built from the provided records)",
             "",
             "No algorithm is replaced by this inventory and none is named",
             "as broken. The deliverable is knowing where the estate's",
             "cryptography lives, who can change it, and how long the data",
             "it protects must stay confidential. Priority rule: data that",
             "must stay secret for ten years or more is where",
             "harvest-now-decrypt-later bites today, so agility is bought",
             "there first; shorter-lived data waits its turn.",
             ""]
    rows = []
    for s in data["systems"]:
        for c in s["crypto"]:
            rows.append((s["name"], c))
    rows.sort(key=lambda r: -r[1]["lifetime_years"])
    for name, c in rows:
        priority = "AGILITY FIRST" if c["lifetime_years"] >= 10 else "in turn"
        lines.append(f"- {name} — {c['use']}: {c['family']}; configured by "
                     f"{c['config_owner']}; change route: {c['change_route']}; "
                     f"confidentiality lifetime {c['lifetime_years']} years "
                     f"({c['lifetime_note']}) — priority: {priority}.")
    lines.append("")
    return "\n".join(lines) + "\n"


def build_census(data):
    lines = ["# Northmere Housing — Shadow-AI Census (built from the provided records)",
             "",
             "Source records: expense claims and the staff survey. Each tool",
             "found is either mapped (brought onto the estate map with an",
             "owner and a data rule) or retired (use stopped, data",
             "retrieved). There is no third outcome.",
             ""]
    mapped = retired = 0
    for t in data["shadow_records"]:
        lines.append(f"## {t['tool']}")
        lines.append(f"- Found in: {t['found_in']}.")
        lines.append(f"- Data it holds: {t['data']}.")
        if t["owner_candidate"]:
            mapped += 1
            lines.append(f"- Decision: MAPPED — owner {t['owner_candidate']}; "
                         "data rule: case notes may be processed only under "
                         "the arrears system's data rule, and the tool is "
                         "added to the estate inventory.")
        else:
            retired += 1
            lines.append("- Decision: RETIRED — no owner could be named for "
                         "personal data on an unapproved tool; use stops and "
                         "the tenant call notes are retrieved into the "
                         "message store.")
        lines.append("")
    lines.append(f"mapped={mapped} retired={retired} total={mapped + retired}")
    lines.append("")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None)
    ap.add_argument("--drop", default=None)
    args = ap.parse_args()
    if args.drop not in (None, "evaluation_history"):
        print(f"FAIL: unknown --drop value: {args.drop}", file=sys.stderr)
        return 1
    data = load(args.drop)
    out = pathlib.Path(args.out) if args.out else HERE.parent / "reference_run"
    out.mkdir(parents=True, exist_ok=True)
    (out / "rmf_mapping.md").write_text(build_mapping(data), encoding="utf-8")
    (out / "incident_check.txt").write_text(build_incident_check(data), encoding="utf-8")
    register, counts, total = build_register(data)
    (out / "debt_register.md").write_text(register, encoding="utf-8")
    (out / "crypto_agility_inventory.md").write_text(build_crypto(data), encoding="utf-8")
    (out / "shadow_census.md").write_text(build_census(data), encoding="utf-8")
    summary = ["CSA 3.02 governance pack — reference build summary",
               f"systems_mapped={len(data['systems'])}",
               f"debt_total={total}"]
    for c in ["undocumented_change", "stale_measurement", "unowned_boundary",
              "unpinned_dependency", "logging_gap"]:
        summary.append(f"debt_{c}={counts[c]}")
    (out / "reference_run.txt").write_text("\n".join(summary) + "\n", encoding="utf-8")
    print("\n".join(summary))
    return 0


if __name__ == "__main__":
    sys.exit(main())
