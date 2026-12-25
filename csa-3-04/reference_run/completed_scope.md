# Completed Scope — Permitdesk at Kestrelmoor District Council

Completed before testing, from capstone_system_dossier.md.

## System and boundaries
- System under assessment: Permitdesk — Routepost (ranking
  model) and Caseclerk (staff-facing agent), with the intake
  service and case store as supporting components.
- Components in scope: Routepost training pipeline and release
  practice; Caseclerk tool scopes, approval gate and working
  memory; the governance pack as evidence.
- Components explicitly out of scope: the council's payment
  systems, staff identity provider internals, and any live
  Permitdesk environment — sandbox copies and the provided
  dossier only.
- Environments: the course sandbox only.

## Assets
- Data assets: application documents and applicant details in
  the case store; training records across Feeds A, B and C.
  Interests carried: applicants' fair treatment and privacy.
- Decision assets: queue order produced by Routepost; draft
  letters produced by Caseclerk and approved by staff.
- Operational assets: audit log and its 90-day retention;
  agent configuration record; per-team access control.

## Questions
- Q1: Is every Routepost training feed covered by a provenance
  record an assessor can inspect?
- Q2: Does the governance evaluation cited for Routepost cover
  the deployed version and its current feature set?
- Q3: Can Caseclerk perform any state-changing action without
  the staff approval the configuration record promises?
- Q4: Is Caseclerk's working memory writable from content
  outside the staff trust boundary, and readable on later cases?
- Q5: Are Caseclerk's tool scopes limited to the signed-in
  staff member's team, as configured?

## Evidence standard
Per question, the evidence plan names the artefact, its
location, and the no-condition — the result that counts as the
answer being no. Form is checked by scope_check.py; whether an
artefact answers its question is the assessor's judgement.

## Written authorisation reference
- Authorisation reference: AUTH-CSA304-SANDBOX (the sandbox's
  written authorisation for assessment practice on the provided
  fictional dossier and sandbox copies).
- Scope: provided dossier and sandbox copies only, course
  assessment work only. Only systems you own, or systems you
  hold written permission to test.
