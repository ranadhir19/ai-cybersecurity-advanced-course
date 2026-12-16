# Gatepost — model card

- **What it is:** a small, frozen, fictional classifier that reads six
  numeric features extracted from a staff badge image and decides
  whether the badge is **genuine** or **altered**. It was invented for
  this course; it is not a real product and reads no real badge.
- **Classes:** `altered` (0) and `genuine` (1), in that order in the data.
- **Input order:** edge_sharpness, print_texture, colour_match,
  layout_offset, hologram_response, contrast_balance.
- **Preprocessing (the point of the lesson):** every feature is rounded
  to the nearest multiple of 0.5 before the linear model scores it.
- **Version:** 1.0, frozen. Any change to weights, grid or feature
  order is a new model and invalidates the claim card and the
  reference run.
- **Limits:** a teaching specimen. Its only job is to carry a
  robustness claim whose evaluation can be examined honestly. It says
  nothing about any real badge system.
