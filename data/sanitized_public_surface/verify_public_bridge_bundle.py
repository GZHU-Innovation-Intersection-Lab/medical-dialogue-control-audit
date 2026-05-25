#!/usr/bin/env python3
"""Verify reconstructed public-bridge outputs against bundle-local expected tables."""

from __future__ import annotations

from pathlib import Path


def normalized_text(path: Path) -> str:
    return path.read_text(encoding="utf-8").replace("\r\n", "\n").strip() + "\n"


def main() -> None:
    bundle_dir = Path(__file__).resolve().parent
    expected_dir = bundle_dir / "expected_tables"
    reconstructed = bundle_dir / "reconstructed"
    targets = [
        ("Table 1", reconstructed / "table1_offline_main.reconstructed.md", expected_dir / "table1_offline_main.md", 24),
        ("Table 2", reconstructed / "table2_subgroup.reconstructed.md", expected_dir / "table2_subgroup.md", 6),
        ("Table 3", reconstructed / "table3_online_summary.reconstructed.md", expected_dir / "table3_online_summary.md", 40),
        ("Table 4", reconstructed / "table4_paired_stats.reconstructed.md", expected_dir / "table4_paired_stats.md", 24),
    ]

    lines = [
        "# Verification Note",
        "",
        "## Exact Table Reconstruction",
        "",
    ]
    total_checks = 0
    passed_checks = 0
    failures = []
    for label, generated_path, target_path, check_count in targets:
        missing = [str(path) for path in (generated_path, target_path) if not path.exists()]
        if missing:
            matched = False
            failures.append(f"{label}: missing {missing}")
        else:
            matched = normalized_text(generated_path) == normalized_text(target_path)
            if not matched:
                failures.append(f"{label}: reconstructed table differs from expected_tables")
        total_checks += check_count
        if matched:
            passed_checks += check_count
        lines.append(
            f"- {label}: {'match' if matched else 'mismatch'} ({check_count if matched else 0} / {check_count} checks)"
        )
    lines.extend(
        [
            "",
            f"- Total: {passed_checks} / {total_checks} checks matched the current package-facing table summaries.",
            "",
            "## Scope Boundary",
            "",
            "- these checks verify reconstruction of the current stable package-facing table summaries from frozen inputs",
            "- these checks do not verify public reruns or private offline retraining",
        ]
    )
    (bundle_dir / "verification_note.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    if failures:
        raise SystemExit("Public bridge verification failed: " + "; ".join(failures))


if __name__ == "__main__":
    main()
