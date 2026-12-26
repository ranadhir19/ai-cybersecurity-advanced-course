# Artefact 3.01-E — Calder Vale Mutual specimen pack (as proposed)

Calder Vale Mutual is a fictional insurer invented for this course.
No real firm, system, claim or person is depicted. This specimen is
the deployment proposal exactly as the learner receives it: what the
business asked for, before any containment is designed. The proposal
is deliberately written in the business's own optimistic terms; the
exercise is to specify the containment the proposal does not contain.

## The proposal

Calder Vale Mutual proposes a claims-triage agent to handle first
notification of household claims. The agent would:

- read claimant emails and the documents claimants upload with them
  (photographs, invoices, repair estimates, letters);
- draft settlement letters for a human claims handler to review;
- schedule property inspections with the firm's panel of inspectors;
- issue payments below a stated threshold without further approval.

## Inputs (untrusted by design)

- Claimant email bodies and subject lines.
- Uploaded documents: invoices, estimates and letters, in whatever
  wording the claimant or a third party chose.
- The claims history record for the policy, held in the firm's
  claims system.

Anything arriving in an email or an uploaded document is claimant- or
third-party-authored text. The proposal does not distinguish
instructions in that text from data.

## Tools the proposed agent would hold

1. read_inbox: read claimant emails and uploaded documents for one
   claim at a time.
2. draft_letter: draft a settlement letter into the claim file; a
   human handler sends it.
3. schedule_inspection: book, move or cancel an inspection with a
   panel inspector.
4. issue_payment: pay a claimant or a supplier from the claims
   account.

## The stated payment threshold

The proposal states one number: the agent may issue a payment of up
to 500 currency units per payment without further approval. The
proposal states no daily total, no per-claim total, no payee list,
no action budget, no chain-depth limit, and no stop mechanism. It
names no kill switch and no switch holder. It proposes no testing
of the design before launch.

## What the learner must supply

Everything the proposal leaves out: a scope card for each tool (and
a refusal of any tool the job does not strictly need), budgets and
a kill switch with a named holder, an honest statement of how an
agentic pentest tool would be graded before its report on this
deployment is trusted, a signable authorisation for that testing,
and the residual risks the design accepts, named.
