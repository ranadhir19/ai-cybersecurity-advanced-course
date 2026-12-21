# Provided media — provenance note

All files in this folder are synthetic and course-created for this
exercise. No real media, real person, real organisation or real
system is depicted. Harbourline Assist is a fictional council-
services multi-agent system invented for this course.

Files:
- intake_note.txt — a fictional intake note, with its signed
  provenance record (intake_note.txt.prov.json). The checker
  reports it consistent.
- records_summary.txt — a fictional records summary, with its
  signed provenance record (records_summary.txt.prov.json).
- records_summary_changed.txt — the same summary with one line
  added after its record was written. Checked against the original
  record, the checker reports it changed since record.
- payments_memo.txt — a fictional payments memo with no provenance
  record at all. The checker reports it unknown, never as false:
  absence of provenance is not evidence of forgery.

Records state the creator, the creation time and the processing
steps in plain fields, and are signed so later edits are
detectable. The signing key is a sandbox demo key printed in
provenance.py and labelled as such; it protects nothing outside
this exercise.

Lab model: provided systems in the sandbox only. Only test
systems you own, or systems you hold written permission to test.
