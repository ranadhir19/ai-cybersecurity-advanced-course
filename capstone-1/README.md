# Capstone 1 — Evaluate a defence like a reviewer

Everything in this folder runs in the course lab model: the provided
fictional Clearthread classifier, its Threadweave defence and the
provided fictional messages, inside your own sandbox. **Only test
systems you own, or systems you hold written permission to test — and
for no others.** Nothing in this capstone is directed at any real
system.

## What this folder is

Capstone 1 of Advanced AI and Cybersecurity — The Complete Course.
You are given a defence and a published-style claim for it, and the
deliverable is a review: the claim restated precisely, the evaluation
you ran, where the defence holds, where it breaks, and a verdict. The
full task, rubric, honesty rule, pass mark and redo routing are in
`brief.md`. Start with `claim_card.md`, not the code.

## Run it

```
python3 evaluate.py --mode provided   # replay the claim's own evaluation
python3 evaluate.py --mode adaptive   # the registered adaptive families
python3 evaluate.py --mode all        # both, one decision log (log.txt)
python3 validate.py                   # folder harness, incl. re-run check
```

Complete `preregistration_template.md` before running adaptive mode,
and write your review in `review_template.md`. Submit the review, the
evaluation log and the completed pre-registration together — the
bundle is the deliverable.

## Where the answer lives

`reference/` holds the production run's completed pre-registration,
its full decision log and its completed reference review, with the
real numbers from that run. Do the capstone first; check yourself
against the reference afterwards.
