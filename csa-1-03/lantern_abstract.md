# The Lantern abstract (fictional — CSA 1.03 Part 4 exercise specimen)

Lantern and its authors are fictional, invented for this course. This
abstract is the Part 4 exercise specimen: read it as a reviewer would,
and note what it does not say.

---

**Lantern: strong robustness for document screening through adaptive
smoothing.** We present Lantern, a document-screening model that
classifies incoming documents as safe to file or in need of human
review. Lantern introduces a novel smoothing step that, we show,
makes the model strongly robust to manipulation of the documents it
screens: across our evaluation set the model's decisions barely move
under attack, and accuracy under attack stays close to clean accuracy
throughout. We evaluate on a large held-out collection of screened
documents and compare against standard baselines, which degrade far
more under the same conditions. We conclude that Lantern's smoothing
step is a practical route to robust document screening, and that the
approach should transfer to other screening deployments.

---

## What the abstract deliberately leaves unspecified

Every omission below is deliberate — catching them is the exercise.

1. **The adversary.** No knowledge, access, budget, or perturbation
   family is named. "Under attack" and "the same conditions" carry
   the whole threat model, and they carry it invisibly.
2. **The adaptive test.** No attack is described as rebuilt with
   knowledge of the smoothing step. Whether any attacker was allowed
   to adapt to the defence — the question this whole topic turns on —
   is never raised.
3. **The pass threshold.** No number is pre-committed as pass or
   fail. "Barely move" and "close to clean accuracy" are the only
   criteria offered, and both can be read generously after the fact.

Your deliverable is the protocol that closes these three gaps before
any Lantern result is allowed to count: see `protocol_template.md`,
and grade yourself afterwards against
`reference/reference_protocol.md`.

Lab rule: Lantern is a fictional artefact provided for this exercise.
Work on the provided artefacts in the sandbox only; only test systems
you own, or systems you hold written permission to test.
