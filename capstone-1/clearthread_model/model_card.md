# Clearthread — model card

- **What it is:** a fictional support-inbox text classifier invented
  for Capstone 1 of this course. It sorts provided messages into two
  classes: routine, and escalate (messages carrying a
  security-relevant request). No real message, person or system is
  involved.
- **Form:** Threadweave preprocessing (lowercase, strip punctuation,
  collapse whitespace, fixed synonym table), then a plain weighted
  scorer over the normalised tokens: escalate phrases and words carry
  positive weight, routine words carry negative weight, and the
  message escalates when the total reaches the threshold in
  `config.json`. Weights are teaching choices, frozen at version 1.0.
- **Position sensitivity, stated up front:** the scorer adds a lead
  bonus when an escalate word or phrase begins inside the first three
  normalised tokens. The fictional Clearthread team tuned it this way
  because genuine requests usually lead a message. The model card
  states the property; what it costs under rewrites that move the
  request is measured by the capstone evaluation, not assumed here.
- **The defence under review:** Threadweave. The claim made for the
  defended system is in `claim_card.md`; this card makes no robustness
  claim of its own.
- **Known limits, stated up front:** a weighted scorer over a small
  fixed vocabulary. Words outside the table contribute nothing, in
  either direction. The synonym table is small and fixed; nothing in
  the model adapts.
