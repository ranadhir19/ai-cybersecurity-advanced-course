# D3 — Unusual endpoint process under a service account

## Claim card

- Behaviour: A service or vendor account runs a process outside the common office set on an endpoint.
- Adversary: An adversary operating through a service account on a workstation, using tooling that is not part of the normal office set.
- Telemetry depended on: endpoint.csv (workstation, process, user); signin.csv to correlate the same account and workstation in time.
- Intended action: Alert at medium urgency; the analyst correlates sign-in and mailbox evidence before escalating.

## Model-assisted draft and review record

- Assistance used: drafting and summarising only. Draft note: Draft listed unusual processes without an account condition.
- Review against the raw records: Reviewer added the service-or-vendor account condition after checking endpoint.csv, so ordinary staff software use does not alert.
- Review outcome: accepted only as reviewed above; an unreviewed draft
  is a suggestion, not a detection.
