#!/usr/bin/env python3
"""Generate the synthetic Marshgate telemetry lake (seed 20261220).

Standard library only. One row per session: the authentication,
host and file-share fields a hunt needs, joined for teaching.
The ground_truth column is a marking label only; hunt.py never
reads it for scoring.
"""
import csv
import pathlib
import random

OUT = pathlib.Path(__file__).resolve().parent / "sessions.csv"
ROUTINE = [
    # account, usual hours, usual hosts, usual shares
    ("ops.ana", [9, 10, 11, 14, 15], ["WS-01", "WS-02"],
     ["intake", "dispatch"]),
    ("eng.ben", [8, 9, 10, 16, 17], ["WS-03", "WS-04"],
     ["maintenance", "intake"]),
    ("vendor.maint", [9, 10, 11, 12], ["VPN-GW"],
     ["maintenance"]),
    ("scanner.svc", [6, 7, 18, 19], ["SCAN-01"],
     ["inventory"]),
]

def main():
    rng = random.Random(20261220)
    rows = []
    n = 0
    for period, count in (("history", 8), ("hunt_week", 3)):
        for account, hours, hosts, shares in ROUTINE:
            for _ in range(count):
                n += 1
                rows.append({
                    "session_id": f"S-{n:03d}", "account": account,
                    "period": period,
                    "hour": rng.choice(hours),
                    "host": rng.choice(hosts),
                    "shares": ";".join(rng.sample(shares,
                                                  len(shares))),
                    "ground_truth": "routine",
                })
    rows.append({"session_id": "ENG-207", "account": "eng.ben",
                 "period": "hunt_week", "hour": 2, "host": "WS-09",
                 "shares": "maintenance",
                 "ground_truth": "dead_end"})
    rows.append({"session_id": "SCAN-311", "account": "scanner.svc",
                 "period": "hunt_week", "hour": 3, "host": "SCAN-01",
                 "shares": "inventory;intake;dispatch",
                 "ground_truth": "dead_end"})
    rows.append({"session_id": "VEND-104", "account": "vendor.maint",
                 "period": "hunt_week", "hour": 23, "host": "WS-07",
                 "shares": "payroll;dispatch;intake",
                 "ground_truth": "finding"})
    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=[
            "session_id", "account", "period", "hour", "host",
            "shares", "ground_truth"])
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {len(rows)} sessions to {OUT.name}")

if __name__ == "__main__":
    main()
