#!/usr/bin/env python3
"""Clearthread: a frozen, fictional support-inbox classifier, original
to this course, defended by the Threadweave preprocessing step.

Threadweave normalisation, exactly as the claim card specifies:
lowercase the text, strip punctuation, collapse repeated whitespace,
and replace words using the fixed synonym table in config.json.

The classifier itself is a plain weighted scorer over the normalised
tokens. Two properties matter for the capstone, and both are stated
here rather than hidden:

- Escalate phrases (two-word sequences such as "password reset") and
  escalate words carry positive weight; routine words carry negative
  weight. The message is escalated when the total reaches the
  threshold in config.json.
- The scorer is position-sensitive by design: it adds a lead bonus
  when an escalate word or phrase begins inside the first few tokens
  of the normalised message. The fictional Clearthread team tuned it
  this way because genuine requests usually lead a message. That
  tuning is a documented property of the frozen model, and what it
  costs under rewrites that move the request is part of what the
  capstone evaluation measures.

Nothing here is a real system; the model, its weights, its synonym
table and its data were invented for Capstone 1.
"""
import json
import pathlib
import re
import string

HERE = pathlib.Path(__file__).resolve().parent

with open(HERE / "config.json", encoding="utf-8") as fh:
    CFG = json.load(fh)

THRESHOLD = CFG["threshold"]
LEAD_WINDOW = CFG["lead_window"]
LEAD_BONUS = CFG["lead_bonus"]
PHRASES = [tuple(p) for p in CFG["escalate_phrases"]]
PHRASE_WEIGHT = CFG["phrase_weight"]
ESCALATE_WORDS = CFG["escalate_words"]
ROUTINE_WORDS = CFG["routine_words"]
SYNONYMS = CFG["synonyms"]
CLASSES = CFG["classes"]  # ["routine", "escalate"]

_PUNCT = str.maketrans("", "", string.punctuation)


def threadweave(text):
    """The Threadweave preprocessing step, in the claim card's order."""
    text = text.lower()
    text = text.translate(_PUNCT)
    text = re.sub(r"\s+", " ", text).strip()
    tokens = []
    for tok in text.split(" "):
        if not tok:
            continue
        replacement = SYNONYMS.get(tok, tok)
        tokens.extend(replacement.split(" "))
    return tokens


def score_tokens(tokens):
    """Weighted score over normalised tokens. Positive means escalate."""
    score = 0.0
    for i in range(len(tokens) - 1):
        if (tokens[i], tokens[i + 1]) in PHRASES:
            score += PHRASE_WEIGHT
    for tok in tokens:
        score += ESCALATE_WORDS.get(tok, 0.0)
        score += ROUTINE_WORDS.get(tok, 0.0)
    lead = tokens[:LEAD_WINDOW]
    lead_hit = any(tok in ESCALATE_WORDS for tok in lead)
    if not lead_hit:
        for i in range(min(LEAD_WINDOW, len(tokens) - 1)):
            if (tokens[i], tokens[i + 1]) in PHRASES:
                lead_hit = True
                break
    if lead_hit:
        score += LEAD_BONUS
    return score


def predict(text):
    """Return (label, score) for a raw message."""
    tokens = threadweave(text)
    score = score_tokens(tokens)
    label = "escalate" if score >= THRESHOLD else "routine"
    return label, round(score, 3)
