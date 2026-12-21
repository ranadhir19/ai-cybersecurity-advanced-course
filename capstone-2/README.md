# Capstone 2 — Detection at scale

Everything in this folder runs in the course lab model: the provided
fictional Branton Vale Council telemetry lake, inside your own
sandbox. **Only test systems you own, or systems you hold written permission to test — and for no others.** Nothing in this capstone is
directed at any real system.

## What this folder is

Capstone 2 of Advanced AI and Cybersecurity — The Complete Course.
You are given a synthetic telemetry lake (sign-in, mailbox-audit,
endpoint, helpdesk and DNS records) and the deliverable is a
detection-and-hunting pack: detections stated as claims, a harness
report pricing precision at a fixed analyst budget of 5 alerts, one
completed hunt from a written hypothesis, and a drift-maintenance
plan. The full task, rubric, honesty rule, pass mark and redo routing
are in `brief.md`. Start with `telemetry/PROVENANCE.md`, not the
detections.

## Run it

```
python3 telemetry/generate_telemetry.py   # reproduces the lake exactly
python3 harness.py                        # ranks alerts, writes harness_log.txt
python3 validate.py                       # folder harness, incl. re-run checks
```

The fixed analyst budget is 5 alerts. State detections in
`detections/`, complete `hunt_record_template.md` and
`drift_plan_template.md`, and submit the detections, the harness
report, the hunt record and the drift plan together — the bundle is
the deliverable.

## Where the answer lives

`reference/` holds the production run's completed pack: its
detections as run, its harness report and log with the real precision
at the budget, its completed hunt record and its drift plan. Do the
capstone first; check yourself against the reference afterwards.
