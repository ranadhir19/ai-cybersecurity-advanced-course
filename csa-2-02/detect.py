#!/usr/bin/env python3
"""Fenwick detection pack, in plain code (stdlib only).

One detection, stated plainly: the delivery service account
svc-deliver reads a mailbox outside its delivery job. Its delivery
mailboxes are deliveries@ and invoices@. Every alert carries its
reason -- the records and fields that produced it -- beside it; no
alert is a bare verdict. This script never reads labels.csv: a
detection that peeks at the answer key cannot be evaluated.
Rows whose mailbox field is absent (the delivery_pipeline source)
cannot be judged by this detection and are counted as invisible,
not as clear."""
import csv, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent
ACCOUNT = "svc-deliver"
DELIVERY = {"deliveries@fenwick.example", "invoices@fenwick.example"}
REQUIRED = ["event_id","timestamp","source","account","host","action","mailbox","bytes_out"]
def load(path):
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        for col in REQUIRED:
            if col not in (reader.fieldnames or []):
                print(f"FAIL: logs file is missing required column: {col}")
                sys.exit(1)
        return list(reader)
def main():
    data = ROOT/"data"/"logs.csv"
    out = ROOT/"reference_run"/"alerts.csv"
    log = ROOT/"reference_run"/"detect_log.txt"
    args = sys.argv[1:]
    if "--data" in args: data = pathlib.Path(args[args.index("--data")+1])
    if "--out" in args: out = pathlib.Path(args[args.index("--out")+1])
    if "--log" in args: log = pathlib.Path(args[args.index("--log")+1])
    rows = load(data)
    alerts, invisible = [], 0
    lines = []
    for r in rows:
        if r["account"] != ACCOUNT or r["action"] != "mailbox_read":
            continue
        if r["mailbox"] == "":
            invisible += 1
            lines.append(f"{r['event_id']} INVISIBLE source={r['source']} reason=mailbox field absent, detection cannot judge this read")
            continue
        if r["mailbox"] not in DELIVERY:
            reason = (f"account {ACCOUNT} read mailbox {r['mailbox']} at {r['timestamp']} "
                      f"from host {r['host']} via {r['source']}; mailbox is outside the "
                      f"delivery set (deliveries@, invoices@); bytes_out={r['bytes_out']}")
            alerts.append({**r, "reason": reason})
            lines.append(f"{r['event_id']} ALERT reason={reason}")
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out,"w",newline="",encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, lineterminator="\n", fieldnames=["event_id","timestamp","source","account","host","mailbox","bytes_out","reason"])
        wr.writeheader()
        for a in alerts:
            wr.writerow({k: a[k] for k in ["event_id","timestamp","source","account","host","mailbox","bytes_out","reason"]})
    lines.append(f"TOTAL rows={len(rows)} alerts={len(alerts)} invisible_svc_reads={invisible}")
    log.parent.mkdir(parents=True, exist_ok=True)
    log.write_text("\n".join(lines)+"\n", encoding="utf-8")
    print("\n".join(lines))
    return 0
if __name__ == "__main__":
    sys.exit(main())
