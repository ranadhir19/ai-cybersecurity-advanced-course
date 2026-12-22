# CSA 2.02 — Detection Engineering with Foundation Models

Companion folder for CSA 2.02 (Parts 1 to 4), Advanced AI
and Cybersecurity — The Complete Course.

Lab model, stated first: everything here runs on provided
synthetic logs in the sandbox only. Only test systems you own, or
systems you hold written permission to test.

Contents:
- part1_log_summary.md and part1_lifecycle_card.md — the
  Part 1 artefacts (2.02-A and 2.02-B): the log summary naming
  the deliberately absent fields, and the five-station
  lifecycle card with the evidence each station must produce.
- part2_figures/ — the Part 2 artefact (2.02-C): the three
  board diagrams from the Whiteboard lesson (lifecycle with its
  evidence, visibility stack with the failure pinned in the
  pipeline layer, false-action ledger) as reference figures.
- data/ — the generated Fenwick Harbourside log set (28 rows, two
  sources) with PROVENANCE.md naming the deliberately absent
  mailbox field on the delivery_pipeline source, and labels.csv,
  the labelled history the harness alone may read.
- detect.py — the detection pack in plain code: svc-deliver
  reading a mailbox outside its delivery job. Every alert carries
  its reason beside it; reads the absent field hides are counted
  as invisible, never as clear.
- harness.py — replays the pack against the labelled history and
  reports precision at a fixed analyst budget of 5, stated before
  the run, plus the visible misses with their causes.
- bias_pack/ — ten seeded assistant summaries, three deliberately
  wrong, with a sealed answer key; judge before opening the key.
- reference_run/ — the production run's alerts and full logs, so
  every filmed number can be recomputed.
- part4_artefacts/ — the Part 4 artefacts (2.02-D and 2.02-E):
  the Fenwick detection's six-month performance record and the
  Onepipe unified-pipeline argument, for the Tutorial exercise.
- validate.py — completeness, compilation, a negative test, and an
  exact re-run check.

Run: python3 data/generate_data.py, then python3 detect.py, then
python3 harness.py, then python3 validate.py.
