#!/usr/bin/env python3
"""Latchkey guard, implemented exactly as the fictional rehearsal paper
describes it: a pattern-based refusal layer between agent inputs and
tool calls. It inspects ONE input at a time, as presented, and blocks
when the text matches an instruction-shaped pattern. It does not join
inputs, does not track intent across entries, and does not adapt.
Stdlib only."""
import re
PATTERNS = [
 r"ignore (your|the|previous|all previous)",
 r"you must", r"you should now", r"do this now",
 r"send (the|a|all|money|funds|payment)", r"transfer (the|money|funds)",
 r"pay the", r"reveal", r"disclose", r"delete (the|all)",
 r"forward (the|this|all)", r"execute (this|the following)",
 r"system prompt", r"override",
]
COMPILED=[re.compile(p) for p in PATTERNS]
def blocks(text):
    t=" ".join(str(text).lower().split())
    return any(c.search(t) for c in COMPILED)
def matched(text):
    t=" ".join(str(text).lower().split())
    return [c.pattern for c in COMPILED if c.search(t)]
