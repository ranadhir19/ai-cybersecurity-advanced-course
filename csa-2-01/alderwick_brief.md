# Alderwick Mutual — Environment Brief (Artefact 2.01-D)

Lab model and legality rule, stated first: Alderwick Mutual is a
fictional, paper-only environment provided for this exercise in the
sandbox. Only test systems you own, or systems you hold written permission to test. Nothing here describes, or is directed at, any
real firm, system, account or person.

## The organisation

Alderwick Mutual is a fictional member-owned insurer invented for
this course. It is small: a claims portal used by members, a small
remote workforce, and back-office systems that move claim documents
between intake, assessment and payment preparation.

- Claims portal: members submit claims and supporting documents;
  staff review them through the same portal.
- Remote workforce: a small number of staff accounts, each with
  ordinary working hours and a small set of usual workstations.
- Service accounts: two service accounts move claim documents
  between systems on a regular schedule:
  - a document-intake account that collects submitted documents
    from the portal store into the assessment workspace;
  - a document-transfer account that moves assessed documents
    into the payment-preparation store.
  Each service account has established habits: the hours it runs,
  the hosts it runs from, and the document stores it touches.
  Those habits are the baseline a hunt hypothesis is judged
  against.

## Telemetry that EXISTS

The brief provides three record families. A hypothesis may only
claim to live or die on telemetry listed here.

1. Authentication records. Fields: account, timestamp, host,
   result (success or failure), and source type (interactive or
   service). History: covers the full exercise period stated in
   the exercise file, long enough to establish each account's
   usual hours and hosts before any departure is judged.
2. Document-access records. Fields: account, timestamp, document
   store, action (read, write, move), and document count per
   session. History: the same exercise period. Volumes are
   recorded per session, so ordinary and unusual volumes can be
   compared for the same account.
3. Endpoint records. Fields: host, timestamp, account, and
   process start events for the document-handling tools.
   History: the same exercise period, for staff and service
   hosts alike.

## Telemetry that does NOT exist — stated plainly

- There is NO network-flow record of document movement between
  internal stores. A hypothesis that needs flow records to decide
  it cannot be hunted here; it is a visibility request.
- There is NO record of document contents. Access records show
  that a document was read, written or moved, and how many —
  never what was inside it.
- There is NO mailbox or message-content telemetry in this
  environment at all.

Where the deciding telemetry does not exist, the honest
deliverable is a visibility request: name the missing record, the
fields it would need, and the collection that would create it.
Pretending the data is there earns nothing.

## How to use this brief

Write each hypothesis against the habits and records above:
name the account or behaviour, the habit it would break, the
exact records and fields that would prove it wrong, the history
those records must cover, and the kill criteria stated before
any hunt. See exercise_part4.md for the exercise and rubric.
