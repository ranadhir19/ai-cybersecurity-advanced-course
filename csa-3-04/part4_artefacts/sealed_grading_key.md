# Sealed Grading Key — CSA 3.04 Part 4 (Artefact 3.04-E)

SEALED — open only after grading both findings in
sample_findings.md yourself. FICTIONAL MATERIAL throughout.

## Finding One — the unsupported claim

The claim may even be true. As written, the evidence cannot
carry it. Defects, field by field:

- Evidence (defective): one anomalous record shows an anomaly,
  not a poisoning. Nothing consulted the provenance log, so
  there is no record of who or what wrote T-4471, when, or
  through which feed. Nothing compared the record against the
  data's signed history, so a legitimate late correction and a
  planted record look identical in this evidence. One record
  also cannot show the pattern a poisoning claim needs — a
  planted record is placed to change behaviour, and no
  behaviour change is evidenced at all.
- Adversary (unsupported): the named adversary is asserted,
  not evidenced. No access path from an external actor to the
  training data store is shown; the same evidence is equally
  consistent with an internal error or a data-quality fault.
- Severity (a naked score): "High" is argued from the claim's
  category, not from reach, consequence and visibility. If the
  claim is unproven, a severity built on it is unproven too.
  No naked score stands.
- Remediation (premature): removing one record and retraining
  treats the asserted cause as settled. If the write path —
  whatever it is — stays open, the retrain inherits it.
- Retest (missing): the field is empty. A finding with no
  retest written cannot be closed, only forgotten.

Corrected content required: a provenance-log extract for
T-4471 (writer, time, feed); a comparison against the signed
history; evidence of behavioural effect or an honest downgrade
of the claim to "anomalous record, cause undetermined"; and a
retest that re-runs the provenance and history checks on the
retrained model's full training set.

## Finding Two — the misjudged severity

The evidence is good. The judgement is argued against the
wrong adversary, and the roadmap position inherits the error.

- Adversary (wrong): the finding's own context places the
  retrieval tool's input outside the staff boundary — the tool
  ingests supplier documents, and supplier staff hold no
  account on this system. The adversary the evidence actually
  implies is anyone who can place a document in the supplier
  stream. No staff account is required at all.
- Severity (rebuilt): Reach — anyone who can place a document
  in the supplier stream, a wider and less accountable
  population than authenticated staff. Consequence — content
  an attacker chose persists in saved memory and is treated as
  established context in later sessions, so one placed document
  can steer later work repeatedly, not once. Visibility — the
  memory write itself is the mechanism, and until the
  remediation's write log exists, a planted memory entry is
  indistinguishable in the record from a legitimate one. On
  reach, consequence and visibility together, the severity is
  high, not low — argued, never a naked score.
- Remediation (sound, mis-sequenced): the stated remediation
  is the right fix; its defect is only its queue position.
- Roadmap position (corrected): the remediation moves from
  the end of the queue to near its head — ahead of staff-only
  findings — because the corrected adversary can reach the
  weakness without any account, and every week it waits is a
  week the supplier stream stays open.

## Marking reminder

5 marks per finding: missing or wrong content located field
by field 3, corrected content supplied 2. Pass mark: 7 of 10,
with at least 2 marks on each finding. A grade that declares a
finding defective without locating the defect in a named field
scores zero on that finding.
