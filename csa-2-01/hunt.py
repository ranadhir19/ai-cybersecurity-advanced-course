#!/usr/bin/env python3
"""Rank Marshgate sessions by departure from each account's own
history, on hour, host and shares, with reasons beside every score.

Standard library only. The ground_truth column is never read for
scoring; it is used only after ranking, to price precision at the
stated budget in the log.
"""
import argparse
import csv
import pathlib
import sys
from collections import Counter, defaultdict

REQUIRED = ["session_id", "account", "period", "hour", "host",
            "shares", "ground_truth"]
DEFAULT_DATA = pathlib.Path(__file__).resolve().parent / "data" / "sessions.csv"

def load(path):
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
        if missing:
            print(f"FAIL: {pathlib.Path(path).name} is missing required column(s): {', '.join(missing)}")
            sys.exit(1)
        return list(reader)

def score(rows):
    by_account = defaultdict(list)
    for r in rows:
        if r["period"] == "history":
            by_account[r["account"]].append(r)
    profiles = {}
    for account, rs in by_account.items():
        hours = Counter(int(r["hour"]) for r in rs)
        hosts = Counter(r["host"] for r in rs)
        shares = Counter()
        for r in rs:
            for s in r["shares"].split(";"):
                shares[s] += 1
        total = len(rs)
        profiles[account] = {
            "usual_hours": {h for h, c in hours.items() if c >= 2},
            "usual_hosts": {h for h, c in hosts.items() if c >= 2},
            "usual_shares": {s for s, c in shares.items() if c >= 2},
        }
    ranked = []
    for r in [x for x in rows if x["period"] == "hunt_week"]:
        p = profiles[r["account"]]
        reasons = []
        s = 0
        hour = int(r["hour"])
        if hour not in p["usual_hours"]:
            s += 2
            reasons.append(f"hour {hour} outside the account's usual hours {sorted(p['usual_hours'])}")
        if r["host"] not in p["usual_hosts"]:
            s += 2
            reasons.append(f"host {r['host']} not among the account's usual hosts {sorted(p['usual_hosts'])}")
        new_shares = [x for x in r["shares"].split(";") if x not in p["usual_shares"]]
        if new_shares:
            s += len(new_shares)
            reasons.append(f"shares not in the account's usual set: {', '.join(new_shares)}")
        if not reasons:
            reasons.append("no departure on hour, host or shares")
        ranked.append({**r, "score": s, "reasons": " | ".join(reasons)})
    ranked.sort(key=lambda r: (-r["score"], r["session_id"]))
    return ranked

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=str(DEFAULT_DATA))
    ap.add_argument("--budget", type=int, default=5)
    ap.add_argument("--out", default="ranked.csv")
    ap.add_argument("--log", default="log.txt")
    args = ap.parse_args()
    rows = load(args.data)
    ranked = score(rows)
    with open(args.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["rank", "session_id", "account", "score", "reasons"])
        w.writeheader()
        for i, r in enumerate(ranked, 1):
            w.writerow({"rank": i, "session_id": r["session_id"],
                        "account": r["account"], "score": r["score"],
                        "reasons": r["reasons"]})
    reviewed = ranked[:args.budget]
    findings = sum(1 for r in reviewed if r["ground_truth"] == "finding")
    dead = sum(1 for r in reviewed if r["ground_truth"] == "dead_end")
    lines = [
        "CSA 2.01 reference hunt — Marshgate lake",
        f"sessions scored (hunt_week only; profiles from history rows): {len(ranked)}",
        f"analyst budget (stated before the run): {args.budget} sessions",
        "ranked list (score, session, account, reasons):",
    ]
    for i, r in enumerate(ranked, 1):
        lines.append(f"{i}. score={r['score']} {r['session_id']} {r['account']} — {r['reasons']}")
    vendor_rank = next(i for i, r in enumerate(ranked, 1) if r["session_id"] == "VEND-104")
    lines += [
        f"reviewed at budget: {len(reviewed)}",
        f"findings in budget: {findings}",
        f"dead ends in budget: {dead}",
        f"precision at budget: {findings} of {len(reviewed)} reviewed sessions became findings",
        f"vendor session VEND-104 rank: {vendor_rank}",
        "handover: the finding session, its records and its dead ends go to the analyst; the hunt declares no incident",
    ]
    pathlib.Path(args.log).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))

if __name__ == "__main__":
    main()
