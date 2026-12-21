# Reference harness report

- Analyst budget: 5 alerts (fixed, as stated in the brief).
- Labelled alerts ranked: 12.
- True positives inside budget: 4 of 5.
- Precision at budget 5: 0.800 (4/5 = 80.0%).
- Recall: not estimable from the shipped labelled sample. The sample's
  labels cover legacy-rule alerts only, so no recall figure is quoted
  in this pack, and none should be derived from this sample.
- The one false positive inside the budget is A03, the hd-admin
  off-hours sign-in explained by a planned maintenance ticket.
- Full ranking and decision log: `harness_log.txt`.
