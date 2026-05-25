# Matched-Cost Subset Boundary 20260509

Evidence tier: `auxiliary-scope post-hoc online sensitivity`.

Scope: frozen online results, exact matched total protocol action-cost subset, `N=380` per backbone. This is a smaller post-hoc sensitivity subset, not a prospective iso-cost evaluation.

| Comparison | N | Delta accuracy | 95% CI | Delta protocol action-cost | 95% CI |
| --- | ---: | ---: | --- | ---: | --- |
| 7B no-route -> guided | 380 | -0.0053 | [-0.0395, +0.0342] | 0.0000 | [0.0000, 0.0000] |
| 14B no-route -> guided | 380 | -0.0132 | [-0.0474, +0.0184] | 0.0000 | [0.0000, 0.0000] |

Interpretation: the matched-cost subset shows no positive guided benchmark-accuracy effect. It is a post-hoc boundary check and does not support online accuracy superiority, route utility, operational cost utility, or prospective iso-cost policy selection.
