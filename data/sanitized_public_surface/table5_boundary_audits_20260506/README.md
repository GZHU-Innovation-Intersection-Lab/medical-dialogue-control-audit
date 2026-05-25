# Table 5 Boundary Audit Package

This public-facing package summarizes the decision-driving negative boundary audits behind Table 5. It is a compact, sanitized companion to the paper-facing table rather than a public offline retraining path or the broader local close-comparator exploration ledger.

## Included Summaries

- `lexical_prior_composite_boundary_20260501.public.md/json`
  - closest original-protocol action-matched lexical/prior falsification comparator
  - lexical ask/stop plus prior-only metadata route beats the learned controller on all four offline columns
- `route_slice_boundary_20260506.public.md/json`
  - reported route-quality and consultation-type route boundary
  - prior-only routing has higher observed AUC and top-3 point estimates than learned routing overall and in every reported route-quality and consultation-type slice
- `overlap_clean_boundary_20260506.public.md/json`
  - exact-overlap sensitivity and clean-train retraining boundary
  - no-overlap target slice remains negative; fixed full-policy clean retraining is descriptive sensitivity with no paired comparator CI

## Claim Boundary

These summaries support a negative protocol-boundary interpretation only. They do not support route utility, mechanism validation, accuracy superiority, leakage-free evaluation, public replication, public offline retraining, or clinical utility.

## Comparator Construction Boundary

The lexical/prior composite is an audit-assembled falsification control. The ask/stop side uses lexical ask/stop scores exported from the stitched row-level audit with dev-selected thresholds; the route side uses a prior-only hierarchical metadata train-average route control with no learned encoder and no prefix/action text. The package verifies table-facing comparator summaries, denominators, path distinctions, and boundary notes. It intentionally exposes the submitted claim surface rather than the broader local comparator roster, does not expose the private feature roster needed for public retraining, and should not be read as a preregistered leaderboard baseline.
