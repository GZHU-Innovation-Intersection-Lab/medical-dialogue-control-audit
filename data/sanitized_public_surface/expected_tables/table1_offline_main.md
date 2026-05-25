# Table 1. Dev-Fixed Offline Performance and Core Ablations

| Setting | Question Utility AUROC | Stop AUROC | Expert-Prior AUC | Ask/Stop Macro-F1 |
| --- | ---: | ---: | ---: | ---: |
| Audited controller | 0.9094 | 0.8808 | 0.9162 | 0.8199 |
| Uniform non-missing route weight | 0.9102 | 0.8812 | 0.9190 | 0.8220 |
| Hard-route | 0.9098 | 0.8800 | 0.8144 | 0.8207 |
| No-route | 0.9085 | 0.8796 | 0.4902 | 0.8205 |
| No-stop | 0.9087 | 0.6351 | 0.9194 | 0.7355 |
| No-ask | 0.4722 | 0.8795 | 0.9220 | 0.7499 |

## Notes

- Test split size: `55,175`
- Threshold protocol: dev-fixed bundled thresholds (`bundle_dev_fixed`)
- `Ask/Stop Macro-F1` is the current artifact-compatible name for the reported macro-F1 quantity.
- Route-side AUC diagnostics use the artifact route-target mask when a route denominator applies; route-only sidecars report `53,039 / 55,175` route-available rows for all-test diagnostics.
- The uniform non-missing route-weight row is included as a sensitivity/reference row and is verified from `ablation_uniform_route_weight_test.json`; its slight advantage over the audited weighting rule reinforces the negative-boundary interpretation rather than supporting learned-controller mechanism value.
- The intended reading is diagnostic head-specific degradation under the current protocol: each ablation removes or distorts one supervision pathway, not a generic weaker baseline.
