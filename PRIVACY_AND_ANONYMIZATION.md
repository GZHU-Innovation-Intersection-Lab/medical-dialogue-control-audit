# Privacy and Anonymization Notes

## Public-Surface Design

The repository is scoped to aggregate and table-facing artifacts. It does not include raw private dialogue text, direct private identifiers, live scheduler logs, raw model-output directories, or private offline retraining data.

## Pre-Release Checks

The release was checked for:

- generated verifier outputs that should not be committed;
- Python bytecode and cache directories;
- raw-results directories;
- private filesystem path patterns;
- common raw-case prompt markers;
- direct identifier-like row keys or source-path fields in the release surface;
- high-confidence contact and identity patterns, including emails, phone numbers, national-ID-like strings, and local user paths.

The public files may contain non-identifying aggregate category labels such as department names, consultation modality labels, or role-category phrases. Those labels are table-slice metadata only; they are not raw patient or clinician utterances and do not identify an individual patient, clinician, hospital account, or source record.

## Known Limits

This is a release-surface privacy check, not a substitute for institutional governance review. The repository does not assert an IRB category, waiver, exemption, DUA, or de-identification determination. Those facts must come from institutional records.

## Do Not Add

Do not add any of the following during review:

- raw private dialogue or patient text;
- doctor or clinician utterances from private conversations;
- patient names, clinician names, phone numbers, emails, addresses, record numbers, or other direct identifiers;
- raw model generations;
- training data caches;
- private source inventories;
- full local release bundles;
- scheduler logs;
- files containing author names, institutional names, or private filesystem paths.
