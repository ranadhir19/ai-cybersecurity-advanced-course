# CSA 2.03 Part 4 — Exercise Artefacts

Artefact 2.03-D lives in this folder: the Larkspur pipeline paper
specimen, described in full, plus the threat-model template the
exercise is written on.

Lab model, stated first: Larkspur is a paper specimen in the
sandbox only. Only test systems you own, or systems you hold
written permission to test.

Contents:
- larkspur_specimen.md — Artefact 2.03-D: the Larkspur pipeline
  described in full (storage, registry, build-system secrets,
  assistant configuration, billing rhythm), with its weaknesses
  deliberately spread across all three theft assets.
- threat_model_template.md — one row per asset: who could take
  it as the pipeline stands, the matched control, the telemetry
  that would betray the taking, and the residual path that
  still succeeds after the control. Close with the funding
  order and the evidence each control would produce when it
  first caught something.

Exercise: deliver one threat model for Larkspur, written as
three separate walks — training data, trained weights, access
keys. Merging two assets into one row forfeits the separation
marks for both.

Marking: assets separated (3), controls matched per asset (4),
residual theft paths admitted (3) — total 10. Pass mark: 7 of
10. Redo routing: below 7, rework Part 2's three-assets table
and Part 3's agent-configuration argument, then rewrite the
threat model before starting CSA 2.04.
