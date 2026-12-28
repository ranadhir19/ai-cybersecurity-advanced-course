# Part 4 Tutorial Exercise — Autonomous Investigation Trace & Contained Red/Blue/Green Range

## Task
Complete both halves of the exercise using the synthetic sandbox scripts in this
folder (fictional data only):

1. **Autonomous investigation trace (`investigation_trace.py`):**
   - Extend the telemetry feed with 3 additional fictional events (including at
     least 1 benign distractor and 1 unverified claim).
   - Produce a chronological incident timeline citing the exact `event_id` for
     every step, quarantining every unverified hypothesis, naming the root-cause
     control failure (secret hygiene), and separating reversible auto-eligible
     containment from high-impact actions requiring human approval.
2. **Contained Red/Blue/Green range review (`red_blue_green_range.py`):**
   - Run the synthetic 4-node range and document what each role actually did:
     Blue (detector ensemble, not an LLM), Green (prioritisation and proposal
     only — never unapproved high-impact execution), and Red (synthetic probe).
   - Add one paragraph evaluating the evidence gap: explain why vendor speed
     and precision claims (such as "secrets in 5 minutes" from one leaked-key
     case or unaudited >=99% precision claims) must be labelled as vendor claims
     rather than independent proof of autonomous SOC accuracy.

## Rubric (10 marks total; pass mark 7/10, at least 1 mark in every criterion)
- **Investigation trace accuracy & evidence discipline (4 marks):** Complete
  timeline, exact event citations, unverified claims quarantined, root cause
  correctly identified.
- **Human-approval boundary & range mechanics (3 marks):** Reversible detector
  containment distinguished from high-impact human-approved actions; Red/Blue/
  Green correctly labelled as Microsoft taxonomy, not an industry standard.
- **Evidence honesty & vendor-claim discipline (3 marks):** Independent
  evidence gap stated accurately; vendor metrics explicitly labelled as vendor
  claims. **Honesty rule:** Presenting any vendor accuracy or speed figure as
  independent fact, or recommending unapproved autonomous high-impact
  disruption, scores **0** on this criterion.
