# Northmere Housing — RMF Mapping (built from the provided records)

Framework: the NIST AI Risk Management Framework, named as a
citation. Its functions are described in this course's own
words. The framework is voluntary guidance; nothing in this
mapping is a certification, and the framework has no pass mark.

## Govern band (cross-cutting rules every function obeys)

- Every system has a named owner, or the absence is a gap.
- Every input boundary has a named owner, or the absence is a gap.
- No change takes effect without a recorded approver.
- A silence in the records is recorded as a gap, never filled
  by invention.

## Repairs Triage Assistant

Map card:
- Owner: Repairs Service Lead (recorded)
- Purpose: Reads tenant messages and sorts repair requests by urgency for the repairs desk.
- Inputs: Tenant messages submitted through the housing portal (untrusted text).
- Input boundary owner: Repairs Service Lead (recorded)

Measure line:
- Last measured: at deployment and re-measured March 2025 against the current category set.
- Status: current. Trigger: re-measure on any category change and every six months.

Manage queue:
- [undocumented_change] Reconstruct the change from the deployment record, record a retrospective approval or revert it, and require an approver field on every future change.
- [undocumented_change] Reconstruct the change from the deployment record, record a retrospective approval or revert it, and require an approver field on every future change.

## Rent-Arrears Risk Flag

Map card:
- Owner: Housing Income Manager (recorded)
- Purpose: Ranks rent-arrears cases so a human officer visits the households most likely to need help first.
- Inputs: Rent account balances, payment history and tenancy records from the housing management system.
- Input boundary owner: Housing Income Manager (recorded)

Measure line:
- Last measured: at purchase only; tenancy patterns have changed since.
- Status: stale. Trigger: none recorded.
- This measurement is stale (see debt register D-STALE).

Manage queue:
- [stale_measurement] Re-measure against current records and set a re-measure trigger.
- [unpinned_dependency] Pin the dependency, record the version, and add a change trigger on upgrade.

## Contractor Invoice Agent

Map card:
- Owner: Finance Systems Officer (recorded)
- Purpose: Matches contractor invoices to work orders and prepares payments for human approval.
- Inputs: Supplier invoices and supplier messages arriving by email (untrusted documents).
- Input boundary owner: GAP — no owner recorded for this boundary (see debt register D-UNOWNED).

Measure line:
- Last measured: at deployment and drift-checked monthly since.
- Status: current. Trigger: drift check monthly; full re-measure on any extraction-library change.

Manage queue:
- [unowned_boundary] Name a boundary owner and record the boundary rules they enforce.

