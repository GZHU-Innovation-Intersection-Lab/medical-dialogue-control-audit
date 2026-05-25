# Route-Top3 Triad Boundary 20260509

Evidence tier: `auxiliary-scope negative online route boundary`.

Scope: completed three-arm public online benchmark audit over `1,273` cases per arm. All arms have `1,273/1,273` successes and nonempty final answers. Costs are paper-defined protocol action-cost accounting values, not clinical cost, operational workload, or real-world use-cost measurements.

| Arm | N | Success | Nonempty final answer | Benchmark accuracy | Avg total protocol action-cost | Avg turns |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| no-route | 1,273 | 1,273 | 1,273 | 0.5962 | 1.0940 | 0.0440 |
| learned-guided | 1,273 | 1,273 | 1,273 | 0.5837 | 1.0940 | 0.0440 |
| prior-only | 1,273 | 1,273 | 1,273 | 0.5899 | 1.0940 | 0.0440 |

| Pair | N | Delta accuracy | 95% CI | Delta protocol action-cost | 95% CI |
| --- | ---: | ---: | --- | ---: | --- |
| learned-guided minus prior-only | 1,273 | -0.0063 | [-0.0267, +0.0157] | 0.0000 | [0.0000, 0.0000] |
| learned-guided minus no-route | 1,273 | -0.0126 | [-0.0346, +0.0102] | 0.0000 | [0.0000, 0.0000] |
| prior-only minus no-route | 1,273 | -0.0063 | [-0.0283, +0.0157] | 0.0000 | [0.0000, 0.0000] |

Interpretation: learned-guided does not outperform prior-only or no-route, and there is no route-top3 protocol action-cost advantage. This is negative boundary evidence only; it does not establish route utility, mechanism validation, downstream utility, or accuracy superiority.
