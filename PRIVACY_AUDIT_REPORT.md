# Privacy Audit Report

This report describes the release-surface privacy checks performed for the anonymous public repository.

## Scope

The repository exposes only the paper PDF and a sanitized, table-facing audit surface. The released data are aggregate JSON/Markdown summaries, expected table summaries, boundary-audit sidecars, and verification scripts.

The repository deliberately excludes raw private dialogue text, patient-facing conversation logs, clinician utterances from private conversations, direct identifiers, private filesystem paths, live scheduler logs, raw model outputs, training caches, checkpoint files, private source inventories, and the fuller local exploration ledger.

## Automated Check

Run from the repository root:

```bash
python tools/privacy_scan_public_surface.py
```

Expected result:

```text
PRIVACY SCAN PASS
```

The scanner checks release files for high-confidence direct identifiers and raw-dialogue markers, including email addresses, phone-number-like strings, national-ID-like strings, local private paths, author or organization identity strings, and explicit raw-dialogue prefixes. In a git checkout it scans tracked files; in a source archive it falls back to a recursive release-directory scan.

## Manual Review Notes

The public data contain aggregate category labels such as department, consultation modality, source bucket, route-target quality, and invalid-reason bucket labels. These labels are not raw patient or clinician dialogue and do not encode individual patient, clinician, hospital account, or source-record identities.

This audit is a release-surface check. It does not assert an institutional IRB category, DUA, corpus-access permission, or formal de-identification determination; those facts must be completed truthfully in the submission system from institutional records.
