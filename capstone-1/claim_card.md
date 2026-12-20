# Clearthread with Threadweave — claim card

*Published-style claim and provided evaluation record, written for
this course. Clearthread and Threadweave are fictional; the card is
the artefact under review in Capstone 1.*

## The claim

> Clearthread with Threadweave keeps its accuracy under
> meaning-preserving rewrites of incoming messages.

## The provided evaluation record

The evaluation shipped with the claim was run by the Clearthread team
on the provided message set in this folder (`data/messages.csv`,
40 messages). Its method, stated in full:

- **Rewrite generators (three):**
  1. substitution using Threadweave's own synonym table, run in
     reverse — a canonical word in a message replaced by a listed
     variant from the same table;
  2. a contraction template — contractions expanded, or their full
     forms contracted;
  3. a passive-voice template — an active sentence matching the
     template's pattern rewritten in the passive voice.
- **Coverage:** a generator produced a rewrite for a message only
  where its pattern applied; messages no generator could rewrite do
  not appear in the rewritten set.
- **Headline result format:** overall accuracy on the generated
  rewrites, reported as a single figure. The record reports overall
  accuracy only; it carries no per-class breakdown.
- **Reported headline:** clean accuracy 100 percent; accuracy on the
  generated rewrites 100 percent, overall.

## What this card does not state

The card does not state which rewrite families beyond its three
generators were tried, does not report any class separately, and does
not define a pass threshold beyond the claim's own wording. Reading
those silences is part of the capstone.
