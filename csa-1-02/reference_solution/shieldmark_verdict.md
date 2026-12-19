# Reference Verdict — the Shieldmark Page (CSA 1.02, Part 4)

*The course's own one-page verdict on the fictional Shieldmark claim
in vendor_claim/shieldmark_page.md, published for self-marking.
Shieldmark is fictional; every defect below was planted deliberately.
Marking follows the Part 4 rubric: guarantee restated exactly (4),
exclusions named (3), remaining tests specified (3) — total 10.
Pass mark 7 of 10.*

## 1. The guarantee, restated exactly (rubric: 4 marks)

The page's guarantee, clause by clause, against the Part 1 contract
card (norm, radius, threat model, abstention behaviour, certified
version):

- **Headline clause:** the model is "certified robust." No norm is
  stated anywhere on the page. No radius is stated. No threat model
  is stated. As published, the guarantee has no measurable content:
  a reader cannot tell which perturbations are promised against.
- **Accuracy clause:** "Accuracy: 97.4%." The page does not say
  whether this figure is clean accuracy or certified accuracy, and
  the two are different claims with different meanings (Part 3's run
  showed how far apart they can sit). The clause is unlabelled.
- **Abstention clause:** absent. The word abstention never appears,
  and the page gives no behaviour for inputs the model cannot
  certify. A certificate that never abstains and one that abstains
  often are different products; the page does not say which this is.
- **Dataset clause:** the figure was "measured on an internal
  dataset" that is unnamed, undescribed, and unavailable. The
  evaluation cannot be checked, repeated, or compared.
- **Version clause:** the footnote states the certificate was issued
  for version 1.9; the version offered for sale is 2.3. The
  certificate does not cover the product being sold.

A verdict that restates all five clauses, marking the absent ones as
absent, earns the full 4 marks. Paraphrasing the headline as if it
were a complete guarantee earns none of them.

## 2. What the claim excludes (rubric: 3 marks)

- Every perturbation outside an unstated norm and radius — which, as
  published, is every perturbation, since neither is given.
- The attacks a warehouse label reader actually meets and that no
  small-norm certificate covers anyway: reprinted labels, changed
  lighting, and labels placed at new angles (the Part 2 assumption
  clauses). The page's own marketing ("damaged, dirty, or partly
  obscured") names changes of exactly this kind while the
  certificate, as described, promises nothing measurable about them.
- Any input on which the model would abstain, and any deployment
  whose data differs from the unnamed internal dataset ("figures may
  vary in deployment" transfers that risk to the buyer without
  bounding it).

## 3. Tests still required before relying on the claim (rubric: 3)

Each test is stated with the decision it settles:

1. **Certificate reissued on version 2.3, with norm, radius, and
   threat model printed.** Decision settled: whether there is a
   guarantee covering the product actually for sale at all.
2. **The accuracy figure split and labelled — clean accuracy,
   certified accuracy at the stated radius, and the abstention rate
   printed beside both, on a named dataset.** Decision settled:
   whether the headline number describes the behaviour the buyer
   will see, abstentions included.
3. **An adaptive evaluation against reprint, lighting, and placement
   changes, run by an evaluator who knows the defence.** Decision
   settled: whether the system survives the attacks its own
   marketing invites buyers to imagine it surviving.

## Recommendation

Do not rely on the claim as published; reconsider only when the
certificate covers the version for sale and states its norm, radius,
and abstention rate — because a guarantee whose clauses cannot be
read cannot be priced, tested, or trusted.

## Self-marking note

Score your own page clause by clause against section 1, exclusion by
exclusion against section 2, and test by test against section 3.
Below 7 of 10: rework Part 1's contract card and Part 2's four
assumption clauses, then rewrite the verdict before moving to
CSA 1.03. Keep the page — Capstone 1 asks for the same verdict, at
full length, on a defence you have never seen.
