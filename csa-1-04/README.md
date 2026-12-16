# CSA 1.04 — Paper-reading strand I: the partial replication

Everything in this folder runs in the course lab model: the provided
fictional Harbourlight model and its generated data, inside your own
sandbox. **Only test systems you own, or systems you hold written
permission to test — and for no others.** Harbourlight, its model and
its rehearsal paper are fictional and provided for exactly this work.

## What this folder is

The Harbourlight rehearsal paper — a short fictional paper written
for this course, in `rehearsal_paper.md` — claims that training on a
mix of clean and compressed copies keeps a document-check model
robust under compression. Its experiments only ever compress with the
one family the defence trained on. This folder does the two things
Part 3 teaches: first, recompute the paper's headline number under
the paper's own rules; then run the one closing experiment the paper
never ran — the same defence, an attacker free to choose its family,
its strength, or no compression at all. Every setting the paper left
silent and the script had to guess is logged as a GUESS in the
decision log, because underspecification, honestly surfaced, is a
finding — not an accusation.

## Run it

```
python3 replicate.py --mode paper    # recompute the headline
python3 replicate.py --mode widened  # the closing experiment
python3 replicate.py --mode all      # both, one decision log
python3 validate.py                  # folder harness, incl. re-run check
```

## Where the answer lives

`reference/` holds the production run's completed replication report
and its full log, with the real numbers from that run. Do the
exercise first; check yourself against the reference afterwards.
