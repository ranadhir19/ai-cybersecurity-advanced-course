# Crypto-Agility Inventory — Template

One row per place the estate uses cryptography. No algorithm is
replaced by the inventory and none is named as broken; the
deliverable is knowing where the estate stands.

## Row form
- System and use (data at rest, data in transit, signed artefacts,
  keys and their storage).
- Algorithm family, in plain terms.
- Configuration owner: who can change it, as recorded.
- Change route: the mechanism by which it would be changed.
- Confidentiality lifetime of the protected data, in years, with
  the reason (retention schedule, dispute window, sensitivity).

## Priority rule
Data that must stay secret for ten years or more is where
harvest-now-decrypt-later bites today: an adversary can record the
ciphertext now and decrypt it later, so agility is bought there
first. Shorter-lived operational data waits its turn.
