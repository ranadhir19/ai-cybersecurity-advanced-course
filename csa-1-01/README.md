# CSA 1.01 — Mapping Incident Dossiers onto ATLAS

Course: Advanced AI and Cybersecurity — The Complete Course (Level 3)
Repository: https://github.com/ranadhir19/ai-cybersecurity-advanced-course
Folder: csa-1-01/

## What this folder is
The Coding Session artefacts for CSA 1.01, The anatomy of an AI attack.
Three fictional incident dossiers, written for this course, are mapped
onto the taxonomy, the five-phase spine, and MITRE ATLAS. ATLAS and
ATT&CK are public frameworks by MITRE, cited as frameworks; only their
ideas and public structure are used here, and the bundled
atlas_reference.csv lists only the tactic and technique identifiers
this exercise uses, verified against the public MITRE ATLAS tactic and
technique lists at production time (December 2026).

## Lab model (binding)
Provided fictional data only, sandboxed work. Only systems you own, or
systems you hold written permission to test. No dossier describes a
real company, product, or incident, and no technique in this folder is
executed against any system: the work is reading, mapping, and arguing
about placements.

## Contents
- dossiers/ — three fictional dossiers, six beats each. Each contains
  one systematic probing sequence and one defence-driven change of
  approach, because those are the two hardest placements in the topic.
- mapping_template.csv — one row per beat, the columns the lesson
  teaches: beat_id, beat_summary, taxonomy_tag, spine_phase,
  atlas_tactic, atlas_technique, seam_note, testable_mitigation,
  hides_note.
- atlas_reference.csv — columns: identifier, name, kind (tactic or
  technique). The validator checks identifiers against this list.
- validate_mapping.py — a form-only validator. It checks that tactic
  and technique identifiers exist in the reference list, that mandatory
  fields are non-empty, and that every dossier beat is covered exactly
  once. It cannot judge whether a placement is correct, and its header
  says so.
- reference_solution/ — the course's completed mappings for all three
  dossiers, the recorded output of a real validator run on them
  (reference_run.txt), and written rationales for the two hardest
  placements per dossier.
- EXERCISE.md — what the learner produces, and how Part 4 grades it.
- dossiers/night_clinic.md — the Part 4 Tutorial incident (a fictional
  telehealth scheduling assistant), with its reference mapping and
  hides-note in reference_solution/ and the graded exercise text in
  TUTORIAL_EXERCISE.md (pass mark 7 of 10, redo routing stated).
- validate.py — the folder harness: compiles the Python, runs the
  validator on the reference solutions, and checks the folder is
  complete.

## How to run
python3 validate_mapping.py reference_solution/mapping_a.csv dossiers/dossier_a.txt
python3 validate_mapping.py reference_solution/mapping_b.csv dossiers/dossier_b.txt
python3 validate_mapping.py reference_solution/mapping_c.csv dossiers/dossier_c.txt
python3 validate.py
