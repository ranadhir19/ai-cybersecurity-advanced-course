# Reference detections — as run

The three starter detections were run as reviewed, with no change to
their claim cards:

- D1 — Off-hours sign-in by a shared or vendor account: fired on the
  svc-repairs-vendor sign-ins and on the benign hd-admin maintenance
  sign-ins (the false positive inside the budget).
- D2 — Mailbox access by a non-owner: fired on the svc-repairs-vendor
  mailbox rows, exports ranked above reads.
- D3 — Unusual endpoint process under a service account: fired on
  archive-export.exe under svc-repairs-vendor, and on patchtool.exe
  under hd-admin (benign, outside the budget's true positives).

Each detection's per-detection review record is in `detections/`.
