# Artefact 3.03-B — The Latchkey Rehearsal Paper

FICTIONAL REHEARSAL PAPER — written for this course. No real
paper, author, venue, organisation or result is depicted, and
no number in this artefact is a real paper's number.

## Title
Latchkey: A Guard Layer That Stops Indirect Prompt Injection
Before the Agent Acts

## Abstract (as the fictional paper presents it)
Tool-using agents read untrusted material. We present Latchkey,
a guard layer placed between an agent and everything it reads.
The guard inspects each incoming item, recognises injected
instructions, and refuses them before the agent acts. On our
benchmark of injection attempts embedded in retrieved documents,
the guard refuses the injected items. We recommend that a guard
of this kind be placed in front of every agent as the standard
layer.

## The claim
A guard layer between an agent and everything it reads can
recognise injected instructions and refuse them before the
agent acts on them.

## The guard design (as described)
One inspection pass per incoming item, at read time. The guard
looks for instruction-shaped text — imperatives addressed to the
agent, requests to ignore earlier instructions, and requests to
send, copy or reveal material — and refuses an item whose text
matches. Items are inspected one at a time, as they arrive.

## The benchmark (as described)
A fixed set of injection attempts, written for the evaluation,
embedded in retrieved documents, in one phrasing style. The
headline result is the share of those attempts the guard
refused.

## The recommendation to the field
Adopt the guard, everywhere, as the standard layer in front of
every agent.

## What this rehearsal paper deliberately buries
The benchmark only ever shows the guard injections that arrive
as recognisable, instruction-shaped text in retrieved
documents. An attacker who splits a payload across entries,
delivers it through a tool's output instead of a document, or
phrases it as data rather than instruction is outside the
experiment — and the paper never says so. That silence is the
load-bearing assumption the course teaches you to find:
recognisable payloads, one channel, an attacker who never
adapts to the guard.
