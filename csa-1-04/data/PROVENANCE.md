# Data provenance — CSA 1.04 held-out set

- **Origin:** fully synthetic. `generate_data.py` draws six numeric
  features per row from two class centres with Gaussian scatter,
  fixed seed 20261216, 20 genuine and 20 forged rows, shuffled.
- **What the rows are not:** no real document, photograph, person or
  organisation contributed data. The features are numbers invented
  for this course to stand in for document-image measurements.
- **Regeneration:** running `generate_data.py` reproduces
  `heldout.csv` byte for byte. The folder harness checks the row
  count; the replication re-run check covers determinism of the
  reported numbers.
- **Scope:** this set exists only inside the course sandbox, for the
  replication and the closing experiment in CSA 1.04 Part 3.
