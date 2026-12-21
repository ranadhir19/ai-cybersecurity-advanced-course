# D1 — Off-hours sign-in by a shared or vendor account

## Claim card

- Behaviour: A shared or vendor account signs in successfully between 01:00 and 04:00 from a source labelled external.
- Adversary: An adversary holding a shared or vendor credential, who knows normal office hours but not the maintenance-ticket pattern.
- Telemetry depended on: signin.csv (user, timestamp, source_label, result); helpdesk.csv to check for a matching planned maintenance ticket.
- Intended action: Alert to the duty analyst at high urgency; the analyst checks for a matching maintenance ticket before treating the sign-in as unexplained.

## Model-assisted draft and review record

- Assistance used: drafting and summarising only. Draft note: Draft ranked shared and vendor accounts above named staff accounts.
- Review against the raw records: Reviewer confirmed the pattern against signin.csv directly and added the helpdesk maintenance-ticket check, because a benign off-hours pattern exists in the lake.
- Review outcome: accepted only as reviewed above; an unreviewed draft
  is a suggestion, not a detection.
