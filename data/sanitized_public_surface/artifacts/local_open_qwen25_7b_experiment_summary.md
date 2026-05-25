# Table 3. Open-Local Online Fixed-Operating-Point Cost Audit on `Qwen2.5-7B-Instruct`

| Setting | Accuracy | Avg Clarification | Avg Route Protocol Cost | Avg Total Protocol Cost |
| --- | ---: | ---: | ---: | ---: |
| Simple single-shot | 0.5656 | 0.0000 | 0.3500 | 0.3500 |
| Simple legacy interactive | 0.5460 | 0.1634 | 0.3500 | 0.5134 |
| Simple budgeted policy | 0.5460 | 0.0817 | 0.3500 | 0.4317 |
| Stronger legacy controller | 0.5734 | 0.0683 | 1.0500 | 1.1183 |
| Stronger no-route policy | 0.5978 | 0.0456 | 1.0500 | 1.0956 |
| Stronger guided policy | 0.5821 | 0.0440 | 0.6436 | 0.6876 |

## Notes

- Backbone: `Qwen2.5-7B-Instruct`
- Case pool: `all_test_convo = 1273`
- Within the simple family, point estimates favor simple single-shot; interactive variants should therefore be read through bounded paired tradeoffs rather than blanket superiority language.
- Main-text interpretation: fixed-operating-point protocol-cost reduction, not universal accuracy superiority or generalization.
- This 7B public-bundle summary is audit-note provenance; broader table scope is reconstructed separately and does not imply cross-family generalization.
