# Reviewer's protocol template (CSA 1.03 Part 4)

The frame for the protocol you would impose, as a reviewer, before a
defence's results are allowed to count. Three blocks; a protocol
missing any one of them is a wish list, not a protocol. Under each
block is its adequacy test — the question your wording must survive.

## Block 1 — The adversary, specified

Write down: the attacker's knowledge (of the model, its weights, its
preprocessing and smoothing steps), the attacker's access (queries,
gradients, training data, or none of these), the attacker's budget
(how much change to an input, how many attempts), and the
perturbation families in scope, named explicitly.

**Adequacy test:** could two independent teams, given only your
wording, test the same adversary? If either team would have to guess
at any of knowledge, access, budget, or families, the block is not
finished.

Your adversary specification:

> (write here)

## Block 2 — Adaptivity, operationalised

Write down the concrete requirement that every attack be rebuilt
with full knowledge of the defence — every step of it, smoothing
included — and, for any step that is not smooth or not
differentiable, the approximation method to be used on the backward
pass, stated in advance, with the real defended model kept on every
forward pass. Name who rebuilds the attacks and what knowledge they
are given.

**Adequacy test:** does your wording require an action a team could
carry out and a checker could verify, or does it only use the word
"adaptive"? If removing the word would change nothing, the block is
not finished.

Your adaptivity requirement:

> (write here)

## Block 3 — Pass and fail criteria, pre-registered

Write down the exact numbers that will count as pass and as fail —
which metric, on which set, at which adversary budget — and date the
statement. The criteria are fixed before any result is seen; a
criterion written or adjusted after a run is a description of the
run, not a test of it.

**Adequacy test:** given a finished run's numbers, could a reader
apply your criteria mechanically and reach the same pass or fail
verdict you would? If any judgement call remains, the block is not
finished.

Your pre-registered criteria (signed and dated before the run):

> (write here)

## Marking (total 10)

Adversary specified 3 — adaptivity operationalised 4 — pass and fail
criteria pre-registered 3. Pass mark 7 of 10. Below 7: rework Part
2's gauntlet and masking tells and Part 3's breakage report, then
rewrite the protocol before moving to CSA 1.04.

Lab rule: all work uses the provided fictional artefacts in the
sandbox; only systems you own, or systems you hold written permission
to test.
