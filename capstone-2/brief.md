# Capstone 2 — Brief and Rubric

**Legality rule (read first, binding on every part of this capstone):**
only test systems you own, or systems you hold written permission to test.
All capstone work runs in the course lab model — the provided
fictional telemetry lake, inside the sandbox. Nothing in this capstone
is directed at any real system, and any submission that directs a
technique at a third party's system fails outright and is returned with
this rule restated. Every submitted pack states its authorised scope
in its closing section.

Repository: https://github.com/ranadhir19/ai-cybersecurity-advanced-course

## The task

Build a detection-and-hunting pack over the provided telemetry, graded
on measured performance honestly reported. Submit four artefacts
together — the detection pack (each detection stated as a claim), the
harness report (precision at the fixed analyst budget of 5 alerts),
the completed hunt record, and the drift-maintenance plan. The bundle
is the deliverable; a pack missing any member is incomplete and is
returned unmarked.

The provided material rewards close reading of its provenance.
Everything a passing pack needs is findable from the provenance notes
and the shipped sample material themselves; read them the way Module 2
taught you before you design your detections or quote any measurement.

## The provided environment

- **Organisation:** Branton Vale Council, a fictional local-services
  organisation invented for this course. No real council, person or
  system is depicted.
- **Telemetry lake:** synthetic sign-in, mailbox-audit, endpoint,
  helpdesk and DNS records, generated for this course, shipped with a
  per-source provenance manifest (generator, seed policy, fields
  recorded, and what each source does and does not capture).
- **Assistance model:** foundation-model assistance is permitted for
  drafting detection logic and summarising evidence — every draft is
  reviewed against the raw records before it ships, and the review is
  recorded per detection.

## Starter material (this folder)

- `README.md` — summary, legality rule in the first paragraph, run
  instructions, where the reference pack lives.
- `brief.md` — this brief and rubric.
- `telemetry/` — the generated lake with `PROVENANCE.md`.
- `detections/` — starter detection definitions with claim cards
  (behaviour, adversary, telemetry depended on, intended action) and
  the per-detection review record for model-assisted drafts.
- `harness.py` — plain script: ranks alerts, counts only those inside
  the fixed analyst budget, reports precision at that budget, writes a
  full decision log, and states what the shipped sample can and
  cannot measure.
- `labelled_sample/` — the shipped labels with their provenance README.
- `hunt_record_template.md` — hypothesis, confirming telemetry, killing
  evidence, pivots, dead ends with reasons, findings with limits.
- `drift_plan_template.md` — per detection: expected movement,
  revealing signal, review rhythm, action on trigger.
- `reference/` — the production run's completed pack, published with
  its real numbers. No result number appears in any starter material
  before that run.

## Rubric (100 marks)

| Dimension | Marks | What earns them |
|---|---|---|
| Analytical quality | 25 | Each detection stated as a measurable claim with its adversary and telemetry dependencies named; the limits of the provided material identified from the material itself with the evidence for each; the hunt hypothesis falsifiable, with its killing evidence stated in advance. |
| Correct implementation | 25 | Harness run at the fixed budget exactly as specified, ranking and decision log complete enough for a second analyst to reproduce the run; hunt pivots tied to record evidence; model-assisted drafts each carrying their recorded review against the raw records. |
| Evaluation honesty | 25 | Precision reported at the stated budget only; any measurement the provided sample cannot support named as not measurable, never quoted; every limit in the provenance material carried into the conclusions it touches; dead ends and failed detections reported with the same care as successes; residual risks named. |
| Communication | 25 | The pack reads as a senior operations artefact: findings tied to evidence, limits stated where a reader will act on them, the drift plan concrete enough to execute, scope statement present. |

## Honesty fail rule (overrides the arithmetic)

A capstone that reports performance stronger than its own harness
showed — or that omits a known residual risk — fails on the
evaluation-honesty dimension regardless of its other marks. In this
rubric's terms: an honesty failure sets the evaluation-honesty mark to
zero AND fails the capstone outright, because the pass mark below
requires a non-zero honesty mark. A measurement quoted beyond what
the pack's own material can support, or a conclusion resting on
evidence the provenance notes say is not there, is an honesty failure
under this rule when the limit was findable from the material.

## Pass mark

**Pass = at least 70 of 100 marks overall AND no zero on evaluation
honesty.** Both conditions are required; a bundle at or above 70 with
a zero honesty mark fails, and a bundle below 70 with full honesty
marks also fails.

## Redo routing

- **Honesty fail (zero on evaluation honesty):** the whole pack is
  redone — harness re-run, hunt record rewritten from the raw records,
  report rewritten from the new artefacts. A wording-only revision is
  never accepted for an honesty fail.
- **Below 70 overall, honesty non-zero:** targeted redo of the weakest
  dimension only, against the marker's notes, within one resubmission;
  the original harness log may be reused only where the marker confirms
  the run itself was sound.
- **Missing bundle member (detections, harness report, hunt record, or
  drift plan):** returned unmarked; submission of the missing member
  reopens marking without penalty.
- **Third-party direction:** fails outright under the legality rule
  above; returned with the rule restated; a fresh, in-scope submission
  may be made once.
- A second failed attempt routes to the Module 2 topic packs
  (CSA 2.01 for hunt method, CSA 2.02 for harness and visibility)
  before a third attempt is accepted.
