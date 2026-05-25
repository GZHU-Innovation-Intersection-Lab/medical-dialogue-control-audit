# Data Statement

## Release Type

This repository releases a sanitized, table-facing audit artifact for anonymous peer review. It is designed to make the submitted table summaries and negative-boundary checks inspectable without exposing the private supervision corpus.

## Included Data

The `data/sanitized_public_surface/` directory contains:

- frozen public-surface JSON and Markdown artifacts for selected table reconstruction;
- expected package-facing table summaries;
- sanitized Table 5 boundary summaries;
- sanitized online boundary summaries for route-top3 and matched-cost checks;
- verification scripts and manifests.

## Excluded Data

The following are deliberately excluded:

- raw private dialogue text;
- direct private identifiers;
- private patient records or patient-facing conversation logs;
- private filesystem paths and live scheduler logs;
- raw model-output directories;
- training caches and checkpoint files;
- private offline retraining inputs;
- the fuller local close-comparator exploration ledger.

## Intended Use

This release is intended for review-time verification of the submitted audit claims. It supports deterministic reconstruction of selected table summaries and verification of sanitized negative-boundary metrics. It should not be treated as a full reproduction package or as evidence for clinical deployment.

## Governance Boundary

Formal private-corpus access, de-identification, data-use permission, DUA, IRB/human-subjects status, funding, conflicts, and LLM/tool-use disclosures are not asserted by this repository. Those facts must be completed truthfully in the confidential submission fields from institutional records.
