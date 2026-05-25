# Table 2. Representative Difficult Subgroups on the Offline Test Split

| Slice Type | Group | Rows | Macro-F1 |
| --- | --- | ---: | ---: |
| Department | Oral and maxillofacial | 6,823 | 0.7044 |
| Department | Oncology | 5,313 | 0.7463 |
| Department | Ophthalmology | 6,839 | 0.7548 |
| Consultation Type | Image-based consultation | 17,077 | 0.6930 |
| Consultation Type | Text consultation | 20,680 | 0.7387 |
| Source Bucket | Missing institution metadata | 7,093 | 0.7956 |

## Notes

- This is a main-paper failure slice rather than an exhaustive subgroup matrix.
- A fuller group-shift matrix belongs in a parallel appendix table rather than in this main-paper failure slice.
- Rows are per-slice test-set denominators from `offline_group_analysis_test.json`.
