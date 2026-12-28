#!/usr/bin/env python3
"""Validation suite for CSA Quantum-Era Cryptography companion repo."""

from __future__ import annotations

import pathlib
import py_compile
import re
import sys

from bb84_sim import simulate_bb84
from crypto_agility_inventory import score_inventory
from mlkem_hybrid_demo import (
    FIPS203_MLKEM768_CT_BYTES,
    FIPS203_MLKEM768_EK_BYTES,
    run_benchmark,
)

ROOT = pathlib.Path(__file__).parent
FORBIDDEN = [
    (r"\bquantelix\b", "quantelix"),
    (r"\bfis\s+global\b|\bfisglobal\b", "employer"),
    (r"[A-Za-z0-9._%+-]+@(gmail|yahoo|hotmail|outlook|fisglobal)\.com", "personal_email"),
]


def main() -> int:
    # 1. Compile all Python files
    for py_file in sorted(ROOT.glob("*.py")):
        py_compile.compile(str(py_file), doraise=True)

    # 2. Verify BB84 invariants
    clean = simulate_bb84(n_photons=8000, eve_intercept_rate=0.0, seed=20261228)
    assert clean.measured_qber == 0.0, f"Clean BB84 QBER expected 0.0, got {clean.measured_qber}"
    assert not clean.abort_triggered, "Clean BB84 should not abort"

    attack = simulate_bb84(n_photons=8000, eve_intercept_rate=1.0, seed=20261231)
    assert 0.21 <= attack.measured_qber <= 0.29, f"Full intercept-resend QBER out of range: {attack.measured_qber}"
    assert attack.abort_triggered, "Full intercept-resend must trigger abort"

    # 3. Verify ML-KEM-768 hybrid invariants
    bench = run_benchmark(trials=20, base_seed=2026)
    assert bench.classical_agreements == 20
    assert bench.hybrid_agreements == 20
    assert bench.tamper_rejections == 20
    assert bench.hybrid_client_wire_bytes == 32 + FIPS203_MLKEM768_EK_BYTES
    assert bench.hybrid_server_wire_bytes == 32 + FIPS203_MLKEM768_CT_BYTES

    # 4. Verify crypto-agility inventory scorer
    scored = score_inventory(ROOT / "sample_ai_infra_inventory.csv", horizon_years=10)
    assert len(scored) == 8
    assert scored[0]["priority"] == "P0-IMMEDIATE"
    assert all(r["qkd_recommended"] is False for r in scored)

    # 5. Hygiene scan
    for p in sorted(ROOT.glob("*")):
        if p.is_file() and p.name != "validate.py":
            text = p.read_text(encoding="utf-8")
            for pat, label in FORBIDDEN:
                assert not re.search(pat, text, re.IGNORECASE), f"Hygiene violation ({label}) in {p.name}"

    print("CSA Quantum-Era Cryptography validate.py: PASS")
    print(f"  BB84 clean QBER={clean.measured_qber:.4f} | full intercept-resend QBER={attack.measured_qber:.4f} (abort={attack.abort_triggered})")
    print(f"  Hybrid X25519+ML-KEM-768: {bench.hybrid_agreements}/{bench.trials} agree, {bench.tamper_rejections}/{bench.trials} tamper-rejected, wire={bench.hybrid_client_wire_bytes}/{bench.hybrid_server_wire_bytes} B ({bench.wire_overhead_factor}x)")
    print(f"  Crypto-agility inventory: {len(scored)} assets scored, P0={sum(1 for r in scored if r['priority']=='P0-IMMEDIATE')}, QKD recommended=0/{len(scored)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
