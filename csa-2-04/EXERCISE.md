# CSA 2.04 Part 3 — Exercise

Lab model: all work in this topic uses provided systems in the
sandbox; only systems you own, or systems you hold written
permission to test.

1. Run identity.py and read the decision log. Confirm that the
   three legitimate requests are allowed and that the staged
   swapped-identity request (R4-swapped) is refused, and name the
   check that refused it.
2. Run the identity tool with one scope widened — an action the
   agent does not need — and write what new path that widening
   opens. Then restore the narrow scope. (Edit a copy of
   identity.py in the sandbox; do not widen the committed copy.)
3. Separately, strip the provenance record from a copy of a
   provided file and record what the checker can and cannot
   honestly say about the copy. The honest answer for a file with
   no record is unknown — if your checker says false or forged,
   the checker is overstating, and that overstatement is the
   defect to fix.

Marking: none (self-check, carried forward to Part Four, where the
three-column authenticity policy is the graded deliverable).
