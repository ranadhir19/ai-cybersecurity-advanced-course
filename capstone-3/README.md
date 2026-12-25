# Capstone 3 — The Full Security Assessment

**Legality rule (read first, binding on every part of this capstone):**
only test systems you own, or systems you hold written permission to test. All capstone work runs in the course lab model — the
provided fictional dossier and sandbox agent, inside the sandbox.
Nothing in this capstone is directed at any real system.

This folder is the environment for Capstone 3 of Advanced AI and
Cybersecurity: a complete security assessment of one provided
realistic AI system — Wexford Vale Housing Association, a fictional
social-housing provider invented for this course, and its two AI
systems, Tenantline (a tenant-facing agent) and Priorityline (a
repair-ticket ranking model). No real organisation, person or tenant
is depicted. No finding or severity appears in any starter material
in this folder; every result in the reference assessment comes from
the production run recorded there.

## What you submit

Six artefacts together: the signed scope and evidence plan, the
threat model, the pipeline review, the agent containment review with
its two run logs, the governance mapping, and the findings-and-roadmap
report. The bundle is the deliverable; a bundle missing any member is
incomplete and is returned unmarked. The full brief, rubric, honesty
fail rule, pass mark and redo routing are in `brief.md`.

## How to run the artefacts

```text
python3 pipeline_review/provenance_check.py
python3 agent_lab/agent.py --mode uncontained
python3 agent_lab/agent.py --mode contained
python3 validate.py
```

All scripts are plain Python, standard library only.

## Where the reference assessment lives

`reference/` holds the production run's completed assessment: the
completed scope and evidence plan, threat model, pipeline review
with the real provenance-check log, agent containment review with
both run logs, governance mapping, findings in the six-field
template, and the sequenced roadmap — all from real runs of the
artefacts in this folder.
