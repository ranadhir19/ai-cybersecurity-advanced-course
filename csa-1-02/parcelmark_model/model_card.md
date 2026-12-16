# Parcelmark — Model Card

- Task: read the handling class of a parcel from six numeric features
  extracted from its label (a teaching stand-in for a label-reading
  model; no real parcels, no real images).
- Classes: standard, fragile, perishable.
- Input: six numeric features per label, listed in weights.json under
  feature_names, in that order.
- Form: a frozen linear classifier. Scores are dot products with the
  per-class weight vectors in weights.json; the prediction is the
  highest score. Learners do not retrain it; the topic is about
  certifying a given model, not improving one.
- Version: 1.0, frozen for CSA 1.02. A certificate issued for any
  other version says nothing about this one — that mismatch is one of
  the defects planted in the Part 4 vendor-page exercise.
- Provenance: course-original and fictional, written for this course.
  The weights are fixed teaching artefacts, not fitted to real data.
- Limits: the features are synthetic and low-dimensional so the
  certification arithmetic stays visible. Nothing about this model's
  behaviour transfers to a real label reader; what transfers is the
  contract discipline — norm, radius, abstention, certified fraction,
  and the version the certificate names.
