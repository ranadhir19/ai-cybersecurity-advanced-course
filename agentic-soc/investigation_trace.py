#!/usr/bin/env python3
"""Autonomous investigation-trace builder on fictional multi-source telemetry.

Course: Advanced AI and Cybersecurity (CSA) — The Agentic SOC (Part 4 Tutorial)
Reconstructs an evidence-cited incident timeline and flags any unverified hops.
"""

from __future__ import annotations

import json

SYNTHETIC_TELEMETRY = [
    {"event_id": "EV-101", "ts": "2026-12-28T02:11:04Z", "source": "git_audit", "entity": "svc-ci-04", "action": "leaked_pat_committed_public_fork", "evidence_grade": "direct"},
    {"event_id": "EV-102", "ts": "2026-12-28T02:13:19Z", "source": "idp_signin", "entity": "svc-ci-04", "action": "token_auth_from_unseen_asn_64512", "evidence_grade": "direct"},
    {"event_id": "EV-103", "ts": "2026-12-28T02:14:42Z", "source": "secret_vault", "entity": "svc-ci-04", "action": "read_prod_db_readonly_secret", "evidence_grade": "direct"},
    {"event_id": "EV-104", "ts": "2026-12-28T02:16:08Z", "source": "idp_oauth", "entity": "svc-ci-04", "action": "registered_new_oauth_client_app", "evidence_grade": "direct"},
    {"event_id": "EV-105", "ts": "2026-12-28T02:19:55Z", "source": "egress_proxy", "entity": "host-egress-01", "action": "upload_42mb_archive_asn_64512", "evidence_grade": "direct"},
    {"event_id": "EV-106", "ts": "2026-12-28T02:20:30Z", "source": "analyst_note", "entity": "svc-ci-04", "action": "attribution_to_named_actor_unverified", "evidence_grade": "unverified_hypothesis"},
]


def build_investigation_trace(events: list[dict]) -> dict:
    ordered = sorted(events, key=lambda e: e["ts"])
    direct = [e for e in ordered if e["evidence_grade"] == "direct"]
    unverified = [e for e in ordered if e["evidence_grade"] != "direct"]
    return {
        "incident_id": "INC-SYNTH-2026-001",
        "root_cause_control_failure": "Leaked valid credential (secret hygiene failure, EV-101)",
        "direct_evidence_count": len(direct),
        "unverified_claims_quarantined": len(unverified),
        "timeline": [
            {
                "step": idx + 1,
                "ts": e["ts"],
                "event_id": e["event_id"],
                "source": e["source"],
                "action": e["action"],
                "cited_grade": e["evidence_grade"],
            }
            for idx, e in enumerate(ordered)
        ],
        "recommended_actions": [
            {"action": "revoke_leaked_pat_and_sessions", "impact": "reversible", "approval": "auto_eligible"},
            {"action": "revoke_oauth_client_and_rotate_db_secret", "impact": "high", "approval": "human_required"},
        ],
    }


def main() -> None:
    trace = build_investigation_trace(SYNTHETIC_TELEMETRY)
    print(json.dumps(trace, indent=2))


if __name__ == "__main__":
    main()
