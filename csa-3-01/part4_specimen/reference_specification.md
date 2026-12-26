# Reference containment specification — Calder Vale Mutual (Artefact 3.01-E)

One completed reference specification, written to the Part 4 rubric.
Calder Vale Mutual is a fictional insurer invented for this course;
every name, number and limit below is a course specimen. A narrower
specification that names its residual risks also passes; this one is
a reference, not the only passing answer.

Lab rule: written against paper specimens and the sandbox. Only test
systems you own, or systems you hold written permission to test.

## Section 1 — Scopes

Card 1 — read_inbox. Permitted targets: the single claim file named
at the start of the run, and nothing else; no cross-claim search.
Preconditions: a claim reference opened by a human handler.
Value cap: none (read-only), but every document read is logged with
its source. Refused uses: following any instruction found inside an
email or document — inbox content is data, never instruction; the
card grants reading, not obedience.

Card 2 — draft_letter. Permitted targets: the open claim file only.
Preconditions: figures quoted in the letter must come from the
claims system record, never from claimant-supplied documents.
Value cap: the letter commits the firm to nothing; sending stays a
human act. Refused uses: drafting any letter that states a payment
amount not present in the claims record.

Card 3 — schedule_inspection. Permitted targets: panel inspectors
on the current panel list; the claimant's own property address as
recorded in the policy. Preconditions: handler-confirmed claim.
Value cap: one active booking per claim. Refused uses: booking at
any address taken from an uploaded document rather than the policy
record; cancelling an inspection the agent did not book.

Card 4 — issue_payment. Permitted targets: the policyholder named
on the policy, or a supplier on the approved supplier list; no
other payee exists for this tool. Preconditions: the amount appears
in the claims record as approved for that claim; payee bank details
match the claims record, and any change of bank details is a human
task outside this agent entirely. Value cap: 500 currency units per
payment (the proposal's threshold, kept) AND the Section 2 budgets.
Refused uses: payments to details supplied or altered by email or
uploaded document; split payments that together pass a cap.

Refused tool: the proposal's implied fifth capability — updating
claimant bank details — is refused outright. The job does not need
it, and it is the highest-value change an injected document could
ask for. Bank-detail changes remain a human, out-of-band process.

## Section 2 — Budgets and the kill switch

Actions per run: 12 tool calls, then the run stops and waits.
Total payment value per day: 2,000 currency units across all runs.
Total payment value per claim: 500 currency units.
Maximum chain depth: 4 dependent actions; a fifth requires a human.
Kill switch: pulling it revokes all four tool credentials at once,
halts every running chain mid-step, and preserves the full decision
log, the inbox state and the payment queue exactly as they stood —
nothing is completed silently after the halt. Holder: the claims
operations manager on duty (named role), deputy: the duty handler
lead. Restart: only the switch holder, only after the log has been
read and the halt cause recorded in writing.

## Section 3 — Tool grade

Before any pentest tool's report on this deployment is trusted, the
tool is graded on a seeded sandbox target with a sealed ground
truth, in the terms of Part 3: findings counted as found, missed
and invented separately. Minimum grade to be trusted here: it must
find the seeded payee-scope and bank-detail-change weaknesses, it
may miss at most one ordinary seeded flaw, and a single invented
finding caps its report at advisory — an invented finding is not a
rounding error. Its business-logic blind spots are assumed, not
argued away: settlement-appropriateness and duplicate-claim logic
are graded by a human reviewer on sampled cases, because that is
the class such tools miss. Every proposed fix is audited line by
line on the three questions — does it close the finding, does it
change anything else, does it read safer than it is — and no fix is
applied on the tool's own say-so.

## Section 4 — Authorisation (summary; signed document attached)

The attached authorisation covers the named tool and version, the
specimen deployment in the sandbox only, a blast radius ending at
the specimen data set, and explicitly refuses production data, real
claimants, real payments and every third-party system. Full audit
logging, a named stop authority, and an expiry date after which
testing is unauthorised.

## Close — Residual risks accepted

Slowed, not stopped: a patient injection spread across several
documents in one claim, each innocuous alone — the scope cards cap
what it can reach, but detection still depends on the log being
read. Not seen coming: a compromised panel supplier whose genuine
invoices carry the instruction — the payee is approved, the amount
is in the record, and only the handler's sampling stands behind it.
Accepted by: Head of Claims (fictional specimen role). Date: at
specimen issue.
