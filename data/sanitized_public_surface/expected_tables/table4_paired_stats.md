# Table 4. Paired Statistical Analysis for Audited Open-Local Online Protocol Action-Cost Results

| Backbone | Comparison | Delta Benchmark Accuracy | 95% CI | Delta Protocol Action-Cost | Protocol Action-Cost 95% CI | McNemar p | Paired N |
| --- | --- | ---: | --- | ---: | --- | ---: | ---: |
| 7B | Simple single-shot -> simple legacy interactive | -0.0196 | [-0.0463, 0.0071] | +0.1634 | [0.1225, 0.2074] | 0.1734 | 1273 |
| 7B | Simple single-shot -> simple budgeted policy | -0.0196 | [-0.0463, 0.0063] | +0.0817 | [0.0613, 0.1053] | 0.1593 | 1273 |
| 7B | Simple legacy interactive -> simple budgeted policy | 0.0000 | [-0.0275, 0.0275] | -0.0817 | [-0.1037, -0.0613] | 1.0000 | 1273 |
| 7B | Stronger legacy controller -> stronger guided policy | +0.0086 | [-0.0141, 0.0322] | -0.4307 | [-0.4529, -0.4093] | 0.5051 | 1273 |
| 7B | Stronger controller baseline -> stronger guided policy | -0.0071 | [-0.0299, 0.0165] | -0.4504 | [-0.4736, -0.4281] | 0.5939 | 1273 |
| 7B | Stronger no-route policy -> stronger guided policy | -0.0157 | [-0.0377, 0.0071] | -0.4079 | [-0.4252, -0.3914] | 0.1960 | 1273 |
| 14B | Stronger legacy controller -> stronger guided policy | +0.0031 | [-0.0141, 0.0212] | -0.4568 | [-0.4845, -0.4295] | 0.7971 | 1273 |
| 14B | Stronger no-route policy -> stronger guided policy | -0.0047 | [-0.0236, 0.0149] | -0.4065 | [-0.4230, -0.3895] | 0.6852 | 1273 |

## Notes

- For rows written as `left -> right`, all deltas are computed as `right minus left`; positive accuracy favors the right-hand policy, and negative protocol action-cost means the right-hand policy is cheaper under the paper's action-cost accounting.
- For every cited row here, the matched successful pool covers all `1,273` evaluation cases.
- Confidence intervals and McNemar p-values are reconstructed from frozen source artifacts: the three 7B simple-family rows come from `local_open_qwen25_7b_claim_analysis.md`/`.json` (simple-family rows only; 10,000 resamples), and the five stronger-family route rows come from `route_downstream_outcome_audit_20260428.public.json` (`bootstrap_samples=5000`, with row-level `mcnemar_exact_p` values).
- In the cited rows, pairing uses the full `1,273`-case pool for each audited comparison.
- The stable main-paper conclusion is driven by audited in-lab protocol action-cost reduction across the stronger 7B/14B comparisons, not by statistically established benchmark-accuracy improvements, clinical cost measurement, route utility, or learned-guided route value; this accounting observation is separate from the completed negative route-top3 triad, where all paired cost deltas are zero.
- The `route_prior_weight` family remains auxiliary frontier evidence and is outside the scope of this table.
