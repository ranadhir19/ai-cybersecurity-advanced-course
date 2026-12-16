# The Harbourlight rehearsal paper (fictional — written for this course)

**This paper does not exist.** It was invented for CSA 1.04 as a
rehearsal specimen: a short, plausible robustness paper whose method
can be replicated exactly, and whose one load-bearing assumption is
enacted by its experiments and announced nowhere. At production time
for the filmed lesson, a real current paper is selected and verified
against its full text under the protocol in the lesson pack; the
method taught does not change. No real paper, author, venue or result
is depicted here.

## Claim (as the rehearsal paper states it)

"Mixing compressed copies into training keeps a document-check model
robust when its inputs are compressed. On our held-out set, the
defended model keeps 90.0 percent accuracy under compression, against
an undefended model trained the ordinary way."

## Method (as stated)

- Model: a linear document-check classifier over six numeric
  features, threshold at zero.
- Defence: training data mixes clean copies with copies compressed
  by Family A — every feature rounded to the nearest multiple of 0.5.
- Comparison: a second model with its own weights, trained the
  ordinary way (clean copies only, no compression in training).

## Experiments (as stated)

- Held-out set: 40 documents, balanced classes.
- Attack: every held-out input compressed with Family A, at the
  family's stated strength (the 0.5 grid).
- Measurement: plain accuracy on the compressed inputs, defended and
  undefended models side by side.
- Headline: defended accuracy under Family A compression, 90.0
  percent.

## What the paper does not state (found by close reading, Part 1)

- No other compression family is ever applied. The attacker is, in
  effect, limited to the family the defence trained on — the
  load-bearing assumption, enacted and never announced.
- The rounding tie rule is never stated.
- Whether the attacker may present the clean input unchanged is
  never considered.
