# Artefact 3.04-A — Ostwick and Loanlight Composite Case File

FICTIONAL MATERIAL — written for this course. Ostwick Community
Bank and Loanlight are fictional. No real organisation, system,
assessment or finding is depicted, and no severity, effort or
risk figure here is a real assessment's figure.

Lab rule: all work uses provided artefacts in the sandbox; only
systems you own, or systems you hold written permission to test.

## The system
Loanlight is a fictional loan-support system at a fictional
regional bank: a model that scores applications, a retrieval
layer over lending policy, and a staff-facing agent that drafts
decision letters for a human reviewer to approve.

## The scope letter (signed before any testing)
- System and boundaries: Loanlight as deployed, its retrieval
  document store, and the agent's drafting tools. The bank's
  wider network is out of scope.
- Assets: application data, the policy document store, drafted
  decision letters, and the logs that record agent actions.
- The bank's questions: can the agent be steered by material it
  retrieves; does the pipeline preserve provenance from source
  document to drafted letter; is the governance pack current
  for the deployed model version.
- Evidence standard: every finding must name its claim, its
  evidence, the adversary it was tested against, its severity
  reasoning, its remediation, and the retest that would close it.
- Authorisation: written authorisation for every test the
  assessors may run, inside the sandbox copy of the system only.

## Evidence plan extract (written before testing began)
For each question: the artefact that would answer it, where that
artefact lives, and what would count as the answer being no.
The pipeline is walked hand-off by hand-off; the agent's tools
are inventoried with their scopes and budgets; the governance
pack is checked against the framework mapping.

## Three findings (summary form; Part Two draws the full template)
1. Agent steering through a retrieved policy document the agent
   treats as instruction, toward drafting a letter its human
   reviewer is meant only to approve. Severity argued from who
   can reach the document store, what a drafted letter can
   commit the bank to, and how visible the steering is in logs.
2. Retrieval provenance gap: a retrieved passage can reach a
   draft without its source and version being recorded, so a
   reviewer cannot tell which policy text shaped the letter.
3. Governance pack lag: the pack's centrepiece evaluation
   describes an earlier model version than the one deployed,
   so it cannot be treated as current evidence for the deployed
   system.

## Roadmap (sequenced by risk reduction per unit of effort)
1. Restrict which documents the agent may treat as instruction
   — cheapest, closes the steering path. Goes first.
2. Rebuild the retrieval layer's provenance checks — costs more
   and closes less per week, so scheduled, with an interim
   control named (manual source check on every drafted letter).
3. One accepted risk, written down as accepted, with its
   owner's name and its review date, rather than quietly
   dropped from the list.

## Exercise
Before Part Two, mark every place where the assessors decided
something before testing began — the scope, the evidence
standard, the pass conditions. Keep the list: Part Three asks
you to make the same decisions for the capstone system, in
advance, in writing.
