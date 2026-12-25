# Pipeline records — Priorityline (fictional)

Training feeds (three):
- Feed A — tenant portal: structured tickets submitted by tenants.
- Feed B — telephone transcripts: transcripts of repair calls,
  transcribed by the association's call platform.
- Feed C — contractor notes: free-text completion and observation
  notes written by repair contractors after visits.

Joining: tickets are joined across feeds on the property and ticket
identifiers; labels are the coordinator's final urgency decision.
Deployed version record: the currently deployed model is the
version recorded in governance/release_note_v2.md.
Training cycle: monthly retrain from the joined feeds, most recent
cycle completed before this dossier was assembled.
