# CSA 3.02 — Building the Governance Pack

Companion folder for CSA 3.02 Part 3 (Coding Session) of Advanced
AI and Cybersecurity — The Complete Course.

Lab model and legality rule, first: all work in this folder uses
provided systems in the sandbox. Only test systems you own, or
systems you hold written permission to test. Governance work here
is paper and provided-record work; no technique in this folder is
directed at any real system.

## What this folder is

The Northmere Housing governance pack, built from provided records
rather than written from memory. Northmere Housing is a fictional
social-housing provider invented for this course; its three AI
systems (a repairs triage assistant, a rent-arrears risk flag and a
contractor invoice agent), its records and its sample incident are
synthetic and course-created.

- governance_pack/estate_inventory.md — the provided estate
  inventory (systems, owners as recorded, inputs, change and
  evaluation records) with its provenance note.
- governance_pack/provided_records.json — the same records in
  machine-readable form; the builder mines this file.
- governance_pack/build_pack.py — the plain builder (stdlib only)
  that produces the pack: the framework mapping, the incident
  template check, the debt register, the crypto-agility inventory
  and the shadow census.
- governance_pack/*_template.md — the five document templates the
  build follows.
- reference_run/ — the pack as actually built from the records:
  register counts by category, the template check against the
  sample incident, the census decisions. No outcome is asserted
  anywhere in this course's materials that is not reproduced by
  running the builder on the provided records.

The framework named in the mapping is the NIST AI Risk Management
Framework, cited at idea level: its functions are described in this
course's own words, no framework text is reproduced, and the
framework is voluntary guidance with no pass mark — the mapping is
work, not a certificate.

## Part 1 figures

- part1_figures/ — Artefacts 3.02-A and 3.02-B (Northmere estate card; four-functions summary card with the three gaps).

## Part 2 figures and worksheets

- part2_figures/ — Artefact 3.02-C (the Northmere RMF mapping board, gaps circled) and Artefact 3.02-D (blank debt-ledger template and trilemma worksheet).

## Part 4 specimen pack

- part4_specimen/ — Artefact 3.02-E (the Sablewick Logistics specimen pack: estate summary, three candidate risks with evidence, debt register summary, spending line, blank board one-pager template, and a reference one-pager that prices its own choice). Sablewick Logistics is a fictional freight firm invented for this course; every figure in the pack is synthetic and course-created.

## Run it

    python3 governance_pack/build_pack.py
    python3 validate.py

The exercise (EXERCISE.md) rebuilds the pack with the evaluation
history record removed and asks which entries silently disappear.
