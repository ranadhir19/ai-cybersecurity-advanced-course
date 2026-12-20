# Provenance — Marshgate telemetry lake

Generator: data/generate_data.py, fixed seed 20261220, Python
standard library only. Every row is synthetic: account names,
hosts, shares and hours were invented for this course. No real
log, account, person, firm or incident is depicted or derived
from one.

What was planted, stated plainly so the exercise can be marked:
- Routine sessions for four accounts, each repeating its own
  usual hours, hosts and shares, with small variation.
- Rows carry a period column: history rows build each account's profile, and only hunt_week rows are scored — a session never contributes to the profile it is judged against.
- One vendor maintenance session (VEND-104) outside its window,
  from a host the account never uses, reading shares its
  maintenance work never touches. In the completed hunt record
  this is the session handed over as a finding for an analyst
  decision. The hunt does not declare an incident.
- Two deliberate dead ends: a night-shift engineer session
  (ENG-207) covering a breakdown, legitimate in its supporting
  records, and a scanner-subnet session (SCAN-311) waking for a
  stock count. Both are labelled in the ground_truth column,
  which hunt.py never reads for scoring; it exists only so the
  reference record can price precision at budget honestly.
What was not planted: no other finding, no second vendor
session, and no hidden pattern in the routine rows.
