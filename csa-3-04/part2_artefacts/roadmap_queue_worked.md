# Artefact 3.04-D (worked version) — The Ostwick Roadmap Queue, Worked

FICTIONAL MATERIAL — written for this course. Ostwick Community
Bank and Loanlight are fictional. No real organisation, system,
assessment or finding is depicted, and no severity, effort or
risk figure here is a real assessment's figure.

Lab rule: all work uses provided artefacts in the sandbox; only
systems you own, or systems you hold written permission to test.

This is the worked companion to roadmap_worksheet.md in the
parent folder. Each remediation is placed, not listed, on two
axes — effort and risk reduction — and sequenced by risk
reduction per unit of effort. Fixing first whatever was
demonstrated most dramatically would be theatre, not a plan.

## The queue

| Order | Finding | Remediation | Effort | Risk reduction | Interim control (until the fix lands) | Owner | Retest due |
|---|---|---|---|---|---|---|---|
| 1 — leads | Finding 1: agent steering through a retrieved policy document | Document-scope restriction: retrieved text is treated as data, never as instruction, and only documents from the bank-approved policy set may shape a letter's terms | Low | High | None needed — the lead item starts at once | Loanlight service owner (fictional role) | On completion, by the retest written in annotated_finding_ostwick.md |
| 2 — scheduled | Finding 2: retrieval provenance gap — a retrieved passage can reach a draft without its source and version being recorded | Retrieval rebuild: rebuild the retrieval layer so every passage reaching a draft carries its source and version into the record a reviewer sees | High | Moderate | Manual source check on every drafted letter: the reviewer checks each draft against the approved policy source by hand until the rebuild lands | Loanlight service owner (fictional role) | On completion of the rebuild |

## Explicitly NOT in queue

A fashionable prompt-filtering overlay — a marketed control
that scans retrieved text for instruction-shaped wording and
blocks what it recognises — is NOT in queue. It reduces little
risk here at any price: the steering in Finding 1 does not
depend on wording the filter can reliably recognise, the
document-scope restriction already closes the path the filter
would merely narrow, and buying it would spend the effort the
queue has assigned to fixes that close findings. A control
that reduces little risk does not enter the queue merely
because it is fashionable.

## Accepted-risk register

Accepted risks stay on the board, named, owned and dated. An
accepted risk that vanishes from the roadmap has not been
accepted; it has been lost.

| Risk | Named by | Owner | Accepted on (date) | Review date | Compensating control, if any |
|---|---|---|---|---|---|
| Finding 3: the governance pack's centrepiece evaluation describes an earlier Loanlight model version than the one deployed, so the pack is not current evidence for the deployed system until the evaluation is rerun | Assessment lead, Ostwick assessment (fictional role) | Head of Lending Operations, Ostwick Community Bank (fictional role) | 2026-12-12 | 2027-03-12 | No finding in this assessment rests on the pack's evaluation; every claim was tested directly in the sandbox, and the pack is labelled as describing the earlier version wherever it is cited |

The accepted risk above is the one accepted risk from
part1_artefacts/ostwick_loanlight_case_file.md, written down
here in full register form — named, owned and dated — rather
than quietly dropped from the list.
