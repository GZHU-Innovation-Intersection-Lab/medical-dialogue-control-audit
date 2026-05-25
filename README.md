# When Simple Controls Beat a Learned Medical-Dialogue Controller

This repository is an anonymous review artifact for a TMLR submission. It contains the paper PDF and a sanitized, table-facing public-surface data release used to verify the submitted negative-boundary audit.

## What Is Included

- `paper/paper.pdf`: anonymous manuscript PDF.
- `data/sanitized_public_surface/`: sanitized reconstruction inputs, expected table summaries, boundary-summary sidecars, and verification scripts.
- `DATA_STATEMENT.md`: data scope, provenance, and non-release boundaries.
- `PRIVACY_AND_ANONYMIZATION.md`: privacy and anonymization checklist.
- `PRIVACY_AUDIT_REPORT.md`: release-surface privacy audit and scanner instructions.
- `tools/privacy_scan_public_surface.py`: high-confidence privacy scan for tracked public files.
- `RELEASE_MANIFEST.sha256`: SHA256 checksums for released files.

## What Is Not Included

This repository intentionally does not include raw private dialogue text, direct private identifiers, live scheduler logs, private filesystem paths, training caches, full local exploration ledgers, raw model-output directories, or private offline retraining materials.

The release is a bounded provenance artifact. It supports selected table-summary reconstruction and sanitized boundary checks. It is not a public private-corpus retraining path, not raw-prediction recomputation, not public replication evidence, not clinical validation, and not evidence of route utility or patient benefit.

## Quick Verification

From the repository root:

```bash
cd data/sanitized_public_surface
python reconstruct_and_verify.py
```

Expected result:

- Tables 1-4: `94 / 94` checks matched.
- Table 5 boundary checks: `60 / 60` checks matched.

The verification command generates local `reconstructed/`, `verification_note.md`, and `table5_boundary_verification_20260509.md` outputs. These generated files are ignored by git.

## Data Scope

The released data are aggregate or table-facing artifacts derived for audit verification:

- frozen JSON/Markdown summaries needed to reconstruct selected submitted tables;
- expected table summaries;
- sanitized Table 5 negative-boundary summaries;
- sanitized route-top3 and matched-cost boundary summaries;
- scripts using only the Python standard library.

The release does not expose the private supervision corpus or any raw medical-dialogue content.
Aggregate labels such as department, consultation modality, source bucket, route-target quality, or invalid-reason bucket labels are retained only as non-identifying table-slice metadata.

## Privacy Scan

From the repository root:

```bash
python tools/privacy_scan_public_surface.py
```

Expected result: `PRIVACY SCAN PASS`.

## Blind-Review Note

During review, please cite this artifact as an anonymous supplemental repository. Author names, affiliations, funding details, IRB/human-subjects status, private-corpus access terms, de-identification status, and data-use permissions are not encoded in this public artifact and must be completed truthfully in the submission system by the authors.

## License

Code is released under the MIT License. Released data summaries are provided under CC BY 4.0 unless a venue policy or upstream dataset license requires a stricter interpretation. This repository does not grant rights to the unreleased private corpus.
