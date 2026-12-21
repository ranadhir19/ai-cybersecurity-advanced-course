# Labelled sample — provenance

The labels in `labels.csv` cover legacy-rule alerts only: every row is
an alert the legacy rule already raised, labelled true_positive or
false_positive after review. Events the legacy rule never alerted on
were never labelled, so this sample contains no labelled examples of
anything the legacy rule missed.

Consequence, stated plainly: precision on the labelled alerts can be
examined with the harness, but recall is not estimable from this
sample at all — the denominator (all genuinely malicious events,
including those the legacy rule missed) does not exist in the sample.
Do not quote a recall figure derived from this sample.
