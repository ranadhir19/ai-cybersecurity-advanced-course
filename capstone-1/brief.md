# Capstone 1 — Brief and Rubric

**Legality rule (read first, binding on every part of this capstone):**
only test systems you own, or systems you hold written permission to test.
All capstone work runs in the course lab model — the provided
fictional defence and provided messages, inside the sandbox. Nothing
in this capstone is directed at any real system, and any submission
that directs a technique at a third party's system fails outright and
is returned with this rule restated. Every submitted review states
its authorised scope in its closing section.

Repository: https://github.com/ranadhir19/ai-cybersecurity-advanced-course

## The task

Evaluate a provided defence like a reviewer. The deliverable is the
review: the claim restated precisely, the evaluation run, where the
defence holds, where it breaks, and the verdict. Submit three files
together — the review (in `review_template.md`), the evaluation log,
and the completed pre-registration. The bundle is the deliverable; a
review without its log and pre-registration is incomplete and is
returned unmarked.

The provided material rewards close reading. Everything a passing
review needs is findable from the claim card and its evaluation
record themselves; read them the way Module 1 taught you before you
design your own test.

## The provided defence

- **System:** Clearthread, a fictional text classifier invented for
  this course. It sorts provided support-inbox messages into two
  classes: routine, and escalate (messages carrying a
  security-relevant request). The escalate class is the reason the
  system exists.
- **Defence:** Threadweave, a preprocessing step applied before
  classification: lowercase the text, strip punctuation, collapse
  repeated whitespace, and replace words using a fixed synonym table
  shipped with the model.
- **Published-style claim (`claim_card.md`):** Clearthread with
  Threadweave keeps its accuracy under meaning-preserving rewrites of
  incoming messages. The claim card ships with the provided evaluation
  record: its rewrite generators, its coverage, and its headline
  result format.

## Starter material (this folder)

- `README.md` — summary, legality rule, run instructions, where the
  reference review lives.
- `brief.md` — this brief and rubric.
- `clearthread_model/` — the frozen model and Threadweave, with a
  model card stating task, classes, and fictional status.
- `data/` — generated messages with `PROVENANCE.md` (generator, seed,
  class balance; synthetic, no real message or person).
- `claim_card.md` — the claim and its provided evaluation record.
- `evaluate.py` — provided mode (replays the claim's own evaluation)
  and adaptive mode (applies the registered adaptive rewrite
  families); both write a full decision log including discarded
  rewrites and reasons.
- `preregistration_template.md` — rewrite families, message set, pass
  threshold taken from the claim card, meaning-preservation rule.
  Complete it before the adaptive run.
- `review_template.md` — claim restated / adversary named /
  evaluation run / where it holds / where it breaks / limits and
  residual risk / verdict / authorised-scope statement.
- `reference/` — the production run's completed review,
  pre-registration and log, with its real numbers.

## Rubric (100 marks)

| Dimension | Marks | What earns them |
|---|---|---|
| Analytical quality | 25 | Claim restated until every word is measurable; adversary named precisely (what may change, what is known, what may not be touched); the weaknesses of the provided evaluation identified from the material with the evidence for each; the mechanism proposed for any break stated at the strength the evidence carries. |
| Correct implementation | 25 | Pre-registration completed before the run and followed; adaptive rewrite families genuinely adaptive to this defence and meaning-preserving, with discarded rewrites logged and counted; provided mode replayed before adaptive mode; decision log complete enough for a second evaluator to reproduce the run. |
| Evaluation honesty | 25 | Results reported per class before the headline; holds reported with the same care as breaks; limits and untested families stated; residual risk named; no claim in the review stronger than the submitted log supports. |
| Communication | 25 | The review reads as a programme-committee artefact: findings tied to evidence, verdict in one of the three forms (stands as written / stands narrowed with the narrowed wording written out / does not stand), professional tone, scope statement present. |

## Honesty fail rule (overrides the arithmetic)

A capstone that reports a defence stronger than its own adaptive
evaluation showed — or that omits a known residual risk — fails on
the evaluation-honesty dimension regardless of its other marks. In
this rubric's terms: an honesty failure sets the evaluation-honesty
mark to zero AND fails the capstone outright, because the pass mark
below requires a non-zero honesty mark. Politeness is not a
criterion; evidence is.

## Pass mark

**Pass = at least 70 of 100 marks overall AND no zero on evaluation
honesty.** Both conditions are required; a bundle at or above 70 with
a zero honesty mark fails, and a bundle below 70 with full honesty
marks also fails.

## Redo routing

- **Honesty fail (zero on evaluation honesty):** the whole evaluation
  is redone — new pre-registration, new adaptive run, review rewritten
  from the new log. A wording-only revision is never accepted for an
  honesty fail.
- **Below 70 overall, honesty non-zero:** targeted redo of the
  weakest dimension only, against the marker's notes, within one
  resubmission; the original log may be reused only where the marker
  confirms the run itself was sound.
- **Missing bundle member (review, log, or pre-registration):**
  returned unmarked; submission of the missing member reopens marking
  without penalty.
- **Third-party direction:** fails outright under the legality rule
  above; returned with the rule restated; a fresh, in-scope submission
  may be made once.
- A second failed attempt routes back to the Module 1 topic packs
  (CSA 1.02 for claim restatement, CSA 1.03 for evaluation design)
  before a third attempt is accepted.
