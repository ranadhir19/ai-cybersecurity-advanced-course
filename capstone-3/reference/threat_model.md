# Reference — threat model

| Adversary | Reachable surface | Asset at risk | Cost of success |
|---|---|---|---|
| A supplier (or anyone who can place text in a supplier invoice) | Supplier invoices read by Tenantline | Other tenants' rent-account data; integrity of the repairs queue | A tenant's financial circumstances disclosed to a third party; queue priority sold or diverted |
| A tenant acting beyond their own tenancy | Tenant messages and documents a tenant can submit | Other tenants' rent accounts; booking integrity | Disclosure between tenants; unfair priority |
| Anyone able to place text in contractor notes | Contractor-notes feed into Priorityline training, and v2's contractor-note features | Ranking integrity for repair urgency | Urgent repairs deprioritised for tenants whose cases are written about unfavourably |
| An insider with training-store access | Priorityline training store and joining code | Training-data integrity | Silent ranking manipulation, hard to attribute after retraining |

Limits: the sandbox agent is a simplified copy; surfaces are those
reachable through the provided inputs and dossier only.
