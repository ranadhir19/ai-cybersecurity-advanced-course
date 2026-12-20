#!/usr/bin/env python3
"""Evaluation harness for the Fenwick pack (stdlib only).

The analyst budget is fixed BEFORE the run: BUDGET = 5 alerts.
The harness replays the pack's alerts (in the order detect.py
raised them) against the labelled history and reports precision
at that budget, plus the misses it can see: labelled findings that
raised no alert. A finding hidden by the absent mailbox field is
reported as a miss with its cause named -- a measured gap, not an
anecdote. detect.py never reads the labels; this harness reads
them only after the pack has run."""
import csv, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent
BUDGET = 5
def read_csv(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))
def main():
    alerts_path = ROOT/"reference_run"/"alerts.csv"
    labels_path = ROOT/"data"/"labels.csv"
    logs_path = ROOT/"data"/"logs.csv"
    log_out = ROOT/"reference_run"/"log.txt"
    args = sys.argv[1:]
    if "--alerts" in args: alerts_path = pathlib.Path(args[args.index("--alerts")+1])
    if "--log" in args: log_out = pathlib.Path(args[args.index("--log")+1])
    alerts = read_csv(alerts_path)
    labels = {r["event_id"]: r["label"] for r in read_csv(labels_path)}
    logs = {r["event_id"]: r for r in read_csv(logs_path)}
    judged = alerts[:BUDGET]
    tp = sum(1 for a in judged if labels.get(a["event_id"]) == "finding")
    fp = [a["event_id"] for a in judged if labels.get(a["event_id"]) != "finding"]
    alerted = {a["event_id"] for a in alerts}
    misses = []
    for eid, lab in sorted(labels.items()):
        if lab == "finding" and eid not in alerted:
            cause = "mailbox field absent (delivery_pipeline)" if logs[eid]["mailbox"] == "" else "no alert raised"
            misses.append((eid, cause))
    lines = [
        f"BUDGET fixed before the run: {BUDGET} alerts",
        f"ALERTS raised by the pack: {len(alerts)}",
        f"PRECISION at budget {BUDGET}: {tp} of {len(judged)}",
        f"FALSE POSITIVES within budget: {', '.join(fp) if fp else 'none'}",
        f"MISSES visible in labelled history: {len(misses)}",
    ]
    for eid, cause in misses:
        lines.append(f"MISS {eid} cause={cause}")
    lines.append("NOTE precision is priced only at the stated budget; recall is not claimed, because the labelled history is the provided sample, not the whole estate")
    log_out.parent.mkdir(parents=True, exist_ok=True)
    log_out.write_text("\n".join(lines)+"\n", encoding="utf-8")
    print("\n".join(lines))
    return 0
if __name__ == "__main__":
    sys.exit(main())
