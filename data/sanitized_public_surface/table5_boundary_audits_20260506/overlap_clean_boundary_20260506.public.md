# Overlap-Clean Boundary 20260506

Evidence tier: `stable-appendix-only / overlap-clean sensitivity evidence`.

Scope: exact prefix/action overlap sensitivity and clean-train reruns. These are sensitivity checks, not leakage-free or semantic decontamination evidence.

## Clean-Train Simple Comparator

The simple lexical/prior comparator is retrained after removing `32,934` train rows whose exact cleaned prefix or action text appears in the test split.

| Scope | Method Q / Stop / Route / F1 | Clean comparator Q / Stop / Route / F1 | Direction |
| --- | --- | --- | --- |
| all-test `N=55,175` | 0.9094 / 0.8808 / 0.9162 / 0.8199 | 0.8937 / 0.8034 / 0.9496 / 0.7881 | mixed; prior route still higher |
| no-overlap `N=44,700` | 0.8864 / 0.8573 / 0.9189 / 0.7911 | 0.9142 / 0.8866 / 0.9526 / 0.8252 | clean comparator wins all four columns |

## Fixed Full-Policy Clean Retraining Sensitivity

| Scope | Clean full-policy Q / Stop / Route / F1 | Interpretation |
| --- | --- | --- |
| all-test `N=55,175` | 0.7916 / 0.7567 / 0.9051 / 0.7400 | below original full method on corresponding reported columns |
| no-overlap `N=44,700` | 0.8808 / 0.8517 / 0.9098 / 0.7882 | below the clean lexical/prior comparator on the target no-overlap slice |

The fixed full-policy clean retraining row is descriptive sensitivity with no paired comparator CI. It leaves the lexical/prior boundary intact and does not establish decontamination.
