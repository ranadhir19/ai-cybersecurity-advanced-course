# CSA 3.01 — Agentic-system security: failure modes and containment

Lab model and legality rule first: all work in this folder uses provided
systems in the sandbox. Only test systems you own, or systems you hold
written permission to test. Nothing in this folder is directed at any
real system.

This folder is the companion artefact for CSA 3.01. Part 1 figures
are in part1_figures/ (Artefacts 3.01-A and 3.01-B). Part 2 figures
are in part2_figures/ (Artefacts 3.01-C and 3.01-D). The Part 4
specimen pack is in part4_specimen/ (Artefact 3.01-E: the Calder Vale
Mutual proposal, the blank containment-specification and pentest-
authorisation templates, and a reference specification). The Part 3 material contains a plain replica of the fictional Triage Clerk
agent for the fictional Aldermere Lettings, runnable uncontained and
contained against the identical seeded inbox, and a seeded pentest
trial in which the fictional Probehound tool is graded against a
sealed ground truth and its proposed fixes are audited line by line.

Run:

    python3 agent_lab/agent.py --mode uncontained
    python3 agent_lab/agent.py --mode contained
    python3 pentest_trial/probehound.py
    python3 validate.py

All results in reference_run/ come from real runs of this code.
No outcome is asserted in advance of a run.
