# The Agentic SOC — Companion Code and Exercise

Course: Advanced AI and Cybersecurity — The Complete Course (Level 3)
Topic: The agentic SOC: when the alert is not enough

All scripts run locally on 100% fictional telemetry in a sandbox. Only test
systems you own, or systems you hold written permission to test.

## Contents
- `triage_agent.py` — Synthetic alert-stream triage benchmark comparing single-alert naive triage vs context-correlated incident triage with precision, recall, F1, attack miss rate, and mandatory human-approval gating for high-impact actions (Part 3).
- `investigation_trace.py` — Autonomous investigation-trace timeline builder that separates direct telemetry from unverified hypotheses (Part 4).
- `red_blue_green_range.py` — Contained synthetic Red/Blue/Green range exercise using Microsoft's Project Perception taxonomy (explicitly noted as vendor terminology, not an industry standard) (Part 4).
- `EXERCISE.md` — Part 4 Tutorial graded exercise and 10-mark rubric.
- `validate.py` — Reproducible verification suite for all scripts and hygiene checks.

## Quick start
```bash
python3 triage_agent.py
python3 investigation_trace.py
python3 red_blue_green_range.py
python3 validate.py
```
