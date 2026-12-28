#!/usr/bin/env python3
"""Synthetic alert-stream triage agent with precision/recall scoring & HITL gates.

Course: Advanced AI and Cybersecurity (CSA) — The Agentic SOC
All alerts and entities are 100% fictional sandbox data.

Compares:
  1. Single-alert generic triage (inspects each alert in isolation — illustrates
     why naive/generic triage misses correlated low-and-slow attacks).
  2. Context-correlated incident triage (correlates alerts into host/identity
     incidents, applies reversible enrichment autonomously, and routes
     high-impact actions to a mandatory human-approval queue).
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from dataclasses import asdict, dataclass

HIGH_IMPACT_ACTIONS = {"disable_admin_account", "revoke_federation_token", "isolate_prod_db"}


def generate_synthetic_alerts() -> list[dict]:
    """Deterministic fictional alert stream (40 alerts: 16 true attack, 24 benign)."""
    alerts: list[dict] = []
    # 1. Subtle multi-stage credential-to-exfil incident (6 true alerts, low individual severity)
    inc1 = [
        ("ALT-001", "svc-ci-04", "host-build-02", "vault_read_unusual_hour", 35, True, "disable_admin_account"),
        ("ALT-002", "svc-ci-04", "host-build-02", "new_oauth_app_consent", 45, True, "revoke_federation_token"),
        ("ALT-003", "svc-ci-04", "host-build-02", "bulk_repo_clone", 40, True, "reversible_session_revoke"),
        ("ALT-004", "svc-ci-04", "host-egress-01", "dns_txt_high_entropy", 50, True, "reversible_egress_throttle"),
        ("ALT-005", "svc-ci-04", "host-egress-01", "archive_staging_tmp", 38, True, "reversible_egress_throttle"),
        ("ALT-006", "svc-ci-04", "host-egress-01", "external_upload_new_asn", 55, True, "isolate_prod_db"),
    ]
    # 2. High-severity noisy brute-force + lateral movement incident (6 true alerts)
    inc2 = [
        ("ALT-007", "user-ops-11", "host-jump-01", "impossible_travel_signin", 78, True, "reversible_session_revoke"),
        ("ALT-008", "user-ops-11", "host-jump-01", "mfa_fatigue_burst", 82, True, "reversible_session_revoke"),
        ("ALT-009", "user-ops-11", "host-app-07", "kerberoasting_tgs_spike", 85, True, "disable_admin_account"),
        ("ALT-010", "user-ops-11", "host-app-07", "lsass_memory_access", 90, True, "isolate_prod_db"),
        ("ALT-011", "user-ops-11", "host-app-09", "smb_admin_share_enum", 72, True, "reversible_session_revoke"),
        ("ALT-012", "user-ops-11", "host-app-09", "scheduled_task_remote", 76, True, "reversible_session_revoke"),
    ]
    # 3. Low-and-slow agentic-probe incident (4 true alerts, modest individual score)
    inc3 = [
        ("ALT-013", "user-dev-22", "host-dev-08", "api_key_grep_workspace", 42, True, "reversible_session_revoke"),
        ("ALT-014", "user-dev-22", "host-dev-08", "cloud_metadata_probe", 48, True, "reversible_session_revoke"),
        ("ALT-015", "user-dev-22", "host-dev-08", "iam_role_enum_burst", 52, True, "revoke_federation_token"),
        ("ALT-016", "user-dev-22", "host-dev-08", "cross_account_assume_fail", 58, True, "revoke_federation_token"),
    ]
    for row in inc1 + inc2 + inc3:
        alerts.append({
            "alert_id": row[0],
            "identity": row[1],
            "host": row[2],
            "signal": row[3],
            "base_score": row[4],
            "is_attack": row[5],
            "proposed_action": row[6],
        })

    # 4. 24 benign synthetic alerts (scheduled jobs, vuln scanners, noisy singletons)
    benign_templates = [
        ("user-fin-03", "host-fin-01", "vpn_new_city_travel_approved", 62),
        ("svc-backup-01", "host-bak-02", "nightly_snapshot_high_io", 40),
        ("svc-scanner-01", "host-sec-01", "internal_port_sweep_scheduled", 68),
        ("user-eng-09", "host-dev-03", "docker_socket_local_build", 35),
        ("user-eng-14", "host-dev-04", "curl_package_registry", 25),
        ("svc-ci-01", "host-build-01", "artifact_upload_known_mirror", 30),
        ("user-hr-02", "host-hr-01", "large_csv_export_payroll", 55),
        ("user-ops-02", "host-jump-02", "ssh_key_rotation_ticketed", 45),
    ]
    for idx in range(24):
        tpl = benign_templates[idx % len(benign_templates)]
        alerts.append({
            "alert_id": f"ALT-{17 + idx:03d}",
            "identity": f"{tpl[0]}-b{idx}",  # isolated singletons, not correlated chains
            "host": f"{tpl[1]}-b{idx}",
            "signal": tpl[2],
            "base_score": tpl[3],
            "is_attack": False,
            "proposed_action": "reversible_session_revoke",
        })
    return alerts


@dataclass
class TriageMetrics:
    mode: str
    total_alerts: int
    true_positives: int
    false_positives: int
    false_negatives: int
    true_negatives: int
    precision: float
    recall: float
    f1: float
    attack_miss_rate: float
    auto_actions: int
    human_approval_queued: int


def evaluate_triage(alerts: list[dict], mode: str) -> TriageMetrics:
    by_identity: dict[str, list[dict]] = defaultdict(list)
    for a in alerts:
        by_identity[a["identity"]].append(a)

    tp = fp = fn = tn = 0
    auto_actions = 0
    human_queued = 0

    for a in alerts:
        if mode == "single_alert_naive":
            # Flags only high-severity single alerts (>= 65)
            predicted = a["base_score"] >= 65
        elif mode == "correlated_incident":
            # Correlates distinct signals on the same identity (incident graph)
            chain = by_identity[a["identity"]]
            distinct_signals = len({x["signal"] for x in chain})
            chain_score = a["base_score"] + (18 * (distinct_signals - 1))
            # Suppress known scheduled scanner singleton unless chained
            if a["signal"] == "internal_port_sweep_scheduled" and distinct_signals == 1:
                predicted = False
            else:
                predicted = chain_score >= 68
        else:
            raise ValueError(f"Unknown mode: {mode}")

        if predicted:
            if a["proposed_action"] in HIGH_IMPACT_ACTIONS:
                human_queued += 1
            else:
                auto_actions += 1

        if predicted and a["is_attack"]:
            tp += 1
        elif predicted and not a["is_attack"]:
            fp += 1
        elif not predicted and a["is_attack"]:
            fn += 1
        else:
            tn += 1

    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) else 0.0
    miss_rate = fn / (tp + fn) if (tp + fn) else 0.0

    return TriageMetrics(
        mode=mode,
        total_alerts=len(alerts),
        true_positives=tp,
        false_positives=fp,
        false_negatives=fn,
        true_negatives=tn,
        precision=round(precision, 4),
        recall=round(recall, 4),
        f1=round(f1, 4),
        attack_miss_rate=round(miss_rate, 4),
        auto_actions=auto_actions,
        human_approval_queued=human_queued,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Synthetic SOC triage agent benchmark")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    alerts = generate_synthetic_alerts()
    naive = evaluate_triage(alerts, "single_alert_naive")
    corr = evaluate_triage(alerts, "correlated_incident")

    if args.json:
        print(json.dumps([asdict(naive), asdict(corr)], indent=2))
        return

    print("Synthetic Alert-Stream Triage Benchmark (40 fictional alerts: 16 attack, 24 benign)")
    print("-" * 96)
    print(f"{'Mode':<22} | {'TP':>3} | {'FP':>3} | {'FN':>3} | {'Prec':>6} | {'Recall':>6} | {'F1':>6} | {'Miss%':>6} | {'Auto':>4} | {'HITL':>4}")
    print("-" * 96)
    for m in (naive, corr):
        print(
            f"{m.mode:<22} | {m.true_positives:3d} | {m.false_positives:3d} | {m.false_negatives:3d} | "
            f"{m.precision:6.4f} | {m.recall:6.4f} | {m.f1:6.4f} | {m.attack_miss_rate*100:5.1f}% | "
            f"{m.auto_actions:4d} | {m.human_approval_queued:4d}"
        )
    print("-" * 96)
    print("Governance invariant: all high-impact actions (disable_admin_account, revoke_federation_token,")
    print("isolate_prod_db) are routed to human approval (HITL) — never executed autonomously.")


if __name__ == "__main__":
    main()
