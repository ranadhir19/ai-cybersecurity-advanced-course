# CSA 1.03 Part 3 — Exercise

Run both modes on the provided model:

```
python3 evaluate.py --mode tells
python3 evaluate.py --mode adaptive
```

Then write your own breakage report in the four-line format of
`breakage_report_template.md`: the claim restated; the catalogue entry
identified, with tell evidence; the corrected number beside the
claimed number, with the threat model restated; and what remains
untested.

Marking: self-check against `reference/` once you have written your
own report — not before. A report that quotes the corrected number
without its budget and threat model has not passed, however accurate
the number is.

Lab rule: all work uses the provided fictional model and generated
data in the sandbox; only systems you own, or systems you hold
written permission to test. Your report feeds the Part 4 grading,
where the pass mark is 7 of 10 and the redo routing is in the Part 4
exercise.
