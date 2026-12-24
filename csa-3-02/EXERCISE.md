# CSA 3.02 Part 3 — Exercise

Lab model: all work uses the provided records in the sandbox; only
systems you own, or systems you hold written permission to test.

## The exercise

Re-run the pack build with one provided record removed — the
evaluation history — and write down:

1. Which debt-register entries silently disappear, and which
   category count falls to zero.
2. What happens to each system's Measure line in the mapping when
   the evaluation record is gone.
3. What that tells you about building governance from records
   instead of from memory: which of the pack's claims were only
   ever as good as one record-keeping habit?

Run it:

    python3 governance_pack/build_pack.py --drop evaluation_history --out /tmp/pack_without_evaluations

Then restore the full pack:

    python3 governance_pack/build_pack.py

Marking: none (self-check, carried forward to Part Four, where the
board one-pager is graded).
