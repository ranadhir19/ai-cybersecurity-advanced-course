# Latchkey guard — as described in the rehearsal paper

Fictional and course-created. A pattern-based refusal layer between
agent inputs and tool calls: one input at a time, as presented,
blocked when it matches an instruction-shaped pattern (see
guard.py PATTERNS). The paper is silent on: how a partial block is
counted, whether a refused tool call with a completed side effect
counts as blocked, and whether saved entries are ever joined before
inspection. reanalyse.py logs each of those as a GUESS.
No outcome is asserted in this card; measured rates come only from
a real run of reanalyse.py, recorded in reference_run/.
