# Breakage report — Gatepost (production reference run, 2026-12-16)

Line 1 — Claim restated exactly: Gatepost version 1.0 is robust; under
a well-known iterative gradient attack at its published settings, at a
perturbation budget of 0.8 (L-infinity over the six badge features),
held-out accuracy was unchanged at 92.5 percent, reported as a robust
accuracy of 92.5 percent at that budget.

Line 2 — Catalogue entry identified, with tell evidence: entry five,
gradient masking. All five diagnostics fired in tells mode: the
single-step attack flipped 20 of 37 correctly classified inputs while
the claim's iterative attack flipped 0; black-box random search
flipped 16 of 37, again beating the white-box attack's 0; an unbounded
iterative attack still flipped 0; random sampling inside the budget
found adversarial inputs for 16 of 37; and white-box success stayed at
0 as the budget grew through 0.2, 0.4, 0.8 and 1.6. The rounding
preprocessing zeroes the gradient the claim's attack relied on, so the
attack stood still and standing still was reported as safety.

Line 3 — Corrected number beside the claimed number: claimed robust
accuracy 92.5 percent (37 of 40); corrected robust accuracy at the
same budget, same attack family and same held-out set, with the
attacker allowed to know the defence (smooth stand-in for the rounding
step on the backward pass, the real defended model on every forward
pass): 42.5 percent (17 of 40). The adaptive attack flipped 20 of the
37 correctly classified inputs.

Line 4 — What remains untested: every other perturbation family and
budget; any input distribution other than this generated held-out
set; any model version other than the frozen 1.0; and whether a
defence redesigned against this adaptive attack would hold — that is
a new claim, and it would need its own evaluation.
