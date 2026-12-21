# Reference drift-maintenance plan

## D1 — Off-hours sign-in by a shared or vendor account

- Movement expected: maintenance windows move; vendor contracts and
  accounts change; working hours change for hybrid teams.
- Revealing signal: rising false positives tied to new maintenance
  tickets, or vendor sign-ins appearing in hours once treated as off.
- Review rhythm: monthly review of inside-budget false positives.
- Action on trigger: tune the hours and ticket check; retire the
  detection for any account whose contract has ended, record kept.

## D2 — Mailbox access by a non-owner

- Movement expected: mailbox delegations change; shared mailboxes are
  created and retired; export tooling changes.
- Revealing signal: non-owner rows from accounts with new documented
  delegations, or a mailbox appearing with no owner record.
- Review rhythm: monthly, alongside mailbox delegation changes.
- Action on trigger: tune the delegation check; never tune away
  export actions without a recorded review.

## D3 — Unusual endpoint process under a service account

- Movement expected: the normal office process set changes with
  software rollouts; service accounts are added and removed.
- Revealing signal: unusual-process alerts clustering on a rollout
  day, or a new service account appearing in endpoint records.
- Review rhythm: at each software rollout and quarterly otherwise.
- Action on trigger: retrain the ranking if the process set has
  genuinely changed; retire for removed accounts, record kept.

## Whole-pack note

The DNS sampling rate and the labelled sample's coverage are part of
the pack's environment: if either changes, the harness report's
limits must be rewritten before any new number is quoted.
