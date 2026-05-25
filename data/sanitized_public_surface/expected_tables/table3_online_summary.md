# Table 3. Open-Local Online Protocol Action-Cost Evaluation on Audited `Qwen2.5` 7B/14B Settings

| Backbone | Family | Setting | Benchmark Accuracy | Avg Clarification | Avg Route Protocol Action-Cost | Avg Total Protocol Action-Cost |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| 7B | Simple | Single-shot | 0.5656 | 0.0000 | 0.3500 | 0.3500 |
| 7B | Simple | Legacy interactive | 0.5460 | 0.1634 | 0.3500 | 0.5134 |
| 7B | Simple | Budgeted policy | 0.5460 | 0.0817 | 0.3500 | 0.4317 |
| 7B | Stronger | Legacy controller | 0.5734 | 0.0683 | 1.0500 | 1.1183 |
| 7B | Stronger | Controller baseline | 0.5892 | 0.0880 | 1.0500 | 1.1380 |
| 7B | Stronger | No-route policy | 0.5978 | 0.0456 | 1.0500 | 1.0956 |
| 7B | Stronger | Guided policy | 0.5821 | 0.0440 | 0.6436 | 0.6876 |
| 14B | Stronger | Legacy controller | 0.6638 | 0.2498 | 1.0500 | 1.2998 |
| 14B | Stronger | No-route policy | 0.6716 | 0.1995 | 1.0500 | 1.2495 |
| 14B | Stronger | Guided policy | 0.6669 | 0.2019 | 0.6412 | 0.8430 |

## Notes

- Audited backbones: `Qwen2.5-7B-Instruct` and `Qwen2.5-14B-Instruct`
- Case pool per row: `all_test_convo = 1273`
- Within the 7B simple family, point estimates still favor simple single-shot; these rows remain a boundary condition rather than a headline positive result.
- Main-text interpretation: paired paper-defined protocol action-cost reduction at fixed audited operating points within `Qwen2.5` 7B/14B settings, not benchmark-accuracy superiority.
- Operating-point boundary: the simple budgeted row uses fixed `askstop_policy_l005`; stronger no-route/guided rows use fixed `l020`, and guided rows use fixed route-prior weight `0.35`. These are fixed audited operating points, not a new online tuning sweep.
- The no-route rows mean no learned route-policy selection under the fixed accounting schedule; their nonzero route action-cost entries are default-route accounting, not zero-cost absence of all route accounting.
- Cost values are the paper's action-cost accounting variables, not clinical cost, operational workload, or real-world use-cost measurements.
- The 14B stronger-family rows and the 7B controller-baseline row extend scope coverage; they do not justify broader cross-family or transfer wording.
