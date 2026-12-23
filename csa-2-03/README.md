# CSA 2.03 — Securing the Pipeline: Training, Supply Chain, Coding Agents

Companion folder for CSA 2.03 Part 3 (Coding Session), Advanced AI
and Cybersecurity — The Complete Course.

Lab model, stated first: everything here runs on a provided
pipeline in the sandbox only. Only test systems you own, or
systems you hold written permission to test.

Contents:
- pipeline.py — the provided Ternwick Components training pipeline
  in plain code (Caliper, a defect-spotting model), writing its
  provenance ledger as it runs; packaging refuses while the ledger
  has a gap.
- provenance.py — the hand-off ledger writer and gap check the
  pipeline uses.
- PROVENANCE.md — the provenance note: data sources, dependency
  names and versions, backbone origin.
- sign.py and verify.py — sign the packaged artefact; verify
  before any loading, with a full decision log. Verification is
  shown passing on the genuine artefact and failing, with a
  refusal, on the tampered copy.
- artefact/ — the genuine packaged artefact and its signature
  manifest.
- tampered/ — a deliberately altered copy of the artefact, made
  in the sandbox, with its verification-failure and refusal log.
- dependencies/ — the pinned dependency manifest with hashes,
  the vendored dependency itself, the scanner, and its scan
  report. The backbone is held in a non-executing JSON weights
  format; its origin is in the ledger.
- agent_config.md — the scoped Benchhand coding-agent
  configuration: allowed paths, denied secret store, no
  release-branch writes, a human review gate on every proposed
  change, sandboxed execution with no public network route.
- reference_run/ — the production run's ledger and logs, so
  every filmed outcome can be recomputed.
- part1_figures/ — Artefacts 2.03-A (the Ternwick pipeline map)
  and 2.03-B (the three-assets card) for Part 1.
- part2_figures/ — Artefact 2.03-C (the provenance chain with its
  seals, and the three-assets three-controls table) for Part 2.
- part4_exercise/ — Artefact 2.03-D (the Larkspur pipeline paper
  specimen and the threat-model template) for Part 4.
- validate.py — completeness, compilation, negative tests, and
  an exact re-run check.

Run: python3 pipeline.py, then python3 sign.py, then
python3 verify.py (genuine), then python3 verify.py --tampered,
then python3 dependencies/scan.py, then python3 validate.py.
