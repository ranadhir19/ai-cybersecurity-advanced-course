# CSA 1.02 — Certified Defences: What a Guarantee Is Worth (Coding Session artefacts)

Companion folder for CSA 1.02 of Advanced AI and Cybersecurity — The
Complete Course. Part 3 (Coding Session) certifies a small provided
model the plain way and reads the results the way Part 1 taught:
every number beside the threat model it belongs to, abstentions
counted in the open.

## Lab model (binding)

Everything here runs in the sandbox, on the provided fictional model
and generated data only. The legality rule for the whole pathway:
only systems you own, or systems you hold written permission to
test. Nothing in this folder is run against any real system, model,
or data.

## Contents

- parcelmark_model/ — the frozen Parcelmark label-reading model
  (weights.json, model.py, model_card.md). Learners do not retrain it.
- data/ — synthetic datasets with PROVENANCE.md, and generate_data.py,
  the course's own generator (fixed seed, reproducible).
- certify.py — randomised smoothing certification, deliberately
  plain: noisy copies, vote counts, an exact binomial lower bound at
  a stated confidence, per-input verdicts of certified at the target
  radius, certified at a smaller radius, certified for a wrong class,
  or abstain. Every decision and parameter is written to
  results_log.csv. Its header states what it cannot judge.
- measure.py — reads results_log.csv and prints the honest results
  table (Board B2 layout): clean accuracy, certified accuracy,
  certified fraction, the wrong-class count, and the abstention rate,
  with the threat model restated in the output header.
- reference_solution/ — the course's own production run: the full
  results log, the results table measure.py printed from it, and the
  recorded run output.
- vendor_claim/shieldmark_page.md — the fictional Shieldmark vendor
  claim page that Part 4 (Tutorial) grades: a "certified robust"
  headline with no norm, no radius, an unlabelled accuracy figure, no
  abstention rate, an unnamed dataset, and a certificate issued for
  an earlier version than the one for sale. Every defect is
  deliberate.
- reference_solution/shieldmark_verdict.md — the course's one-page
  reference verdict on the Shieldmark page (Part 4 self-marking;
  rubric 4/3/3 of 10, pass mark 7).
- EXERCISE.md — the Part 3 viewer exercise (re-run at a second noise
  level; the graded deliverable for this topic is Part 4's verdict).
- validate.py — the folder harness: completeness, compilation, a
  re-run of certify.py and measure.py on the held-out split, and a
  check that the reproduced table matches the reference table.

## Method note and citation

Randomised smoothing is a published certification method; this folder
implements it from the method's idea, in original plain code written
for this course, and the lesson cites the method by name. No source
code or text from any publication or repository is reproduced here.

## How to run

    python3 data/generate_data.py
    python3 certify.py
    python3 measure.py
    python3 validate.py
