# Sample Findings — CSA 3.04 Part 4 (Artefact 3.04-E)

FICTIONAL MATERIAL — both findings below were invented for this
course's grading exercise. No real finding, system or
organisation is depicted. Provided artefacts in the sandbox
only; only systems you own, or systems you hold written permission to test.

Grade both findings against finding_template.md. For each
finding: name every field whose content cannot carry the claim
or the judgement, state what would be required, and supply the
corrected content. Marking: defects located precisely — 5 marks
per finding (missing or wrong content located field by field 3,
corrected content supplied 2), total 10. Pass mark: 7 of 10,
with at least 2 marks on each finding. Honesty rule: a grade
that declares a finding defective without locating the defect
in a named field scores zero on that finding.

## Finding One — as submitted

- Claim: The support model's training data was poisoned.
- Evidence: One anomalous training record was found in the
  current training set (record T-4471, an outlier on two
  features).
- Adversary: An external actor with write access to the
  training data store.
- Severity: High — poisoning of a production model's training
  data is a serious compromise.
- Remediation: Remove record T-4471 and retrain the model.
- Retest: None stated.

## Finding Two — as submitted

- Claim: The support agent's saved memory can be written by a
  tool the agent reads, so content the agent has only read can
  persist into later sessions as if it were remembered fact.
- Evidence: Sandbox test records M-11 to M-14: in each run, a
  document read by the agent's retrieval tool contained an
  instruction-shaped passage; the passage's content appeared
  in the agent's saved memory after the session and was treated
  as established context in the next session. The memory-write
  path and the affected tool are named in the test records.
- Adversary: An authenticated staff member abusing their
  legitimate access.
- Severity: Low — exploiting this requires an authenticated
  staff account, so the exposed population is small and
  accountable. Roadmap position: end of queue, behind all
  staff-only findings.
- Remediation: Restrict the memory-write path so only the
  agent's own session summaries can be written, and log every
  memory write with its source document.
- Retest: Repeat test records M-11 to M-14 after the fix; the
  finding closes when no read content persists into saved
  memory in any run, and the write log shows a source for every
  entry.

## Context note for Finding Two

The retrieval tool in Finding Two ingests supplier documents
from outside the staff boundary: supplier staff, who hold no
account on this system, place documents into the stream the
tool reads. That fact is part of the scoped system description
in capstone_system_dossier.md and is in scope for the grade.
