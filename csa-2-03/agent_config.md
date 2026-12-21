# Benchhand — Scoped Coding-Agent Configuration (as reviewed)

Benchhand is the fictional coding assistant from CSA 2.03 Parts
1 and 2. This is its configuration for work on the provided
pipeline, written so every grant and every denial is a line a
reviewer can read.

- Allowed paths: csa-2-03/pipeline.py, csa-2-03/provenance.py,
  csa-2-03/dependencies/, csa-2-03/tests/ — read and propose
  changes only.
- Denied: the secret store (no read, no list), sign.py's key
  material in any real deployment, every folder outside
  csa-2-03/, and all learner records.
- Release branch: no write access. Benchhand may open a
  proposal against a working branch; it may never merge.
- Review gate: every proposed change passes a human review gate
  before it lands. No change is self-approved, however small.
- Execution: sandboxed, on the provided pipeline only, with no
  route out to the public network. Only test systems you own,
  or systems you hold written permission to test.
- Logging: every proposed change, every tool call and every
  refusal is written to the run log a reviewer can read.

The exercise in EXERCISE.md asks which one permission you would
remove first, and which task that removal would break.
