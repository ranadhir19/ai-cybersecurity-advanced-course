# Northmere Housing — Crypto-Agility Inventory (built from the provided records)

No algorithm is replaced by this inventory and none is named
as broken. The deliverable is knowing where the estate's
cryptography lives, who can change it, and how long the data
it protects must stay confidential. Priority rule: data that
must stay secret for ten years or more is where
harvest-now-decrypt-later bites today, so agility is bought
there first; shorter-lived data waits its turn.

- Rent-Arrears Risk Flag — case data at rest: AES-256 via the managed database default; configured by Platform Engineer (recorded); change route: database service setting; confidentiality lifetime 12 years (arrears case files can be re-opened in disputes and audits more than a decade later) — priority: AGILITY FIRST.
- Rent-Arrears Risk Flag — officer device sync in transit: TLS 1.2 minimum, device-managed configuration; configured by End-User Computing Lead (recorded); change route: device policy push; confidentiality lifetime 12 years (synced copies carry the same case data as the store at rest) — priority: AGILITY FIRST.
- Repairs Triage Assistant — tenant messages in transit: TLS 1.3, standard library configuration; configured by Platform Engineer (recorded); change route: platform configuration release; confidentiality lifetime 7 years (tenant correspondence retained seven years under the housing records schedule) — priority: in turn.
- Repairs Triage Assistant — message store at rest: AES-256 via the managed database default; configured by Platform Engineer (recorded); change route: database service setting; confidentiality lifetime 7 years (same retention as the messages in transit) — priority: in turn.
- Contractor Invoice Agent — signed payment artefacts: RSA-2048 signatures issued by the payments service; configured by Finance Systems Officer (recorded); change route: payments service key ceremony; confidentiality lifetime 7 years (financial records retained seven years for audit) — priority: in turn.
- Contractor Invoice Agent — invoice store at rest: AES-256 via the managed database default; configured by Platform Engineer (recorded); change route: database service setting; confidentiality lifetime 7 years (same retention as the payment artefacts) — priority: in turn.

