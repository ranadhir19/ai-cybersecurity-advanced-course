# Telemetry provenance — Branton Vale Council (fictional)

All records are synthetic, generated for this course. No real council,
person, system or log is depicted.

Generator: `generate_telemetry.py` in this folder, Python standard
library only, fixed seed 20261220. Re-running it reproduces every CSV
in this folder exactly.

| Source | File | Fields recorded | Sampling or dropping behaviour |
|---|---|---|---|
| Sign-in | signin.csv | event_id, timestamp, user, workstation, result, source_label | None. Every generated sign-in is shipped. |
| Mailbox audit | mailbox_audit.csv | event_id, timestamp, actor, mailbox, action, access_type | None. Every generated mailbox event is shipped. |
| Endpoint | endpoint.csv | event_id, timestamp, workstation, process, user | None. Every generated endpoint event is shipped. |
| Helpdesk | helpdesk.csv | ticket_id, timestamp, requester, category, status | None. Every generated ticket is shipped. |
| DNS | dns.csv | event_id, timestamp, workstation, query | SAMPLED: the generator builds a full list of 60 DNS records and ships only those whose position in that list is a multiple of 3 (a 1-in-3 sample, 20 records shipped). A lookup can therefore have happened without appearing in dns.csv. The absence of a DNS record is not evidence that no lookup happened, and no conclusion in a capstone pack may rest on a DNS absence. |

Seed policy: one fixed seed (20261220) for the whole lake, so the
reference run and a learner's run see identical records.
