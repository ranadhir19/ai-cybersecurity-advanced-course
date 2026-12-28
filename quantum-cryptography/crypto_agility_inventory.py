#!/usr/bin/env python3
"""Crypto-agility inventory scorer for AI infrastructure (Part 4 Tutorial).

Course: Advanced AI and Cybersecurity (CSA) — Quantum-Era Cryptography
Evaluates Harvest-Now-Decrypt-Later (HNDL) exposure using Mosca's inequality
(X + Y vs Z) and maps each asset to NIST FIPS 203/204/205 migration targets.
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

DEFAULT_HORIZON_YEARS = 10  # Conservative planning horizon Z for CRQC risk

TARGET_MAP = {
    "kex": "Hybrid X25519 + ML-KEM-768 (NIST FIPS 203)",
    "sig_online": "ML-DSA-65 (NIST FIPS 204) with hybrid transition",
    "sig_archive": "ML-DSA-65 (FIPS 204) or SLH-DSA (FIPS 205) for long-lived roots/weights",
}


def classify_target(current: str, shelf_life: int) -> str:
    c = current.lower()
    if "pss" in c or (c.startswith("ecdsa") and "x25519" not in c):
        return TARGET_MAP["sig_archive"] if shelf_life >= 10 else TARGET_MAP["sig_online"]
    if "oaep" in c or "x25519" in c or "ecdhe" in c or "rsa" in c:
        if "ecdsa" in c or "rsa-2048" in c and "+" in c:
            return f"{TARGET_MAP['kex']} + {TARGET_MAP['sig_online']}"
        return TARGET_MAP["kex"]
    return "Verify symmetric key size (AES-256 / SHA-256+) — no QKD required"


def score_inventory(csv_path: Path, horizon_years: int = DEFAULT_HORIZON_YEARS) -> list[dict]:
    rows: list[dict] = []
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        for raw in csv.DictReader(f):
            shelf = int(raw["data_shelf_life_years"])
            lead = int(raw["migration_lead_years"])
            mosca_sum = shelf + lead
            hndl_gap = mosca_sum - horizon_years
            hardcoded = raw["agility_mode"].startswith("hardcoded")
            internet = raw["internet_facing"].lower() == "yes"

            # Priority tier: P0 if HNDL exposure already exceeds horizon, P1 if close/hardcoded, P2 otherwise
            if hndl_gap >= 2 or (hndl_gap >= 0 and (internet or hardcoded)):
                tier = "P0-IMMEDIATE"
            elif hndl_gap >= -2 or hardcoded:
                tier = "P1-NEXT-WAVE"
            else:
                tier = "P2-STANDARD"

            rows.append(
                {
                    "asset_id": raw["asset_id"],
                    "asset_name": raw["asset_name"],
                    "mosca_x_plus_y": mosca_sum,
                    "horizon_z": horizon_years,
                    "hndl_margin": hndl_gap,
                    "agility_mode": raw["agility_mode"],
                    "internet_facing": internet,
                    "priority": tier,
                    "pqc_target": classify_target(raw["current_kex_or_sig"], shelf),
                    "qkd_recommended": False,
                }
            )

    order = {"P0-IMMEDIATE": 0, "P1-NEXT-WAVE": 1, "P2-STANDARD": 2}
    rows.sort(key=lambda r: (order[r["priority"]], -r["hndl_margin"], r["asset_id"]))
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description="Score AI-infrastructure crypto-agility inventory")
    parser.add_argument(
        "--csv",
        type=Path,
        default=Path(__file__).parent / "sample_ai_infra_inventory.csv",
    )
    parser.add_argument("--horizon", type=int, default=DEFAULT_HORIZON_YEARS)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    scored = score_inventory(args.csv, horizon_years=args.horizon)
    if args.json:
        print(json.dumps(scored, indent=2))
        return

    print(f"Crypto-Agility Inventory Prioritisation (Mosca horizon Z = {args.horizon} years)")
    print("-" * 102)
    print(f"{'ID':<6} | {'Priority':<12} | {'X+Y':>3} | {'Margin':>6} | {'Agility':<19} | {'Target'}")
    print("-" * 102)
    for r in scored:
        print(
            f"{r['asset_id']:<6} | {r['priority']:<12} | {r['mosca_x_plus_y']:>3d} | "
            f"{r['hndl_margin']:+6d} | {r['agility_mode']:<19} | {r['pqc_target']}"
        )
    print("-" * 102)
    print("QKD selected for 0/8 general enterprise AI-infrastructure assets (PQC first; QKD niche only).")


if __name__ == "__main__":
    main()
