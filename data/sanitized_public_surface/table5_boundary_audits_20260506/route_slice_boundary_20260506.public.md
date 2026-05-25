# Metadata-Slice Route Boundary 20260506

Evidence tier: `auxiliary-scope / metadata-slice descriptive route boundary audit`.

Scope: frozen route arrays joined to policy-prefix metadata over `55,175` rows, with `53,039` route-available rows. This is a proxy-route diagnostic and does not test downstream route utility.

Path distinction: standalone prior-only route control reports route-only AUC `0.9511`; the joined-mask / composite audit path reports prior-only route AUC `0.9518` on the same route-available population through a separate diagnostic path. These values are not interchangeable and neither is a learned-route effect.

| Slice | Rows | Route rows | Learned AUC | Prior AUC | Delta AUC | Learned top-3 | Prior top-3 | Delta top-3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| all_test | 55,175 | 53,039 | 0.9162 | 0.9518 | -0.0356 | 0.5130 | 0.6593 | -0.1463 |
| route-target high | 36,545 | 36,545 | 0.9276 | 0.9607 | -0.0331 | 0.5425 | 0.6778 | -0.1353 |
| route-target medium | 8,388 | 8,388 | 0.8943 | 0.9307 | -0.0364 | 0.4625 | 0.5518 | -0.0892 |
| route-target low | 8,106 | 8,106 | 0.8807 | 0.9312 | -0.0505 | 0.4324 | 0.6874 | -0.2550 |
| text consultation | 20,680 | 19,958 | 0.9191 | 0.9517 | -0.0326 | 0.5257 | 0.6540 | -0.1283 |
| image diagnosis | 17,077 | 16,660 | 0.9213 | 0.9550 | -0.0338 | 0.5312 | 0.6877 | -0.1565 |
| phone consultation | 15,376 | 14,441 | 0.9055 | 0.9476 | -0.0422 | 0.4716 | 0.6305 | -0.1590 |
| video consultation | 2,042 | 1,980 | 0.9198 | 0.9540 | -0.0342 | 0.5356 | 0.6848 | -0.1492 |

Slice labels correspond to the shipped route-quality and consultation-type metadata summaries, plus the all-test row; they are descriptive route-boundary rows rather than multiplicity-controlled subgroup tests.

Interpretation: every reported route-quality and consultation-type slice favors prior-only route over the learned route score on AUC and top-3 recall. This reinforces a prior-dominated route boundary and does not validate a learned route mechanism.
