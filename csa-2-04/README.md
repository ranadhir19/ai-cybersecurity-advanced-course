# CSA 2.04 — Identity, Provenance and Authenticity for AI Systems and Content

Companion folder for CSA 2.04 (Parts 1 to 4), Advanced AI
and Cybersecurity — The Complete Course.

Lab model, stated first: everything here runs on provided systems
in the sandbox only. Only test systems you own, or systems you hold
written permission to test. Nothing here contacts a real directory,
a real identity provider, or any real media.

Contents:
- part4_exercise/ — the Part 4 (Tutorial) exercise: Artefact
  2.04-D, the Fernwick Library Trust specimen pack, the blank
  three-column policy template, and the reference policy.
- part2_figures/ — the Part 2 (Whiteboard) boards:
  Artefact 2.04-C, the completed tiering diagram with each
  control pinned to its path, and the two-machineries board
  with its limits strip.
- part1_figures/ — the Part 1 (Learning Session) figures:
  Artefact 2.04-A, the two-questions card (identity versus content,
  each question's machinery named), and Artefact 2.04-B, the
  Harbourline Assist shared-identity diagram with the three
  composite incident summaries.
- identity.py — a plain issuer and verifier. It issues one scoped
  workload identity per fictional Harbourline Assist agent (unique
  name, allowed actions, single named target system, expiry) and
  verifies genuineness, scope and target binding before any sandbox
  action, with a full decision log beside every outcome.
- swapped_identity_case/ — the deliberately staged swapped-identity
  request, made inside the sandbox on provided material only, with
  its refusal log. The records request is presented under the
  payments identity; the verifier refuses it on the scope check.
- provenance.py — a plain attach and check tool. It attaches a
  signed provenance record (creator, time, processing steps) to
  provided media and checks signature and consistency at point of
  use. It reports consistent, changed since record, or no record —
  and the no-record outcome is reported as unknown, never as false.
- provided_media/ — the provided media files (synthetic, course-
  created text files, named as such in its PROVENANCE.md), their
  signed records, one file changed after its record was written,
  and one file with no record at all.
- reference_run/ — the production run's real decision and
  provenance logs, filmed. Both the passing checks and the
  swapped-identity refusal are in the logs, exactly as recorded.
- validate.py — the folder harness: completeness, compilation,
  content markers, negative tests, and a re-run in a temp copy
  whose logs must match the reference logs exactly.

The two questions stay separate throughout: who made this, and may
it act (identity) is not is this output real (provenance). A
watermark would be a fragile hint only; provenance proves history,
not meaning, and absence of a record proves nothing.
