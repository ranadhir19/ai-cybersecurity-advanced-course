# D2 — Mailbox access by a non-owner

## Claim card

- Behaviour: An actor reads or exports a mailbox recorded as non-owner access.
- Adversary: An adversary using a service or vendor credential to reach mailbox content outside that account's stated purpose.
- Telemetry depended on: mailbox_audit.csv (actor, mailbox, action, access_type). This detection does not depend on DNS records.
- Intended action: Alert to the duty analyst at high urgency; preserve the mailbox-audit rows and identify every mailbox the actor touched.

## Model-assisted draft and review record

- Assistance used: drafting and summarising only. Draft note: Draft treated every non-owner read as equal.
- Review against the raw records: Reviewer confirmed the rows against mailbox_audit.csv and separated read from export, with export ranked higher in the harness scoring.
- Review outcome: accepted only as reviewed above; an unreviewed draft
  is a suggestion, not a detection.
