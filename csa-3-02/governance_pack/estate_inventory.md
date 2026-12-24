# Northmere Housing — Provided Estate Inventory

Provenance note: this inventory is synthetic and course-created for
CSA 3.02. Northmere Housing is a fictional social-housing provider
invented for this course; its three systems, records and incident are
fictional. No real organisation, system or person is described. The
machine-readable form of these records is provided_records.json in
this folder; build_pack.py builds the pack from that file, so the
filmed pack and this inventory can never drift apart.

## Systems

### Repairs Triage Assistant
- Owner: Repairs Service Lead (recorded).
- Purpose: reads tenant messages and sorts repair requests by
  urgency for the repairs desk.
- Inputs: tenant messages submitted through the housing portal
  (untrusted text). Input boundary owner: Repairs Service Lead
  (recorded).
- Dependencies: message classification library (pinned), portal
  session service (pinned).
- Cryptography: tenant messages in transit under TLS 1.3; message
  store at rest under AES-256. Tenant correspondence is retained
  seven years.

### Rent-Arrears Risk Flag
- Owner: Housing Income Manager (recorded).
- Purpose: ranks rent-arrears cases so a human officer visits the
  households most likely to need help first.
- Inputs: rent account balances, payment history and tenancy records
  from the housing management system. Input boundary owner: Housing
  Income Manager (recorded).
- Dependencies: third-party scoring library (NOT pinned to a
  version), housing management system export (pinned).
- Cryptography: case data at rest under AES-256; officer device sync
  in transit under TLS 1.2 minimum. Arrears case files can be
  re-opened in disputes and audits more than a decade later
  (confidentiality lifetime twelve years).

### Contractor Invoice Agent
- Owner: Finance Systems Officer (recorded).
- Purpose: matches contractor invoices to work orders and prepares
  payments for human approval.
- Inputs: supplier invoices and supplier messages arriving by email
  (untrusted documents). Input boundary owner: NOT RECORDED — this
  silence is a gap, and the pack records it as one.
- Dependencies: document extraction library (pinned), payments
  service connector (pinned).
- Cryptography: signed payment artefacts under RSA-2048 signatures
  issued by the payments service; invoice store at rest under
  AES-256. Financial records are retained seven years.

## Change records (as provided)

- CH-1, Triage Assistant: urgency categories widened to clear a
  backlog. Approver: NOT RECORDED.
- CH-2, Triage Assistant: urgency categories widened again.
  Approver: NOT RECORDED.
- CH-3, Invoice Agent: invoice-to-work-order matching threshold
  adjusted after a supplier query. Approver: Finance Systems
  Officer (recorded).

## Evaluation records (as provided)

- Triage Assistant: evaluated at deployment and re-measured March
  2025 against the current category set. Status: current. Trigger:
  re-measure on any category change and every six months.
- Rent-Arrears Risk Flag: measured at purchase only; tenancy
  patterns have changed since. Status: stale. Trigger: none
  recorded.
- Invoice Agent: evaluated at deployment and drift-checked monthly
  since. Status: current. Trigger: drift check monthly; full
  re-measure on any extraction-library change.

## Shadow-AI records (as provided)

- Expense claims name a transcription app, Callnote Scribe, used by
  two repairs-team members on tenant calls. It holds tenant call
  notes, which are personal data. No owner candidate is recorded.
- The staff survey names a spreadsheet add-on, Sheetwise AI, used by
  the housing income team on arrears case notes pasted by officers.
  Owner candidate: Housing Income Manager.

## Sample incident record (as provided)

A supplier invoice carried bank details that did not match the work
order; the invoice agent prepared the payment and a human approver
stopped it at review. The estate's records can fill five of the
seven incident-report fields; the approval log for supplier-detail
changes and the notification log are not kept. The field-by-field
check is built in reference_run/incident_check.txt.
