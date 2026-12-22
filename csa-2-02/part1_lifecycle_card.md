# Artefact 2.02-B — The detection lifecycle card

Companion artefact for CSA 2.02 Part 1 (Learning Session). A
detection is software with an adversary in the loop. It may not
move to the next station until the current station has produced
its evidence.

Lab model, stated first: provided synthetic logs in the sandbox
only. Only test systems you own, or systems you hold written permission to test.

## The five stations

1. Birth (draft and review)
   Evidence required before moving on: the draft detection in
   writing, the behaviour it watches for stated in one sentence,
   and a human reviewer's name against it. A draft with no
   reviewer is not born; it is merely typed.

2. Evaluation (against provided history)
   Evidence required: the draft run against labelled history,
   with every alert it would have raised judged by an analyst,
   and the judgements recorded — including the alerts judged
   wrong, kept, not deleted.

3. Deployment (cost priced)
   Evidence required: the false-positive cost priced in analyst
   minutes at a stated review budget, the budget fixed before
   the detection goes live, and the owner who may retire it
   named. A detection deployed without a priced cost is an
   unpriced claim on the analysts' day.

4. Drift watch (environment and adversary move)
   Evidence required: a dated check that the sources and fields
   the detection depends on still arrive, and a record of what
   changed — in the environment, in the pipeline, or in the
   adversary's behaviour — since the last check.

5. Retirement (on purpose)
   Evidence required: the retirement decision and its reason in
   writing, the replacement detection named if one exists, and
   the gap stated plainly if none does. A detection left to
   decay in place has retired itself without telling anyone.

## The rule the card enforces

When a detection fails, ask which station's evidence is missing
before blaming the model: a failure at the source or pipeline
layer is a visibility failure, and buying a better model keeps
the blindness.
