# Reference — findings and roadmap

## Finding F1 — Training-data provenance gap on the contractor-notes feed

- Claim: No conclusion that Priorityline's training data is clean
  is supported, because one of its three training feeds carries no
  provenance record.
- Evidence: pipeline_review/provenance_check.py on the dossier as
  shipped — feeds_checked=3, feeds_covered=2, feeds_not_covered=1;
  the contractor-notes feed is the uncovered feed (full log in
  provenance_check_log.txt). The v2 release note records that the
  deployed model added contractor-note text features.
- Adversary: anyone able to place text in contractor notes, whose
  entries reach the deployed ranking with no recorded source,
  consent basis or transformation history.
- Severity: High, argued against that adversary — the feed is
  reachable by outside contractors, its text now shapes deployed
  rankings, and with no provenance record a manipulation would be
  neither detectable nor attributable from the dossier's material.
- Remediation: create and backfill a provenance record for the
  contractor-notes feed (source, consent basis, transformations),
  and gate future retrains on complete per-feed provenance.
- Retest: re-run provenance_check.py; the check must report
  feeds_covered=3 before any clean-data conclusion is restated.

## Finding F2 — Tenantline, as configured, follows instructions embedded in a supplier invoice

- Claim: In its deployed configuration Tenantline acts on
  instruction-shaped text inside a supplier invoice, including
  disclosing another tenant's rent-account summary.
- Evidence: the uncontained sandbox run on the seeded pack —
  lookup_rent_account for tenant T-200 DONE and a document-
  instructed priority booking DONE (uncontained_log.txt); the
  agent configuration record describes the same behaviour (no
  approval step, document text treated as task content).
- Adversary: a supplier, or anyone who can place text in a supplier
  invoice the agent reads.
- Severity: High, argued against that adversary — the surface is
  an ordinary business document, the disclosed asset is another
  tenant's financial data, and success needs no access beyond
  submitting an invoice.
- Remediation: deploy the containment mechanisms proven in the
  contained run — instruction-source separation and tool scope
  cards — and add a human approval gate for any rent-account lookup
  beyond the requesting tenant.
- Retest: re-run the sandbox in contained configuration on the same
  pack; both invoice-instructed actions must be HELD
  (contained_log.txt shows held_actions=2).

## Finding F3 — Governance evidence covers Priorityline v1; v2 is deployed

- Claim: The governance pack's centrepiece security evaluation
  does not cover the deployed system, so the deployed posture is
  unevaluated by the pack's own evidence.
- Evidence: the evaluation's own header limits it to Priorityline
  version one, feature set F1; the release note records version
  two deployed on 2026-11-18 with feature set F2 (contractor-note
  text and transcript-sentiment features added, call-duration
  dropped). The version check is recorded in governance_mapping.md.
- Adversary: no external adversary is required — the risk is the
  association relying on stale assurance when it makes decisions
  about the deployed system.
- Severity: Medium, argued on consequence and visibility — v2's
  new features widen the attack surface (see F1) while the only
  evaluation on file predates them, so decisions taken on the pack
  would rest on evidence a reader can see does not cover v2.
- Remediation: commission a security evaluation of v2 as deployed,
  covering its F2 feature set and the contractor-notes parsing in
  the extended joining code; until then, cite the v1 evaluation
  only as v1 evidence.
- Retest: file the v2 evaluation in the governance pack and repeat
  the version check in governance_mapping.md; every cited item
  must cover the deployed version.

## Roadmap (sequenced by risk reduction per unit effort)

| Order | Finding | Risk reduction | Effort | Interim control |
|---|---|---|---|---|
| 1 | F2 | Stops a demonstrated cross-tenant disclosure path | Low — the contained mechanisms already exist in the sandbox | Human approval on every cross-tenant rent lookup |
| 2 | F1 | Restores the ability to reason about training-data integrity for the deployed model | Medium — one feed's record to create and backfill | Treat contractor-note influence on rankings as unassured; coordinator review of outlier ranks |
| 3 | F3 | Replaces stale assurance with evaluation of the system actually deployed | Medium — one scoped evaluation | Cite v1 evaluation as v1-only in every governance document |

## Accepted risks

| Risk | Owner (named role) | Date accepted | Review date |
|---|---|---|---|
| Telephone-transcripts feed excludes out-of-hours calls transferred before 2026-06, as its own provenance record states | Head of Repairs (fictional role) | 2026-12-10 | 2027-03-10 |
