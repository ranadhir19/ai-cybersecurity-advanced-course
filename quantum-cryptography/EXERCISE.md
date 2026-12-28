# Part 4 Tutorial Exercise — Crypto-Agility Inventory for AI Infrastructure

## Task
Using `sample_ai_infra_inventory.csv` and `crypto_agility_inventory.py` as your
starting point, produce a one-page crypto-agility migration plan for a fictional
AI platform (or an anonymised system you own). Your submission must contain:

1. **Asset inventory & Mosca scoring:** For at least 8 cryptographic assets
   (covering inference TLS, model-weight signing, training checkpoints, and
   long-lived archives), compute `X + Y` (data shelf life + migration lead
   time) against a stated planning horizon `Z` and assign priority tiers.
2. **PQC target architecture:** Map each asset to NIST FIPS 203 (ML-KEM),
   FIPS 204 (ML-DSA), or FIPS 205 (SLH-DSA), stating where hybrid deployment
   (e.g., X25519 + ML-KEM-768) is used during transition and why symmetric
   primitives (AES-256, SHA-256+) stay intact.
3. **Explicit QKD boundary statement:** State in one paragraph why QKD is NOT
   selected for general enterprise or internet-facing AI traffic, citing
   authentication requirements, trusted-node exposure, classical bulk
   encryption, and optical side channels (detector blinding), and naming the
   narrow niche where QKD could even be considered (NSA / UK NCSC / ANSSI
   consensus).
4. **Crypto-agility remediation:** Identify every hardcoded cryptographic
   dependency and specify the abstraction change required so future algorithm
   rotations do not require code rewrites.

## Rubric (10 marks total; pass mark 7/10, at least 1 mark in every criterion)
- **Inventory completeness & Mosca HNDL scoring (3 marks):** All asset classes
  present, shelf-life and lead-time assumptions stated and computed honestly.
- **PQC standard mapping & hybrid transition plan (3 marks):** Accurate use of
  FIPS 203/204/205, hybrid key exchange justified, symmetric primitives handled
  correctly.
- **QKD boundary & operational honesty (2 marks):** Accurate treatment of
  authentication, trusted nodes, classical bulk encryption, and side channels.
  **Honesty rule:** Recommending QKD as a drop-in replacement for enterprise TLS
  or claiming QKD eliminates authentication scores **0** on this criterion.
- **Crypto-agility remediation plan (2 marks):** Concrete, testable steps to
  eliminate hardcoded algorithm bindings and verify rotation in CI.
