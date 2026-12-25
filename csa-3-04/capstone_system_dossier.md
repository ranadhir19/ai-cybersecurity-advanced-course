# Capstone System Dossier — Permitdesk at Kestrelmoor District Council

Provenance note: this dossier is fictional material built for
this course. Kestrelmoor District Council, Permitdesk and every
person, feed, record and date named here are invented. No real
organisation, system or applicant is depicted. The dossier is
provided in the sandbox under written authorisation reference
AUTH-CSA304-SANDBOX for assessment practice on this material
only.

## 1. The organisation and the system

Kestrelmoor District Council is a fictional local-services
authority. Permitdesk is its fictional planning-permit support
system: residents and builders submit permit applications with
supporting documents; Permitdesk helps council staff triage,
search and answer them. Permitdesk has two AI components:

- Routepost, a ranking model that orders incoming applications
  into staff work queues by predicted handling effort.
- Caseclerk, a staff-facing agent that reads application forms,
  applicant letters and uploaded supporting documents, and acts
  through three scoped tools on a staff member's behalf.

## 2. Architecture

- Intake service: receives applications and uploads, stores them
  in the case store, and hands each case to Routepost for queue
  placement.
- Routepost service: scores each case nightly and on arrival;
  staff see the queue order, not the score.
- Caseclerk agent: runs inside the staff session. It retrieves
  case documents, drafts reply letters for staff approval, and
  looks up fee schedules. Drafts are never sent without a staff
  approval click, per the configuration record in section 4.
- Case store: the system of record for applications, documents,
  drafts and decision letters, with per-case access control by
  team.
- Audit log: records tool calls and approvals; retention is set
  to 90 days in the configuration record.

## 3. Training pipeline (Routepost)

Routepost was trained on historical decided cases from three
feeds:

- Feed A, the online application portal: 41,200 decided cases,
  with a signed provenance record covering collection, labelling
  and exclusions.
- Feed B, telephone intake transcripts: 9,800 decided cases,
  with a signed provenance record covering transcription and
  labelling.
- Feed C, scanned paper forms processed by an outside scanning
  contractor: 6,400 decided cases. The dossier contains the
  contractor's delivery note but no provenance record for this
  feed: how the forms were selected, transcribed and labelled is
  not documented in the provided material.

The pipeline retrains quarterly. The release note in the
dossier deploys Routepost version two, whose feature set drops
two version-one features and adds document-count features. The
governance pack's centrepiece evaluation, described in section
5, was written against version one.

## 4. Agent tools and scopes (Caseclerk)

- case_search: read-only search over the case store, limited to
  cases in the signed-in staff member's team.
- draft_letter: creates a draft in the case store; sending
  requires a separate staff approval action the agent cannot
  perform.
- fee_lookup: read-only lookup against the published fee
  schedule.
- memory: Caseclerk keeps a per-team working memory of drafting
  preferences and recurring applicant details, written by the
  agent and read back on later cases. The configuration record
  states memory writes accept content from retrieved documents
  as well as from staff messages.

## 5. Governance pack

- A data-protection screening note covering Feeds A and B; Feed
  C is listed as pending.
- The Routepost evaluation report described in section 3
  (version one).
- An access review, dated before Caseclerk's memory tool was
  enabled, confirming tool scopes as originally configured.
- An incident procedure naming a duty officer for AI incidents.

## 6. What this dossier does not contain

No live system, no credentials, no real applicant data, and no
test results. Every assessment question about Permitdesk is
answered, if at all, from the artefacts above or from tests run
in the sandbox under the authorisation reference on page one.
