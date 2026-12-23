# Artefact 2.03-D — The Larkspur Pipeline (Paper Specimen)

Larkspur is a fictional demand-forecasting pipeline for a
fictional homeware retailer, invented for this course. No real
firm, pipeline, retailer or key is depicted. It is a paper
specimen, provided for threat-modelling work in the sandbox
only. Only test systems you own, or systems you hold written permission to test.

## The pipeline as it stands

- Training data: sales and returns history, held in a cloud
  store that the whole analytics team can read. No per-dataset
  scoping, no egress watching; a bulk read by any team member
  looks exactly like ordinary analysis work.
- Trained weights: the forecasting model is published to a
  model registry with broad download rights across the firm.
  Downloads are not audited; copying the weights would leave
  no record anyone reviews.
- Access keys: the pipeline calls a commercial model for
  feature enrichment, using long-lived keys held as secrets
  in the build system. The keys never rotate on a schedule,
  are not scoped to one service, and usage is visible only in
  billing, which is reviewed monthly in arrears.
- Coding assistant: configured with wide repository access,
  including folders outside the forecasting project, as a
  convenience for cross-project questions.
- Billing rhythm: one monthly invoice, read after the fact;
  no alarm fires on unusual usage inside the month.

## Why the weaknesses are spread

Each weakness sits on a different asset. The data weakness is
a read-permission weakness. The weights weakness is a registry
and auditing weakness. The keys weakness is a credential
lifetime and billing-latency weakness. A threat model that
proposes one control for all three has understood none of
them: the matched controls, the telemetry and the residual
paths differ per asset, and the exercise marks them per asset.

## What a complete answer must name, per asset

- Who could take the asset as the pipeline stands.
- The control matched to that asset.
- The telemetry that would betray the taking.
- The residual path that still succeeds after the control.
