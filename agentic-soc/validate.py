#!/usr/bin/env python3
"""Validation suite for CSA The Agentic SOC companion repo."""

from __future__ import annotations

import pathlib
import py_compile
import re
import sys

from investigation_trace import SYNTHETIC_TELEMETRY, build_investigation_trace
from red_blue_green_range import run_synthetic_range
from triage_agent import evaluate_triage, generate_synthetic_alerts

ROOT = pathlib.Path(__file__).parent
FORBIDDEN = [
    (r"\bquantelix\b", "quantelix"),
    (r"\bfis\s+global\b|\bfisglobal\b", "employer"),
    (r"[A-Za-z0-9._%+-]+@(gmail|yahoo|hotmail|outlook|fisglobal)\.com", "personal_email"),
]


def main() -> int:
    for py_file in sorted(ROOT.glob("*.py")):
        py_compile.compile(str(py_file), doraise=True)

    alerts = generate_synthetic_alerts()
    assert len(alerts) == 40
    naive = evaluate_triage(alerts, "single_alert_naive")
    corr = evaluate_triage(alerts, "correlated_incident")

    # Naive single-alert triage must miss a substantial share (>= 40%) of attack alerts
    assert naive.attack_miss_rate >= 0.40, f"Expected naive miss rate >= 0.40, got {naive.attack_miss_rate}"
    # Correlated incident triage must outperform naive on recall and F1 while keeping HITL gates
    assert corr.recall > naive.recall and corr.f1 > naive.f1
    assert corr.human_approval_queued > 0, "High-impact actions must queue for human approval"

    trace = build_investigation_trace(SYNTHETIC_TELEMETRY)
    assert trace["direct_evidence_count"] == 5
    assert trace["unverified_claims_quarantined"] == 1

    rng = run_synthetic_range()
    assert rng["prod_db_protected"] is True
    assert rng["high_impact_executed_without_human"] is False

    for p in sorted(ROOT.glob("*")):
        if p.is_file() and p.name != "validate.py":
            text = p.read_text(encoding="utf-8")
            for pat, label in FORBIDDEN:
                assert not re.search(pat, text, re.IGNORECASE), f"Hygiene violation ({label}) in {p.name}"

    print("CSA The Agentic SOC validate.py: PASS")
    print(f"  Naive single-alert triage:      prec={naive.precision:.4f} rec={naive.recall:.4f} f1={naive.f1:.4f} miss={naive.attack_miss_rate*100:.1f}%")
    print(f"  Correlated incident triage:     prec={corr.precision:.4f} rec={corr.recall:.4f} f1={corr.f1:.4f} miss={corr.attack_miss_rate*100:.1f}% HITL={corr.human_approval_queued}")
    print(f"  Investigation trace:            {trace['direct_evidence_count']} direct hops, {trace['unverified_claims_quarantined']} unverified quarantined")
    print(f"  Red/Blue/Green synthetic range: prod_db_protected={rng['prod_db_protected']}, unapproved_high_impact={rng['high_impact_executed_without_human']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
