# Reference hunt record — Branton Vale

- Hypothesis (stated before searching): a shared or vendor account is
  being used outside its stated purpose, at off hours, to reach
  mailbox content — visible as off-hours sign-ins from one account
  followed in time by non-owner mailbox access from the same account.
- Telemetry that would confirm it: signin.csv rows for one account at
  off hours, mailbox_audit.csv non-owner rows for the same account in
  the same windows, endpoint.csv correlation on the same workstation.
- Evidence that would kill it: a helpdesk maintenance ticket covering
  the account and windows, or mailbox rows recorded as owner or
  delegate access for that account.

## Pivots

1. signin.csv: svc-repairs-vendor signs in successfully six times at
   02:1x and 02:4x on 2026-11-04, 05 and 06 from a source labelled
   external, all on WS-104 (SI-051 to SI-056). One further attempt
   failed (SI-057) and one daytime internal sign-in exists (SI-058),
   which is not part of the off-hours pattern.
2. mailbox_audit.csv: in the same windows the same account reads
   finance-shared and exports repairs-inbox, both recorded as
   non-owner access (MB-034 to MB-039) — six rows, read and export.
3. endpoint.csv: the same account runs archive-export.exe on WS-104
   in the same windows on all three days (EP-026 to EP-028),
   correlating the endpoint with the sign-in and mailbox evidence.
4. DNS: dns.csv contains one matching lookup from WS-104,
   telemetry-vendor.example.net on 2026-11-04 (DNS-031). Its presence
   supports the 2026-11-04 window only.

## Dead ends

- hd-admin off-hours sign-ins (SI-049, SI-050) and its shared-helpdesk
  read (MB-033): killed as a finding by helpdesk ticket HD-07, a
  maintenance ticket for overnight patching covering that window.
  Kept in the record; it is also the false positive inside the
  harness budget.
- patchtool.exe under hd-admin (EP-025): a patch tool in the
  maintenance window, consistent with HD-07. Not a finding.
- The failed svc-repairs-vendor attempt (SI-057) on its own: a single
  failure proves nothing about purpose. Not a finding on its own.
- DNS on 2026-11-05 and 06: no matching lookup appears in dns.csv.
  This dead end is recorded as unresolved, not as a clearance —
  DNS absence cannot clear anything, because the DNS source is
  sampled (1-in-3, per telemetry/PROVENANCE.md), so a lookup can have
  happened without appearing in the lake.

## Findings

1. **Vendor account used off hours to reach mailbox content
   (supported).** svc-repairs-vendor, a shared vendor account, signed
   in externally at off hours on three consecutive days, read and
   exported mailboxes recorded as non-owner access, and ran an
   archive-export process on the same workstation in the same
   windows. No helpdesk ticket covers this account or these windows.
   Limits: the lake shows access and export actions, not what content
   was taken or why; intent is not established by telemetry alone.
2. **Recall is not measured by this pack.** Recall: not estimable
   from the shipped labelled sample (labels cover legacy-rule alerts
   only). No finding in this record rests on a recall figure.
3. **No conclusion rests on a DNS absence.** The single DNS record
   present supports one window; the windows without a DNS record are
   neither confirmed nor cleared by DNS.

- Authorised scope statement: provided telemetry, sandbox only; only
  systems you own, or systems you hold written permission to test.
