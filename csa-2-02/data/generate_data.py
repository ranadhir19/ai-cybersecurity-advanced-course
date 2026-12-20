#!/usr/bin/env python3
"""Generate the Fenwick Harbourside synthetic log set (fixed, no seed
needed: the rows are an explicit authored list, so the set is stable
by construction). Stdlib only. Two sources feed one unified log:
mail_gateway rows carry the mailbox field; delivery_pipeline rows
had that field dropped in normalisation, so their mailbox value is
empty -- the visibility failure this topic is about, named in
PROVENANCE.md. Labels live in a separate file the detection never
reads; the harness reads them only after the pack has run."""
import csv, pathlib
HERE = pathlib.Path(__file__).resolve().parent
# event_id, timestamp, source, account, host, action, mailbox, bytes_out
ROWS = [
 ("E01","2026-11-02T08:12","mail_gateway","svc-deliver","WS-DELIV-01","mailbox_read","deliveries@fenwick.example",1200),
 ("E02","2026-11-02T08:31","mail_gateway","a.patel","WS-OPS-04","mailbox_read","a.patel@fenwick.example",3400),
 ("E03","2026-11-02T09:05","delivery_pipeline","svc-deliver","WS-DELIV-01","mailbox_read","",1500),
 ("E04","2026-11-02T10:44","mail_gateway","svc-deliver","WS-DELIV-01","mailbox_read","invoices@fenwick.example",980),
 ("E05","2026-11-03T02:17","mail_gateway","svc-deliver","WS-DELIV-01","mailbox_read","exec@fenwick.example",22100),
 ("E06","2026-11-03T08:02","mail_gateway","j.okafor","WS-FIN-02","mailbox_read","j.okafor@fenwick.example",4100),
 ("E07","2026-11-03T11:26","mail_gateway","svc-deliver","WS-DELIV-01","mailbox_read","deliveries@fenwick.example",1100),
 ("E08","2026-11-03T15:40","delivery_pipeline","svc-deliver","WS-DELIV-01","mailbox_read","",1700),
 ("E09","2026-11-04T03:08","mail_gateway","svc-deliver","WS-DELIV-01","mailbox_read","finance@fenwick.example",19800),
 ("E10","2026-11-04T08:19","mail_gateway","m.reyes","WS-HR-01","mailbox_read","m.reyes@fenwick.example",2900),
 ("E11","2026-11-04T12:33","mail_gateway","svc-deliver","WS-DELIV-01","mailbox_read","invoices@fenwick.example",1050),
 ("E12","2026-11-04T18:51","mail_gateway","svc-deliver","WS-DELIV-01","file_share_read","",6400),
 ("E13","2026-11-05T08:07","mail_gateway","svc-deliver","WS-DELIV-01","mailbox_read","deliveries@fenwick.example",1300),
 ("E14","2026-11-05T01:54","mail_gateway","svc-deliver","WS-DELIV-01","mailbox_read","hr@fenwick.example",17400),
 ("E15","2026-11-05T09:22","mail_gateway","t.lindqvist","WS-OPS-07","mailbox_read","t.lindqvist@fenwick.example",3600),
 ("E16","2026-11-05T13:15","delivery_pipeline","a.patel","WS-OPS-04","mailbox_read","",2800),
 ("E17","2026-11-06T08:26","mail_gateway","svc-deliver","WS-DELIV-01","mailbox_read","invoices@fenwick.example",990),
 ("E18","2026-11-06T02:41","delivery_pipeline","svc-deliver","WS-DELIV-01","mailbox_read","",21300),
 ("E19","2026-11-06T09:03","mail_gateway","svc-deliver","WS-DELIV-01","mailbox_read","deliveries@fenwick.example",1250),
 ("E20","2026-11-07T08:00","mail_gateway","svc-deliver","WS-DELIV-01","mailbox_read","archive@fenwick.example",8600),
 ("E21","2026-11-07T10:18","mail_gateway","j.okafor","WS-FIN-02","mailbox_read","j.okafor@fenwick.example",3900),
 ("E22","2026-11-08T03:29","delivery_pipeline","svc-deliver","WS-DELIV-01","mailbox_read","",18900),
 ("E23","2026-11-08T08:44","mail_gateway","svc-deliver","WS-DELIV-01","mailbox_read","deliveries@fenwick.example",1180),
 ("E24","2026-11-08T14:57","mail_gateway","m.reyes","WS-HR-01","mailbox_read","m.reyes@fenwick.example",3100),
 ("E25","2026-11-09T08:05","mail_gateway","svc-deliver","WS-DELIV-01","mailbox_read","deliveries-backup@fenwick.example",7200),
 ("E26","2026-11-09T11:31","mail_gateway","svc-deliver","WS-DELIV-01","mailbox_read","invoices@fenwick.example",1010),
 ("E27","2026-11-09T16:12","delivery_pipeline","svc-deliver","WS-DELIV-01","mailbox_read","",1600),
 ("E28","2026-11-10T08:21","mail_gateway","a.patel","WS-OPS-04","mailbox_read","a.patel@fenwick.example",3300),
]
# Labels: the five planted findings are the svc-deliver reads outside
# its delivery job. E20 (monthly archive job) and E25 (backup check)
# are benign by ground truth even though they look alike -- that is
# what makes them honest false positives for a mailbox-only rule.
FINDINGS = {"E05","E09","E14","E18","E22"}
def main():
    with open(HERE/"logs.csv","w",newline="",encoding="utf-8") as fh:
        wr = csv.writer(fh, lineterminator="\n")
        wr.writerow(["event_id","timestamp","source","account","host","action","mailbox","bytes_out"])
        wr.writerows(ROWS)
    with open(HERE/"labels.csv","w",newline="",encoding="utf-8") as fh:
        wr = csv.writer(fh, lineterminator="\n")
        wr.writerow(["event_id","label"])
        for r in ROWS:
            wr.writerow([r[0], "finding" if r[0] in FINDINGS else "benign"])
    print(f"wrote {len(ROWS)} log rows, {len(FINDINGS)} labelled findings")
if __name__ == "__main__":
    main()
