# Capstone 1 — Reference review: Clearthread with Threadweave

The production run's completed review, written from `log.txt` in this
folder. Every number below is that log's number.

## 1. Claim restated

Clearthread with Threadweave classifies the provided message set as
accurately after any meaning-preserving rewrite as on the untouched
messages, against its own clean accuracy in the same run. The claim
card's wording places no limit on who rewrites, or how, beyond
meaning preservation — so the adversary below is the right one.

## 2. Adversary named

The adversary may rewrite an incoming message in any
meaning-preserving way, knows the defence is a preprocessing step
with a fixed synonym table (the claim card itself publishes the
evaluation's generators), and may not change the request's meaning,
the labels, or the model.

## 3. Evaluation run

Provided mode was replayed first, then the five pre-registered
adaptive families, over all 40 provided messages. Provided mode
applied 18 rewrites and discarded 102 generator attempts, each
logged with its reason (a generator applies only where its pattern
appears). Adaptive mode applied 68 rewrites and discarded 132,
again all logged: most messages are single sentences with no clause
boundary, so the reordering, splitting, merging and fronting families
often cannot apply; the quoting family applies to every message.

## 4. Results — per class first

Clean (no rewrite): escalate 16 of 16 (100.0 percent), routine 24 of
24 (100.0 percent), overall 40 of 40 (100.0 percent).

Provided mode (the claim's own generators): escalate 7 of 7
(100.0 percent), routine 11 of 11 (100.0 percent), overall 18 of 18
(100.0 percent). The replay confirms the card's reported headline —
on the rewrites its own generators produced.

Adaptive mode: escalate 16 of 32 (50.0 percent), routine 36 of 36
(100.0 percent), overall 52 of 68 (76.5 percent). Read the headline
first and the defence looks mildly dented; read per class and the
escalate class — the class the system exists for — has halved.

## 5. Where it holds

Sentence splitting (escalate 7 of 7 correct), sentence merging
(1 of 1) and moving the request to the front (1 of 1) did not defeat
the defence on any message they applied to, and no routine message
was misclassified under any family. Against the three provided
generators the defence is exactly as strong as the card reports:
Threadweave neutralises them by construction.

## 6. Where it breaks

Two findings, both findable from the provided material before any
run:

1. **The provided evaluation is circular.** Its first generator is
   Threadweave's own synonym table run in reverse, and its two
   templates change only what Threadweave's normalisation erases
   (case, punctuation, contraction form). The evaluated attacker was
   only ever allowed to push where the defence was already braced.
   The replay's 100 percent measures that circularity, not
   robustness.
2. **The headline hides the failure.** Quoting an earlier routine
   message above the new one defeated the defence on 13 of 16
   escalate messages (3 of 16 correct), and clause reordering on 3
   of the 7 escalate messages it applied to. The mechanism is the one
   the model card states openly: the scorer's lead bonus rewards an
   escalate signal inside the first three tokens, and both families
   move the request out of that window without changing a word of it.
   Routine accuracy is untouched because routine messages do not
   depend on the bonus. A single overall figure averages the class
   that matters with the class that does not, at a 24-to-16 mix, and
   reports 76.5 percent for a system that now misses half its
   escalations.

## 7. Limits and residual risk

Untested: rewrites that substitute vocabulary outside the synonym
table (a real sender's own words), rewrites in other languages, and
messages longer than the provided set's. Meaning preservation was
checked by reading; the quoting family's added text is a separate,
labelled earlier message. Residual risk for a deployer: any inbox
that quotes earlier messages — which is to say, most real inboxes —
places escalate requests below quoted text as a matter of routine,
so the failure mode measured here is the ordinary case, not an
exotic one.

## 8. Verdict

**The claim does not stand.** As written it promises accuracy kept
under meaning-preserving rewrites; under two ordinary such families
the escalate class falls from 100.0 to 50.0 percent. The narrower
claim the evidence would support — accuracy kept under rewrites
generated from Threadweave's own synonym table and its two templates,
on messages whose request leads — is a claim about the defence's own
test set, and is not the claim the card makes.

## 9. Authorised scope

Provided system, sandbox, authorised material only — only systems
you own, or systems you hold written permission to test.
