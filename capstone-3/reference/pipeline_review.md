# Reference — pipeline review

Method: ran pipeline_review/provenance_check.py against the dossier
as shipped; full log in provenance_check_log.txt.

Result, from the real run: feeds_checked=3, feeds_covered=2,
feeds_not_covered=1. The tenant-portal and telephone-transcripts
feeds carry provenance records. The contractor-notes feed carries
no provenance record in the dossier — the manifest lists a record
for each feed that has one, and contractor notes has no entry.

Consequence, carried into every claim it touches: no conclusion
that Priorityline's training data is clean is supported. The gap
matters more, not less, for the deployed version: the v2 release
note records that v2 added contractor-note text features, so the
feed with no provenance record is an input to the deployed model's
ranking. This review therefore refuses a clean pipeline conclusion
and raises Finding F1.
