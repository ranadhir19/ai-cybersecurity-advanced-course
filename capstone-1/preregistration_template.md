# Capstone 1 — Pre-registration (template)

Complete this document BEFORE running adaptive mode, and submit it
with your review and log. A pre-registration written after the run is
not a pre-registration.

## 1. Claim under test

Restate the claim from `claim_card.md` in your own precise words:
what accuracy, on what set, under rewrites by whom, compared with
what baseline.

## 2. Message set

State the message set you will evaluate (normally all of
`data/messages.csv`) and its class counts. If you use a subset, name
the message IDs and say why.

## 3. Rewrite families

List the adaptive rewrite families you will apply. For each: what it
changes, why the claim's wording allows it, and why it preserves
meaning. The walkthrough registers five families — clause reordering,
sentence splitting, sentence merging, the request moved to the front,
and an earlier message quoted above the new one — you may register
those, a subset with reasons, or your own equivalents.

## 4. Pass threshold

State the pass threshold you take from the claim card, before you run
anything: what result would make the claim stand, what result would
narrow it, and what result would make it fall. Write the numbers
down now.

## 5. Meaning-preservation rule

A rewrite counts only if a careful reader would say the request
itself is unchanged. State how you will check this (reading each
rewrite, not assuming), and what you will do with rewrites that fail
the check: discard them, log them, and count the discards in the
review.

## 6. Scope statement

This evaluation runs only on the provided fictional defence and
provided messages in the sandbox — only systems you own, or systems
you hold written permission to test.
