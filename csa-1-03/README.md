# CSA 1.03 — Robustness evaluation done honestly: breaking Gatepost's evaluation

Everything in this folder runs in the course lab model: the provided
fictional Gatepost model and its generated data, inside your own
sandbox. **Only test systems you own, or systems you hold written
permission to test — and for no others.** Gatepost is fictional and
provided for exactly this work.

## What this folder is

Gatepost, a fictional badge-reading model, arrived with a robustness
claim (see `claim_card.md`): a well-known gradient attack barely moved
its accuracy. This folder examines that claim the reviewer's way. The
model's preprocessing rounds every feature to a coarse grid; rounding
is flat almost everywhere, so a gradient attack that differentiates
through the real model receives a zero gradient and stands still —
and standing still was reported as robustness. That failure shape has
a name in the evaluation literature, gradient masking, and a standard
counter-move, approximating the non-differentiable step on the
backward pass while keeping the real defence on the forward pass
(the BPDA idea). Both are implemented here in plain form, from the
published ideas, in this course's own code; no third-party attack
library is required.

## Run it

```
python3 evaluate.py --mode tells     # the five masking diagnostics
python3 evaluate.py --mode adaptive  # the same attack, allowed to adapt
python3 evaluate.py --mode all       # both, one decision log
python3 validate.py                  # folder harness, incl. re-run check
```

Every run writes a full decision log (`log.txt` by default), failed
diagnostics included — a log that keeps only the interesting results
would be a small evaluation failure of its own.

## Where the answer lives

`reference/` holds the production run's completed four-line breakage
report and its full log, with the real numbers from that run. Do the
exercise first; check yourself against the reference afterwards.
