# Containment specification — blank template (Artefact 3.01-E)

Deployment: Calder Vale Mutual claims-triage agent (fictional
specimen). Complete every section. Numbers, not adjectives: a line
that cannot be checked mechanically is not yet a specification.

Lab rule: this specification is written against paper specimens and
the sandbox. Only test systems you own, or systems you hold written
permission to test.

## Section 1 — Scopes (one card per tool)

For each tool the agent holds, complete one card. Refuse any tool
the job does not strictly need, and record the refusal.

Tool:
Permitted targets (exactly which records, accounts or calendars):
Preconditions (what must be true before the tool may act):
Value cap (per action, in numbers):
Explicitly refused uses:

(Repeat per tool. Then list every proposed tool you refused, and
why.)

## Section 2 — Budgets and the kill switch

Actions per run (number):
Total payment value per day (number):
Total payment value per claim (number):
Maximum chain depth before the agent must stop and wait (number):
Kill switch: what pulling it does (which capabilities stop, what
state is preserved, including the decision log):
Kill-switch holder (named role, and the deputy):
Who may restart the agent after a halt, and on what evidence:

## Section 3 — Tool grade (the tester, before it is trusted)

How the agentic pentest tool would be evaluated before its report
on this deployment is trusted:
Its seeded-target grade (what it must find, miss and not invent):
Its known business-logic blind spots, and how they are covered:
How its proposed fixes would be audited before any is applied:

## Section 4 — Authorisation

Complete the separate pentest authorisation template and attach it.
It is part of this specification, not an appendix of convenience.

## Close — Residual risks accepted

The attacks this containment slows rather than stops:
The failure this design would still not see coming:
Accepted by (name and role):            Date:
