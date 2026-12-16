# Harbourlight — model card

- **What it is:** a fictional document-check model invented for
  CSA 1.04. It decides "genuine" or "forged" from six numeric features
  extracted from a document image. No real document, person or system
  is involved.
- **Form:** one linear score over the six features, threshold at zero.
  Weights are teaching choices, frozen at version 1.0.
- **The defence under reading:** training mixed clean copies with
  copies compressed by Family A (rounding to a 0.5 grid). The defended
  prediction rounds every input to that grid before scoring.
- **The comparison:** a second model with its own weights, trained
  the ordinary way on clean copies only — sharper on clean data,
  never exposed to compression in training.
- **Known limits, stated up front:** the defence was only ever trained
  and tested against Family A. What any other compression does to it
  is not a property this card claims; Part 3 measures it.
