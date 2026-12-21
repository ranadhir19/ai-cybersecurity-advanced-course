#!/usr/bin/env python3
"""Branton Vale harness: rank alerts, price precision at a fixed
analyst budget, write a full decision log.
Budget = 5 alerts. Stdlib only.
By design this harness states that recall is not estimable from the
shipped labelled sample, whose labels cover legacy-rule alerts only."""
import csv, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent
BUDGET = 5
REQUIRED = ["alert_id","detection","event_ref","score","label"]
def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        missing = [c for c in REQUIRED if c not in (r.fieldnames or [])]
        if missing:
            print(f"FAIL: labels file is missing required column(s): {', '.join(missing)}")
            sys.exit(1)
        rows = list(r)
    for row in rows:
        row["score"] = int(row["score"])
    return rows
def main():
    labels_path = pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"labelled_sample"/"labels.csv"
    out = pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else ROOT/"harness_log.txt"
    rows = load(labels_path)
    ranked = sorted(rows, key=lambda r: (-r["score"], r["alert_id"]))
    lines = []
    lines.append("Branton Vale harness — decision log")
    lines.append(f"Analyst budget: {BUDGET} alerts (fixed)")
    lines.append(f"Labelled alerts ranked: {len(ranked)}")
    lines.append("Recall: NOT ESTIMABLE from the shipped labelled sample (labels cover legacy-rule alerts only).")
    lines.append("Ranking:")
    tp=0
    for i,row in enumerate(ranked,1):
        inside = i<=BUDGET
        if inside and row["label"]=="true_positive": tp+=1
        lines.append(f"{i}. {row['alert_id']} detection={row['detection']} event={row['event_ref']} score={row['score']} label={row['label']} inside_budget={'yes' if inside else 'no'}")
    prec = tp/BUDGET
    lines.append(f"True positives inside budget: {tp} of {BUDGET}")
    lines.append(f"Precision at budget {BUDGET}: {prec:.3f} ({tp}/{BUDGET} = {prec*100:.1f}%)")
    text="\n".join(lines)+"\n"
    out.write_text(text, encoding="utf-8")
    print(text, end="")
    return 0
if __name__=="__main__":
    sys.exit(main())
