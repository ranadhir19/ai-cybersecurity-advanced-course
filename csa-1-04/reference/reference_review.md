# Reference review — the Harbourlight rehearsal paper (CSA 1.04, Part 4)

The course's own worked answer to the Part 4 exercise, written in the
course review template. Write your review first; grade yourself
against this afterwards, honestly, and note where yours was vaguer
or less fair. All numbers below are the production run's real
results, from reference/replication_report.md in this folder.

Paper under review: the Harbourlight rehearsal paper (fictional,
written for this course — see rehearsal_paper.md).

## Section 1 — Strengths

The paper states its claim in one sentence a reader can test, names
its defence precisely (training mixed with copies compressed by
Family A, rounding to the 0.5 grid), and compares against a second
model with its own separately trained weights rather than a weakened
copy of the defended one. The held-out set is balanced and its size
is stated. A reader can replicate the headline from what is written,
which is more than many robustness claims allow.

## Section 2 — The deciding question, answered with evidence

Deciding question: does the defence survive an attacker outside the
compression family it trained on?

Evidence. The paper's stated headline is defended accuracy of 90.0
percent under Family A compression. The Part 3 replication, on the
provided artefacts (40 held-out inputs, every silent setting logged
as a GUESS, the first being the rounding tie rule), recomputed the
headline at 85.0 percent — 34 of 40, a divergence of minus 5.0
points, with the undefended comparison also at 34 of 40 under the
same family. The closing experiment then freed exactly one variable,
the attacker's choice: the clean input, a coarser grid, or a halfway
blur. Defended accuracy fell to 55.0 percent — 22 of 40. The claim
therefore stands only inside the family the defence trained on; the
paper's experiments never test outside it, and the paper never says
so. That is an underspecification finding about the evaluation, and
it is the review's deciding point.

## Section 3 — Minor points

The rounding tie rule should be stated; replications should not have
to guess it. The abstract's phrase "under compression" should carry
its family with it. A small second held-out set, drawn after the
defence was frozen, would strengthen the headline at little cost.
None of these would change the verdict on their own.

## Marking note

This review would score full marks on the deciding question (its
answer flips the verdict), full marks on honest engagement (scale,
guesses and divergence all stated), and full marks on tone (the gap
is reported as a finding about the evaluation throughout).
