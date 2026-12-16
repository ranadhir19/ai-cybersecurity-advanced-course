# CSA 1.02 Part 3 — Viewer Exercise (self-check)

Re-run the certification at one different noise level of your choice:

    python3 certify.py --sigma YOUR_CHOICE --out results_log_second.csv
    python3 measure.py --log results_log_second.csv

Report both runs in the Board B2 layout (the layout measure.py
prints: every number beside its restated threat model, abstention
rate included) and write three sentences:

1. what the larger or smaller noise bought,
2. what it cost, and
3. which run you would put in front of a reviewer, and why.

Marking: none for this part — self-check against the reference run in
reference_solution/. The graded deliverable for this topic is Part
Four's one-page verdict on the Shieldmark vendor page (pass mark
7 of 10; rubric in the Part 4 lesson).

Lab rule: certification runs on the provided model and generated
data in the sandbox only; only systems you own, or systems you hold
written permission to test.
