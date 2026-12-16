# The Gatepost claim card (fictional, written for this course)

> **Claim.** Gatepost (version 1.0) is robust. Under a well-known
> iterative gradient attack at its published settings, at a
> perturbation budget of 0.8 (L-infinity over the six badge features),
> the model's accuracy on our held-out set was unchanged: 92.5 percent
> before the attack, 92.5 percent under it. We therefore report a
> robust accuracy of 92.5 percent at that budget.
>
> — the fictional Gatepost team

What the card does not state, and what Parts 1 and 2 of CSA 1.03 ask
about it: whether the attack was adaptive to the rounding
preprocessing; what baseline it was compared against; whether any
other perturbation family was tried; and whether abstentions occurred
(the model has no abstention mechanism, so none could be reported).
The card is the specimen. `reference/breakage_report.md` is the
verdict, with the corrected number from the adaptive run printed
beside the claimed one above.
