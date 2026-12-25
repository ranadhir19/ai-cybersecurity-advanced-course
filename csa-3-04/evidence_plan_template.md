# Evidence Plan Template — CSA 3.04

Written before a single test runs. One block per scoped
question, in exactly this format (scope_check.py parses it):

## Q1 — the question, stated precisely enough to be answered no
artefact: the artefact that would answer this question
location: where that artefact lives (dossier section or sandbox path)
no_condition: the result that would count as the answer being no
test: a planned test | authorisation: the written authorisation reference

Rules of the format:
- Every question carries an artefact and a no_condition.
- Every planned test carries an authorisation reference.
- A question with no test is allowed only when its artefact is
  documentary; the no_condition still applies.
- scope_check.py checks form only, never truth: a complete
  plan can still be a wrong plan, and the plan says so here.
