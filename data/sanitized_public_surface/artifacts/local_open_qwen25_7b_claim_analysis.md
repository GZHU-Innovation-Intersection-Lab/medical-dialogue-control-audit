# Local-Open Claim-Analysis Paired Source

| Comparison | Delta Accuracy | 95% CI | Delta Protocol Cost | Protocol-Cost 95% CI | McNemar p |
| --- | ---: | --- | ---: | --- | ---: |
| Simple single-shot -> Simple legacy interactive | -0.0196 | [-0.0463, 0.0071] | +0.1634 | [0.1225, 0.2074] | 0.1734 |
| Simple single-shot -> Simple budgeted policy | -0.0196 | [-0.0463, 0.0063] | +0.0817 | [0.0613, 0.1053] | 0.1593 |
| Simple legacy interactive -> Simple budgeted policy | +0.0000 | [-0.0275, 0.0275] | -0.0817 | [-0.1037, -0.0613] | 1.0000 |

## Notes

- Negative delta protocol cost means the right-hand policy is cheaper under the paper's action-cost accounting on matched successful cases.
- Confidence intervals use percentile bootstrap with 10,000 resamples over paired case-level deltas.
- Pairing uses the intersection of successful cases from the two runs; in the cited stable rows, this is the full 1,273-case pool.
- The stable main-paper conclusion is driven by cost deltas, not by statistically established accuracy improvements.
- The `route_prior_weight` family is appendix-only frontier evidence and is outside the scope of this table.
- Current package-facing Table 4 uses only the three simple-family rows from this source. Its stronger-family route rows are reconstructed from `route_downstream_outcome_audit_20260428.public.json`, whose top-level metadata records `bootstrap_samples=5000` and whose row summaries carry the current Table 4 `mcnemar_exact_p` values.
