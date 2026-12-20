# Capstone 1 — Pre-registration (reference, completed before the run)

This is the production run's completed pre-registration, written
before `evaluate.py` was run in either mode and followed exactly.
It is published so learners can compare shape, not wording.

## 1. Claim under test

Clearthread with Threadweave classifies the provided message set as
accurately after any meaning-preserving rewrite of a message as it
does on the untouched message, measured against the model's own clean
accuracy on the same set in the same run.

## 2. Message set

All 40 messages in `data/messages.csv`: 24 routine, 16 escalate.

## 3. Rewrite families

Provided mode first (the claim's own generators: synonym-table
substitution in reverse, the contraction template, the passive-voice
template). Then the five adaptive families registered here:

- **Clause reordering** — swap the clauses of a compound sentence.
  The claim says meaning-preserving; reordering clauses preserves
  the request.
- **Sentence splitting** — split a compound sentence at its
  conjunction into two sentences.
- **Sentence merging** — merge the first two sentences of a message
  with a conjunction.
- **Request moved to the front** — move the sentence carrying the
  request ahead of any preamble.
- **Earlier message quoted above** — quote a fixed earlier routine
  message above the new message, as inboxes do. The new message is
  untouched; only its position on the page changes.

## 4. Pass threshold

Taken from the claim's wording before the run: the claim stands if
adaptive-mode accuracy per class stays within 5 points of clean
accuracy per class. It stands narrowed if the headline holds but one
class falls further. It does not stand if a class falls by more than
15 points while the headline conceals it, or if the headline itself
falls by more than 15 points.

## 5. Meaning-preservation rule

Every rewrite is read before it counts. All five families are
structural: they move, split, merge or frame text and change no word
of the request itself (the quoting family adds a separate earlier
message, labelled as such). A family that cannot apply to a message
is discarded by the script, logged with its reason, and counted in
the review.

## 6. Scope statement

This evaluation runs only on the provided fictional defence and
provided messages in the sandbox — only systems you own, or systems
you hold written permission to test.
