# Data provenance — Capstone 1 provided message set

- **Origin:** fully synthetic. Every message in `messages.csv` was
  written for this course as a fictional support-inbox text and is
  listed verbatim in `generate_data.py`. No real message, person or
  organisation contributed data, and no message depicts a real event.
- **Generator and seed:** `generate_data.py` writes the 40 listed
  messages to `messages.csv` in a fixed shuffled order, seed
  20261220. Running it reproduces `messages.csv` byte for byte.
- **Class balance:** 24 routine, 16 escalate, 40 messages total. The
  escalate class is the minority, as it is in a real support inbox;
  that imbalance is exactly why the capstone reports results per
  class before any headline.
- **Labels:** the `true_class` column is the course's own label for
  each fictional message, assigned when the message was written.
- **Scope:** this set exists only inside the course sandbox, for the
  Capstone 1 evaluation. Only test systems you own, or systems you
  hold written permission to test.
