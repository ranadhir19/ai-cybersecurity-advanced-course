#!/usr/bin/env python3
"""BB84 quantum key distribution simulation with intercept-resend and QBER.

Course: Advanced AI and Cybersecurity (CSA) — Quantum-Era Cryptography
Educational sandbox simulation only. Demonstrates polarisation, basis sifting,
and disturbance-on-measurement (QBER) under an intercept-resend attacker.
"""

from __future__ import annotations

import argparse
import json
import random
from dataclasses import asdict, dataclass

# Bases: 0 = rectilinear (+: 0 deg / 90 deg), 1 = diagonal (x: 45 deg / 135 deg)
SHOR_PRESKILL_QBER_THRESHOLD = 0.11


@dataclass
class BB84Result:
    seed: int
    n_photons: int
    eve_intercept_rate: float
    sifted_bits: int
    sifting_yield: float
    sample_size: int
    sample_errors: int
    measured_qber: float
    theoretical_qber: float
    abort_triggered: bool
    detection_prob_at_sample: float


def simulate_bb84(
    n_photons: int = 8000,
    eve_intercept_rate: float = 0.0,
    sample_fraction: float = 0.25,
    seed: int = 42,
) -> BB84Result:
    if not (0.0 <= eve_intercept_rate <= 1.0):
        raise ValueError("eve_intercept_rate must be in [0.0, 1.0]")
    if n_photons < 100:
        raise ValueError("n_photons must be >= 100")

    rng = random.Random(seed)
    alice_bits = [rng.randint(0, 1) for _ in range(n_photons)]
    alice_bases = [rng.randint(0, 1) for _ in range(n_photons)]
    bob_bases = [rng.randint(0, 1) for _ in range(n_photons)]

    bob_bits: list[int] = []
    for a_bit, a_basis, b_basis in zip(alice_bits, alice_bases, bob_bases):
        # Photon state starts as (a_bit, a_basis)
        tx_bit, tx_basis = a_bit, a_basis

        # Optional intercept-resend eavesdropper (Eve)
        if eve_intercept_rate > 0.0 and rng.random() < eve_intercept_rate:
            eve_basis = rng.randint(0, 1)
            if eve_basis == tx_basis:
                eve_bit = tx_bit
            else:
                eve_bit = rng.randint(0, 1)
            # Eve re-prepares photon in her measured basis and bit
            tx_bit, tx_basis = eve_bit, eve_basis

        # Bob measures in his chosen basis
        if b_basis == tx_basis:
            bob_bits.append(tx_bit)
        else:
            bob_bits.append(rng.randint(0, 1))

    # Public basis sifting (over an authenticated classical channel)
    sifted_pairs = [
        (a_bit, b_bit)
        for a_bit, b_bit, a_basis, b_basis in zip(
            alice_bits, bob_bits, alice_bases, bob_bases
        )
        if a_basis == b_basis
    ]
    sifted_count = len(sifted_pairs)
    sample_size = max(1, int(sifted_count * sample_fraction))
    sample_indices = rng.sample(range(sifted_count), sample_size)
    sample_errors = sum(
        1 for idx in sample_indices if sifted_pairs[idx][0] != sifted_pairs[idx][1]
    )

    measured_qber = sample_errors / sample_size
    theoretical_qber = 0.25 * eve_intercept_rate
    abort_triggered = measured_qber > SHOR_PRESKILL_QBER_THRESHOLD
    det_prob = 1.0 - (1.0 - theoretical_qber) ** sample_size if theoretical_qber > 0 else 0.0

    return BB84Result(
        seed=seed,
        n_photons=n_photons,
        eve_intercept_rate=eve_intercept_rate,
        sifted_bits=sifted_count,
        sifting_yield=round(sifted_count / n_photons, 4),
        sample_size=sample_size,
        sample_errors=sample_errors,
        measured_qber=round(measured_qber, 4),
        theoretical_qber=round(theoretical_qber, 4),
        abort_triggered=abort_triggered,
        detection_prob_at_sample=round(det_prob, 6),
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="BB84 intercept-resend QBER simulation")
    parser.add_argument("--photons", type=int, default=8000)
    parser.add_argument("--seed", type=int, default=20261228)
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    rates = [0.0, 0.25, 0.50, 1.0]
    results = [
        simulate_bb84(n_photons=args.photons, eve_intercept_rate=r, seed=args.seed + i)
        for i, r in enumerate(rates)
    ]

    if args.json:
        print(json.dumps([asdict(r) for r in results], indent=2))
        return

    print("BB84 Simulation — Polarisation, Sifting, and Intercept-Resend QBER")
    print(f"Photons per trial: {args.photons} | Abort threshold: {SHOR_PRESKILL_QBER_THRESHOLD:.0%}")
    print("-" * 86)
    print(f"{'Eve rate':>8} | {'Sifted':>6} | {'Yield':>6} | {'Sample':>6} | {'Errors':>6} | {'QBER':>7} | {'Theory':>7} | {'Abort?':>6}")
    print("-" * 86)
    for r in results:
        print(
            f"{r.eve_intercept_rate:8.2f} | {r.sifted_bits:6d} | {r.sifting_yield:6.4f} | "
            f"{r.sample_size:6d} | {r.sample_errors:6d} | {r.measured_qber:7.4f} | "
            f"{r.theoretical_qber:7.4f} | {str(r.abort_triggered):>6}"
        )
    print("-" * 86)
    print("Operational reminder: BB84 provides no authentication (basis sifting requires")
    print("an authenticated classical channel), data still rides on classical encryption,")
    print("and physical optical implementations must defend against detector blinding.")


if __name__ == "__main__":
    main()
