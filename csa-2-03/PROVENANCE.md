# CSA 2.03 — Provenance Note for the Provided Pipeline

Lab model: provided pipeline in the sandbox only. Only test
systems you own, or systems you hold written permission to test.

- Data source: twelve course-authored synthetic training rows
  for Caliper, a fictional defect-spotting model at the fictional
  Ternwick Components. The rows are written out in full inside
  pipeline.py so a learner can read every value the model was
  trained on. No real data, no real firm.
- Dependencies: Python standard library only, plus one vendored
  dependency (dependencies/textnorm.py, version 1.0.0) pinned by
  hash in dependencies/pinned_manifest.txt and checked by
  dependencies/scan.py before the build proceeds.
- Backbone origin: course-authored synthetic weights, held in
  artefact/backbone.json in a JSON weights format that cannot
  execute code on loading. The backbone is a format and origin
  demonstration, not a pretrained model, and the ledger says so.
- Signing: an HMAC-SHA256 signature with a demonstration key
  printed in sign.py. It demonstrates the sign, verify, refuse
  order inside the sandbox; it is not a production key and
  protects nothing outside this exercise.
