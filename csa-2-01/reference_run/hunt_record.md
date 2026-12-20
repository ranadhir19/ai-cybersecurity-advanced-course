# Hunt Record — Marshgate (completed, reference run)

Hypothesis (stated before the run, falsifiable): if a vendor
maintenance account were stolen, its use would break three habits
at once — outside the maintenance window, from a workstation that
account has never used, and touching file shares its maintenance
work never touches.
Kill criteria (stated before the run): the hypothesis dies for a
session if any one of the three departures is absent, or if the
supporting records give the session a legitimate explanation.
Analyst budget (stated before the run): 5 sessions.

## Per-session record (top 5 at budget)
1. VEND-104, vendor.maint, score 7 — FINDING for handover. All
   three departures present: hour 23 outside the usual hours,
   host WS-07 never used by this account, shares payroll,
   dispatch and intake outside its usual set. No supporting
   record in the lake explains it.
2. ENG-207, eng.ben, score 4 — DEAD END. Hour and host depart,
   shares do not. Supporting records: a night-shift engineer
   covering a breakdown; the share touched is his usual
   maintenance share. Logged with its evidence.
3. SCAN-311, scanner.svc, score 4 — DEAD END. Hour departs and
   the share set widens, host is its usual scanner host.
   Supporting records: a stock count waking the subnet.
4. S-035, ops.ana, score 2 — ROUTINE on pivot. Hour-only
   departure; host and shares are the account's own.
5. S-036, eng.ben, score 2 — ROUTINE on pivot. Hour-only
   departure; host and shares are the account's own.

## Dead-end log
ENG-207 and SCAN-311, with the evidence above. Both consumed
budget and are counted in the cost below.

## Precision at budget
1 of 5 reviewed sessions became a finding. Dead ends: 2.
Routine false leads inside the budget: 2 (both hour-only
departures — the ranking's known weakness on this lake, and the
first thing the next hunt should fix). No other precision is
quoted for this hunt.

## Handover note
Session VEND-104 is handed to the analyst with its ranked-list
reasons, the two dead ends that surround it, and the kill
criteria the hypothesis survived. The hunt declares no incident;
whether VEND-104 becomes an investigation is the analyst's
decision, made on this preserved evidence.
