# CSA 2.01 Part 3 — Exercise

Lab model: provided synthetic telemetry in the sandbox only. Only
test systems you own, or systems you hold
written permission to test.

Run hunt.py on the provided lake at the budget the record template
sets (five sessions):

    python3 hunt.py --budget 5 --out ranked.csv --log log.txt

Then complete a copy of hunt_record_template.md: every reviewed
session's verdict, every dead end with its evidence, the
precision-at-budget statement, and the handover note for the
session you would escalate, if any.

Self-check: compare your ranked list and log with reference_run/.
A difference in the ranking is a defect to explain, not a result
to hide — the scoring is deterministic, so the lists should match
exactly. Marking: none for this part; the same discipline is
graded in Part 4's hypotheses (pass mark 7 of 10 there).
