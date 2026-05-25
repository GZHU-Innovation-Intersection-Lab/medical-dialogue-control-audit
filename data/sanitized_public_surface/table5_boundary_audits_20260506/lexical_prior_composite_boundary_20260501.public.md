# Lexical/Prior Composite Boundary 20260501

Evidence tier: `stable-main-scope boundary-audit evidence`.

Scope: original frozen proxy protocol, private offline test split with `55,175` rows and `53,039` route-available rows. Unit for the primary paired audit is row-level with `1,000` bootstrap resamples; the reconstructed dialogue-cluster bootstrap maps the rows to `53,843` reconstructed dialogue clusters and uses `500` cluster resamples as a dependence sensitivity analysis, not confirmatory main inference.

| System | Q-AUROC | Stop AUROC | Expert-prior AUC | Ask/Stop F1 |
| --- | ---: | ---: | ---: | ---: |
| Learned controller | 0.9094 | 0.8808 | 0.9162 | 0.8199 |
| Lexical ask/stop + prior-only route | 0.9309 | 0.9056 | 0.9518 | 0.8480 |
| Method minus comparator | -0.0215 | -0.0248 | -0.0356 | -0.0281 |

Row-level 95% CIs for method minus comparator are negative on all four columns:

- Q-AUROC: `[-0.0236, -0.0196]`
- Stop AUROC: `[-0.0270, -0.0225]`
- Expert-prior AUC: `[-0.0361, -0.0350]`
- Ask/Stop F1: `[-0.0303, -0.0259]`

Reconstructed dialogue-cluster bootstrap sensitivity also remains negative:

- Q-AUROC: `[-0.0232, -0.0193]`
- Stop AUROC: `[-0.0268, -0.0224]`
- Expert-prior AUC: `[-0.0362, -0.0349]`
- Ask/Stop F1: `[-0.0302, -0.0259]`

Interpretation: this is an audit-assembled action-matched lexical/prior composite under the original protocol, and it is negative evidence for the learned-controller framing. It does not test downstream diagnosis accuracy, establish route utility, or establish leakage-free evaluation.
