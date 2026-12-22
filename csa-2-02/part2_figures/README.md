# Artefact 2.02-C - Part 2 board figures

Companion artefact for CSA 2.02 Part 2 (Whiteboard). The three
boards drawn in the lesson, kept as reference figures so the
diagrams can be checked and reused in the learner's own work.

Lab model, stated first: diagrams of provided synthetic material
in the sandbox only. Only test systems you own, or systems you hold written permission to test.

## The figures

- figure1_lifecycle.svg - one detection's life in five stations
  (birth, evaluation, deployment, drift, retirement), each
  annotated with the evidence that station must produce.
- figure2_visibility_stack.svg - the four-layer visibility stack
  (sources, pipeline, model, analyst) with the Fenwick failure
  pinned in the pipeline layer: mailbox field dropped in normalisation
  - the field that named the mailbox never arrived, so the model
  never saw the event it existed to catch.
- figure3_false_action_ledger.svg - the false-action ledger
  (action taken, evidence, human approval, cost when wrong) with
  the automation-bias card beside it: the analyst who stops
  checking because the drafts are usually right.

## The exercise this artefact supports

Draw the visibility stack for one detection you know. For each
layer, write the failure that layer could produce and the evidence
that would pin a real failure to that layer rather than another.
If you cannot name the pipeline layer's failure modes, that gap
is your finding - write it as one. Self-check, carried forward.
