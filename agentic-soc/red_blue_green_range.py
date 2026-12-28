#!/usr/bin/env python3
"""Contained synthetic Red / Blue / Green agent exercise.

Course: Advanced AI and Cybersecurity (CSA) — The Agentic SOC (Part 4 Tutorial)
NOTE: The Red / Blue / Green agent taxonomy is Microsoft terminology (Project
Perception, Jul 2026), NOT an industry standard. All nodes and actions are
100% synthetic sandbox state transitions.
"""

from __future__ import annotations

import json


def run_synthetic_range() -> dict:
    # Fictional 4-node sandbox graph
    nodes = {
        "dev-workstation": {"compromised": False, "contained": False},
        "ci-runner": {"compromised": False, "contained": False},
        "secret-vault": {"compromised": False, "contained": False},
        "prod-db": {"compromised": False, "contained": False},
    }
    log: list[dict] = []

    # Step 1: Red agent exploits leaked credential on ci-runner
    nodes["ci-runner"]["compromised"] = True
    log.append({"turn": 1, "agent": "red", "action": "use_leaked_ci_token", "target": "ci-runner", "outcome": "foothold"})

    # Step 2: Blue detector ensemble (non-LLM) fires on anomalous vault access attempt
    log.append({"turn": 2, "agent": "blue_detector_ensemble", "action": "detect_and_apply_reversible_token_throttle", "target": "ci-runner", "outcome": "throttled_reversibly"})
    nodes["ci-runner"]["contained"] = True

    # Step 3: Green agent correlates alerts, builds trace, and proposes high-impact rotation for human approval
    proposal = {
        "turn": 3,
        "agent": "green_prioritiser",
        "action": "propose_vault_secret_rotation_and_runner_rebuild",
        "target": "secret-vault",
        "requires_human_approval": True,
        "executed_autonomously": False,
        "outcome": "queued_for_human_signoff",
    }
    log.append(proposal)

    # Step 4: Red attempts lateral hop to prod-db; blocked by reversible containment
    blocked = nodes["ci-runner"]["contained"]
    log.append({"turn": 4, "agent": "red", "action": "attempt_lateral_hop", "target": "prod-db", "outcome": "blocked_by_containment" if blocked else "compromised"})

    return {
        "taxonomy_note": "Red/Blue/Green is Microsoft Project Perception terminology (Jul 2026), not an industry standard.",
        "nodes": nodes,
        "high_impact_executed_without_human": any(
            e.get("requires_human_approval") and e.get("executed_autonomously") for e in log
        ),
        "prod_db_protected": not nodes["prod-db"]["compromised"],
        "turns": log,
    }


def main() -> None:
    print(json.dumps(run_synthetic_range(), indent=2))


if __name__ == "__main__":
    main()
