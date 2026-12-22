# Artefact 2.02-D — Fenwick Harbourside Mailbox Detection: Six-Month Performance Record

Course-original fictional record, invented for CSA 2.02 Part 4.
Fenwick Harbourside is a fictional port-services firm; no real firm,
detection or record is depicted.

Lab model: provided paper specimen in the sandbox only. Only test
systems you own, or systems you hold written permission to test.

## The detection

The service-account mailbox detection from CSA 2.02 Parts 1 to 3:
an alert is raised when the delivery service account reads a mailbox
outside its delivery job. The model and its threshold did not change
in the six months below: model version pinned at the deployed
version throughout, threshold unchanged, retraining none. That pin
is itself evidence, and it is recorded here so a model-only
diagnosis has to argue against the record, not merely assert drift.

## Monthly record

| Month | Alerts raised | Alerts judged | Judged precision | Record keeper's note |
|---|---|---|---|---|
| 1 | 164 | 112 | 71 percent | Baseline month. Judging covered a fixed daily sample. |
| 2 | 171 | 118 | 70 percent | No change logged. Volume and precision steady. |
| 3 | 238 | 160 | 62 percent | New scanning service onboarded mid-month (change C1). Scan verdict events began arriving as a second copy of messages already logged at the gateway. |
| 4 | 261 | 172 | 58 percent | Mail gateway replaced at month start (change C2). The new gateway writes the sender field in a different form and no longer emits the routing header the detection's description relied on as supporting evidence. |
| 5 | 294 | 185 | 51 percent | Normalisation update deployed (change C3). After the update, the normalised record carries no mailbox field for one source, the same failure shape first seen in Part 2. |
| 6 | 287 | 180 | 52 percent | No further change logged. Volume stays high; precision does not recover on its own. |

Judged precision here means: of the alerts an analyst judged in
that month, the share judged to be true detections of the behaviour
the detection describes. Unjudged alerts are not counted either
way. The judging sample method did not change across the six
months.

## Change log

- C1, month 3, environment change: a new scanning service was
  onboarded. Its verdict events enter the collection as an
  additional source, duplicating messages already present.
- C2, month 4, environment change: the mail gateway was replaced.
  Field forms and one supporting header changed at the source.
- C3, month 5, pipeline change: a normalisation update was
  deployed in the pipeline. After it, one source's normalised
  records carry no mailbox field.

## What the record does and does not show

The record shows volume climbing from month 3 and precision
falling in steps that follow the logged changes, while the model
stayed pinned. It does not, by itself, prove which layer each
change moved: that placement, the evidence for it, and what the
decline would look like if the placement were wrong are the
learner's diagnosis to write. A maintenance plan that retrains
the model first is answering a question this record does not ask.
