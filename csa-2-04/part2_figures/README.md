# Artefact 2.04-C - Part 2 boards

Companion artefact for CSA 2.04 Part 2 (Whiteboard). The completed
tiering diagram with each control pinned to its path, and the
two-machineries board with its limits strip, kept so the diagrams
can be checked and reused in the learner's own work.

Lab model, stated first: diagrams of a provided fictional system
in the sandbox only. Only test systems you own, or systems you hold written permission to test.

## The artefact

- Artefact 2.04-C: figure1_tiering_diagram.svg - the tiering
  diagram: Tier 0 (domain controllers and the identity store),
  Tier 1 (servers and services), Tier 2 (workstations and daily
  accounts), with the heavy no-downward-logon line between the
  tiers. The five controls pinned to their paths in the lesson:
  tiered administration, credential hygiene, privileged-access
  workstations, identity telemetry, attack-path visibility.
- Artefact 2.04-C: figure2_two_machineries.svg - the two
  questions, two machineries board: identity machinery on the
  left (people accounts, scoped workload identities, permissions,
  expiry, action record), provenance machinery on the right
  (signed origin-and-steps record, checked at point of use;
  watermark shown as a fragile hint only), with the limits strip
  along the base.

## The exercise this artefact supports

Before Part Three, draw your own project's tiers from the board:
name what sits in your Tier Zero, and check whether any
higher-tier account is ever used from a lower-tier machine.
Write the path that answer opens, or the control that closes it.
Self-check, carried forward.
