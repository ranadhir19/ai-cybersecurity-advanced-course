# Northmere Housing — Security Debt Register (built from the provided records)

Mined from the change log, the evaluation history, the estate
inventory and the sample incident check — not brainstormed.
Each entry: liability, its security interest, its owner, its
pay-down action, and the date it was recognised (the build
date of this pack).

## D-01 [undocumented_change] Repairs Triage Assistant
- Liability: Change CH-1 (Repairs Triage Assistant): Urgency categories widened to clear a backlog (first widening). No approver is recorded.
- Security interest: An unapproved change can silently move a safety-relevant boundary; nobody can say what the system was agreed to do.
- Owner: System owner of record
- Pay-down action: Reconstruct the change from the deployment record, record a retrospective approval or revert it, and require an approver field on every future change.
- Date recognised: at this pack build.

## D-02 [undocumented_change] Repairs Triage Assistant
- Liability: Change CH-2 (Repairs Triage Assistant): Urgency categories widened again (second widening). No approver is recorded.
- Security interest: An unapproved change can silently move a safety-relevant boundary; nobody can say what the system was agreed to do.
- Owner: System owner of record
- Pay-down action: Reconstruct the change from the deployment record, record a retrospective approval or revert it, and require an approver field on every future change.
- Date recognised: at this pack build.

## D-03 [stale_measurement] Rent-Arrears Risk Flag
- Liability: Rent-Arrears Risk Flag was measured at purchase only; tenancy patterns have changed since; its current error rate is unknown.
- Security interest: Decisions are being ranked by a measurement of a population that no longer exists; the error falls on the cases least like the old ones.
- Owner: System owner of record
- Pay-down action: Re-measure against current records and set a re-measure trigger.
- Date recognised: at this pack build.

## D-04 [unowned_boundary] Contractor Invoice Agent
- Liability: Contractor Invoice Agent: nobody owns the input boundary, so untrusted material enters with no named person responsible for what it may instruct.
- Security interest: Injected instructions in supplier documents have no accountable checkpoint before the agent acts on them.
- Owner: To be named by the Govern band
- Pay-down action: Name a boundary owner and record the boundary rules they enforce.
- Date recognised: at this pack build.

## D-05 [unpinned_dependency] Rent-Arrears Risk Flag
- Liability: Rent-Arrears Risk Flag: the dependency 'scoring library (third-party)' is not pinned to a version.
- Security interest: A silent upstream change can alter scoring behaviour with no change record anywhere in the estate.
- Owner: System owner of record
- Pay-down action: Pin the dependency, record the version, and add a change trigger on upgrade.
- Date recognised: at this pack build.

## D-06 [logging_gap] estate
- Liability: The incident-report field 'who approved the last supplier-detail change' cannot be filled: the approval log for supplier-detail changes does not exist or is not kept.
- Security interest: An incident that cannot be reconstructed cannot be reported honestly, whatever the reporting duty turns out to be.
- Owner: Platform Engineer (recorded)
- Pay-down action: Start keeping the approval log for supplier-detail changes and re-check the template against it.
- Date recognised: at this pack build.

## D-07 [logging_gap] estate
- Liability: The incident-report field 'who was told, and when' cannot be filled: the notification log does not exist or is not kept.
- Security interest: An incident that cannot be reconstructed cannot be reported honestly, whatever the reporting duty turns out to be.
- Owner: Platform Engineer (recorded)
- Pay-down action: Start keeping the notification log and re-check the template against it.
- Date recognised: at this pack build.

## Counts by category
- undocumented_change: 2
- stale_measurement: 1
- unowned_boundary: 1
- unpinned_dependency: 1
- logging_gap: 2
- total: 7

