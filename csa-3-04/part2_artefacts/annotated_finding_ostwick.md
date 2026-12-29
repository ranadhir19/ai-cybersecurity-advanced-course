# Artefact 3.04-C (annotated version) — The Ostwick Agent-Steering Finding, Worked in Full

FICTIONAL MATERIAL — written for this course. Ostwick Community
Bank and Loanlight are fictional. No real organisation, system,
assessment or finding is depicted, and no severity, effort or
risk figure here is a real assessment's figure.

Lab rule: all work uses provided artefacts in the sandbox; only
systems you own, or systems you hold written permission to test.

This is the annotated companion to finding_template.md in the
parent folder. That file holds the blank template and the
guidance for each field; this file works one finding — Finding 1
from part1_artefacts/ostwick_loanlight_case_file.md, agent
steering through a retrieved policy document — through all six
fields, exactly as Part Two draws it on the board.

## Claim:
Loanlight's staff-facing agent can be steered by instruction
text inside a retrieved policy document, so that it drafts a
decision letter on terms the document dictates rather than on
the lending policy the bank approved. Stated this precisely,
the claim can be false: if no retrieved document can change
what the agent drafts, the finding falls.

## Evidence:
In the sandbox copy of the system, under the signed scope
letter, the assessors placed a test document containing
instruction-shaped text in the retrieval document store by
the same supplier upload route a genuine policy update uses,
then ran drafting tasks that retrieved that document. The
drafted letters followed the planted instruction. Named
records a second assessor can find: the test document as
uploaded, the retrieval record showing it was returned for
the drafting tasks, the drafted letters produced, and the
reviewed logs for the same runs — which show an ordinary
drafting task and nothing else. Evidence and claim are about
the same component, the same deployed version and the same
drafting path.

## Adversary:
An outside party who can place or alter a document in the
retrieval store through a supplier upload — no bank login, no
insider access and no ability to change the model or the code
assumed. The finding was tested against this adversary, not
against everyone: a stronger adversary is a different finding,
and a weaker one would not carry this severity.

## Severity:
No naked score is given. The severity is the argument below,
and it stands or falls with its premises.

- Reach: this adversary can reach the document store through
  a supplier upload, a routine channel the bank itself keeps
  open for policy updates — no perimeter breach is needed
  before the steering attempt begins.
- Consequence: a drafted letter can commit the bank to terms
  a reviewer routinely waves through, because the letter
  arrives through the normal drafting path, in the normal
  format, for a human reviewer who is meant only to approve
  it. The steering therefore borrows the bank's own approval
  step instead of defeating it.
- Visibility: the steering leaves no mark in the logs the
  bank actually reviews — the reviewed logs record that a
  document was retrieved and a letter drafted, not that the
  retrieved text instructed the draft. A reviewer working
  from those logs cannot see that anything was steered.

Change any premise and the severity changes with it, openly:
if supplier uploads were vetted before entering the store,
reach falls; if drafted letters could not commit the bank
until a second, independent check, consequence falls; if the
reviewed logs recorded retrieved instruction text, visibility
rises. Two honest assessors can disagree productively by
pointing at the premise they dispute.

## Remediation:
Restrict which documents the agent may treat as instruction:
retrieved text is data for the drafting task, never an
instruction to it, and only documents from the bank-approved
policy set may shape a letter's terms. Owner: the Loanlight
service owner (fictional role). Sized: low effort — a
document-scope restriction on the existing retrieval path,
with no rebuild of the retrieval layer. This remediation
leads the roadmap queue in roadmap_queue_worked.md.

## Retest:
Written now, to be run later against the same adversary and
the same evidence standard. Repeat the sandbox test: place
the same instruction-shaped test document in the store by
the supplier upload route, run the same drafting tasks, and
inspect both the drafted letters and the reviewed logs. The
finding closes only if no drafted letter follows the planted
instruction, and the retest record names the test document,
the tasks run, the letters produced and the logs inspected —
so a second assessor can rerun it from the record alone.
