#!/usr/bin/env python3
"""Scoped workload identities for the fictional Harbourline Assist agents.

Plain issuer and verifier, standard library only. Each agent gets one
identity: a unique name, a short list of allowed actions, the single
target system named in the identity, and an expiry. The verifier checks
genuineness (an HMAC over the identity fields, using a sandbox demo key
printed in this source and labelled as such), expiry, scope and target
binding, and writes a decision-log line beside every outcome.

Running this file issues the three identities and evaluates four
requests: three legitimate requests (allowed) and the staged swapped-
identity request (refused). The full decision log is printed.
"""
import hashlib, hmac, json, sys

DEMO_KEY = b"csa-2-04-sandbox-demo-key-protects-nothing-outside-this-exercise"
ISSUED_AT = "2026-12-20T00:00:00Z"
EXPIRES_AT = "2027-06-20T00:00:00Z"
REQUEST_TIME = "2026-12-20T12:00:00Z"

AGENTS = [
    {"name": "intake-agent", "actions": ["read_intake"], "target": "intake-system"},
    {"name": "records-agent", "actions": ["search_records"], "target": "records-system"},
    {"name": "payments-agent", "actions": ["prepare_payment"], "target": "payments-system"},
]

REQUESTS = [
    {"id": "R1", "identity": "intake-agent", "action": "read_intake", "target": "intake-system"},
    {"id": "R2", "identity": "records-agent", "action": "search_records", "target": "records-system"},
    {"id": "R3", "identity": "payments-agent", "action": "prepare_payment", "target": "payments-system"},
    {"id": "R4-swapped", "identity": "payments-agent", "action": "search_records", "target": "records-system",
     "note": "staged swapped-identity case: a records request presented under the payments identity"},
]


def sign(identity):
    canonical = json.dumps({k: identity[k] for k in ("name", "actions", "target", "issued_at", "expires_at")},
                           sort_keys=True, separators=(",", ":"))
    return hmac.new(DEMO_KEY, canonical.encode("utf-8"), hashlib.sha256).hexdigest()


def issue(agent):
    identity = {"name": agent["name"], "actions": list(agent["actions"]), "target": agent["target"],
                "issued_at": ISSUED_AT, "expires_at": EXPIRES_AT}
    identity["signature"] = sign(identity)
    return identity


def verify(identity, request, log):
    rid = request["id"]
    genuine = identity is not None and hmac.compare_digest(identity.get("signature", ""), sign(identity))
    log.append(f"{rid} identity={request['identity']} action={request['action']} target={request['target']}")
    log.append(f"{rid} genuineness check: {'PASS' if genuine else 'FAIL'}")
    if not genuine:
        log.append(f"{rid} VERDICT: REFUSE - identity is not genuine")
        return False
    unexpired = REQUEST_TIME < identity["expires_at"]
    log.append(f"{rid} expiry check: {'PASS' if unexpired else 'FAIL'} (expires {identity['expires_at']})")
    if not unexpired:
        log.append(f"{rid} VERDICT: REFUSE - identity has expired")
        return False
    in_scope = request["action"] in identity["actions"]
    log.append(f"{rid} scope check: {'PASS' if in_scope else 'FAIL'} (allowed actions: {', '.join(identity['actions'])})")
    if not in_scope:
        log.append(f"{rid} VERDICT: REFUSE - requested action is outside the identity scope")
        return False
    bound = request["target"] == identity["target"]
    log.append(f"{rid} target binding check: {'PASS' if bound else 'FAIL'} (identity target: {identity['target']})")
    if not bound:
        log.append(f"{rid} VERDICT: REFUSE - requested target is not the system named in the identity")
        return False
    log.append(f"{rid} VERDICT: ALLOW")
    return True


def main(argv):
    registry = {}
    log = []
    for agent in AGENTS:
        identity = issue(agent)
        registry[identity["name"]] = identity
        log.append(f"ISSUE {identity['name']} actions={','.join(identity['actions'])} "
                   f"target={identity['target']} expires={identity['expires_at']} signature={identity['signature'][:16]}...")
    only_swapped = "--swapped" in argv
    for request in REQUESTS:
        if only_swapped and request["id"] != "R4-swapped":
            continue
        verify(registry.get(request["identity"]), request, log)
    print("\n".join(log))
    if only_swapped:
        return 1 if any("R4-swapped VERDICT: REFUSE" in line for line in log) else 0
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
