# Replication report — CSA 1.04 Part 3 (reference, production run)

- **Headline recomputed:** defended accuracy under Family A
  (rounding to the 0.5 grid) is 34 of 40, 85.0 percent. The
  undefended comparison model also scored 34 of 40 under the same
  compression — under the paper's own family, at this scale, the
  defence shows no measurable advantage over the comparison.
- **Divergence:** recomputed 85.0 percent minus the rehearsal
  paper's stated 90.0 percent is minus 5.0 points (two inputs of
  40). A divergence of this size shows the stated number does not
  reproduce exactly on the provided artefacts; it does not, by
  itself, show anything about intent — the first place to look is
  the settings the paper never wrote down.
- **First silent setting guessed:** the rounding tie rule (GUESS 1
  in the decision log). The paper never states it; the script uses
  the language default, ties to even, on both sides so the guess
  cannot favour either model.
- **Closing experiment, one sentence:** when the attacker may
  present the clean input, a coarser rounding grid, or a halfway
  blur toward the class midpoint, defended accuracy falls to 22 of
  40 (55.0 percent) — the claim survives only inside the compression
  family it trained on, which is the load-bearing assumption Part 2
  circled.
