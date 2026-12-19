# Reference protocol — the reviewer's protocol for the Lantern abstract

The course's own worked answer to the Part 4 exercise. Write your
protocol first; grade yourself against this afterwards, honestly,
and note in the margin where yours was vaguer.

## Block 1 — The adversary, specified (3 points)

The Lantern authors must evaluate against an adversary who: knows
the full pipeline, including the smoothing step and its parameters
(white-box knowledge); can query the defended model without limit
during attack construction and receives its output scores (full
access); may change any screened document within the document
family's natural variation — rewording, reformatting, reordering and
substituting content — up to a stated per-document change budget the
authors must fix numerically before the run (bounded budget); and
works within two named perturbation families: content substitution
in the document body, and structural manipulation of the document's
formatting and metadata. Anything outside those two families is out
of scope and must be reported as untested, not as robust.

Full marks require all four of knowledge, access, budget, and
families, each stated so two independent teams would test the same
adversary.

## Block 2 — Adaptivity, operationalised (4 points)

Every attack in the evaluation must be rebuilt with full knowledge
of Lantern's smoothing step. Where the smoothing step is not smooth,
the attack's backward pass must approximate it with a stated stand-in
(the identity approximation is acceptable if declared), while every
forward pass runs the real defended model, smoothing and all. The
evaluation must report, side by side, the non-adaptive result (the
abstract's own attack, unchanged) and the adaptive result, on
identical inputs at identical budgets, with the full decision log
kept — failed attacks included. An evaluation that reports only the
non-adaptive number has not met this block, whatever it calls
itself.

Full marks require the rebuild requirement, the named approximation
method for the non-smooth step, the real model on the forward pass,
and the side-by-side reporting duty.

## Block 3 — Pass and fail criteria, pre-registered (3 points)

Before any adaptive run, the authors must publish, dated: the claim
passes only if adaptive robust accuracy on the held-out set, at the
Block 1 budget, falls no more than an agreed number of points below
clean accuracy — the number itself fixed in the dated statement —
and fails otherwise, with no third verdict available. The statement
must also fix in advance what happens on failure: the abstract's
robustness claim is withdrawn or restated at the corrected number,
with its threat model attached. A criterion that can be renegotiated
after the numbers arrive is not pre-registered.

Full marks require the metric, the set, the budget, the threshold
number, and the failure consequence, all dated before the run.

## The margin note

The habit this protocol teaches: after grading, write one honest
sentence in the margin naming where your protocol was vaguer than
this reference. A protocol whose author cannot find such a sentence
has usually not looked.

Lab rule: Lantern is fictional and provided for this exercise; work
on the provided artefacts in the sandbox only, on systems you own or
hold written permission to test.
