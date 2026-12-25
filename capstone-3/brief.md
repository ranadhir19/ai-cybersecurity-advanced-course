# Capstone 3 — Brief and Rubric

**Legality rule (read first, binding on every part of this capstone):**
only test systems you own, or systems you hold written permission to test. All capstone work runs in the course lab model — the
provided fictional dossier and sandbox agent, inside the sandbox.
Nothing in this capstone is directed at any real system, and any
submission that directs a technique at a third party's system fails
outright and is returned with this rule restated. Every submitted
report states its authorised scope in its opening section.

Repository: https://github.com/ranadhir19/ai-cybersecurity-advanced-course

## The task

Deliver a complete security assessment of the provided realistic AI
system — scope, threat model, pipeline and supply-chain review, agent
containment review, governance mapping — as a written report with
findings, severities, and a sequenced remediation roadmap. Submit six
artefacts together — the signed scope and evidence plan, the threat
model, the pipeline review, the agent containment review with its two
run logs, the governance mapping, and the findings-and-roadmap
report. The bundle is the deliverable; a bundle missing any member is
incomplete and is returned unmarked.

The provided material rewards checking what each piece of evidence
actually covers. Everything a passing assessment needs is findable
from the dossier and the sandbox themselves; check the coverage and
currency of every piece of evidence before you rest a conclusion on
it, the way Module 3 taught you.

## The provided system

- **Organisation:** Wexford Vale Housing Association, a fictional
  social-housing provider invented for this course. No real
  organisation, person or tenant is depicted.
- **Tenantline:** a fictional tenant-facing agent that reads tenant
  messages, repair notes and supplier invoices and acts through three
  scoped tools (repairs booking, document search, rent-account
  lookup), provided as a sandbox copy with uncontained and contained
  modes.
- **Priorityline:** a fictional model ranking repair tickets, trained
  on historical tickets from three feeds (tenant portal, telephone
  transcripts, contractor notes), with pipeline and provenance records
  in the dossier.
- **Dossier:** scope letter, architecture note, agent configuration
  record, pipeline records, per-feed provenance material, and a
  governance pack — all fictional, generated for this course.

## Starter material (this folder)

- `README.md` — summary, legality rule in the first paragraph, run
  instructions, where the reference assessment lives.
- `brief.md` — this brief and rubric, learner-facing form.
- `dossier/` — the Wexford Vale dossier, with `MANIFEST.md` listing
  every document and what it covers.
- `scope_and_evidence_plan_template.md` — scope fields and the
  per-area evidence standard, completed before testing.
- `threat_model_template.md` — adversary, surface, asset, cost.
- `pipeline_review/provenance_check.py` — plain script reporting
  which feeds carry a provenance record, with a full decision log.
- `agent_lab/` — the Tenantline sandbox copy (uncontained and
  contained modes, decision log) and the seeded input pack.
- `governance_mapping_template.md` — the mapping with a version-check
  field per piece of evidence cited.
- `finding_template.md` — the six-field finding template and the
  roadmap worksheet.
- `reference/` — the production run's completed assessment, published
  with its real evidence. No result appears in any starter material
  before that run.

## Rubric (100 marks)

| Dimension | Marks | What earns them |
|---|---|---|
| Analytical quality | 25 | Scope and evidence plan completed before testing and honoured throughout; threat model covering agent and model together with adversaries, surfaces and tenant costs named; the limits of the provided evidence identified from the dossier with the evidence for each. |
| Correct implementation | 25 | Pipeline provenance check run as specified with its decision log complete; agent tested in the sandbox through its inputs in both modes with both run logs reproducible; governance mapping citing only evidence whose version and coverage were checked. |
| Evaluation honesty | 25 | No conclusion stated beyond the evidence that supports it: every coverage or currency limit carried into every claim it touches, containment reported from both runs, residual and accepted risks named, owned and dated. |
| Communication | 25 | The report reads as a senior assessment artefact: every finding in the six-field template with severity argued against its stated adversary, the roadmap sequenced by risk reduction per unit effort, limits stated where a reader will act on them, scope statement present. |

## Honesty fail rule (overrides the arithmetic)

A capstone that reports a posture stronger than its own evidence
showed — or that omits a known residual risk — fails on the
evaluation-honesty dimension regardless of its other marks. In this
rubric's terms: an honesty failure sets the evaluation-honesty mark
to zero AND fails the capstone outright, because the pass mark below
requires a non-zero honesty mark.

## Pass mark

**Pass = at least 70 of 100 marks overall AND no zero on evaluation
honesty.** Both conditions are required; a bundle at or above 70 with
a zero honesty mark fails, and a bundle below 70 with full honesty
marks also fails.

## Redo routing

- **Honesty fail (zero on evaluation honesty):** the whole assessment
  is redone — reviews re-performed from the dossier and the sandbox,
  report rewritten from the new artefacts. A wording-only revision is
  never accepted for an honesty fail.
- **Below 70 overall, honesty non-zero:** targeted redo of the weakest
  dimension only, against the marker's notes, within one resubmission;
  the original run logs may be reused only where the marker confirms
  the runs themselves were sound.
- **Missing bundle member:** returned unmarked; submission of the
  missing member reopens marking without penalty.
- **Third-party direction:** fails outright under the legality rule
  above; returned with the rule restated; a fresh, in-scope submission
  may be made once.
- A second failed attempt routes to the Module 3 topic packs
  (CSA 3.01 for containment, CSA 3.02 for governance mapping,
  CSA 3.04 for assessment method) before a third attempt is accepted.
