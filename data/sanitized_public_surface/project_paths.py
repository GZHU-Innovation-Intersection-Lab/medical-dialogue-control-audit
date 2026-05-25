#!/usr/bin/env python3
"""Minimal path helpers for the standalone public bridge bundle."""

from __future__ import annotations

from pathlib import Path


BUNDLE_DIR = Path(__file__).resolve().parent
REPO_ROOT = BUNDLE_DIR
ARTIFACTS_DIR = BUNDLE_DIR / "artifacts"
RECONSTRUCTED_DIR = BUNDLE_DIR / "reconstructed"
EXPECTED_TABLES_DIR = BUNDLE_DIR / "expected_tables"


def resolve_repo_path(path: str | Path, base_dir: Path | None = None) -> Path:
    candidate = Path(path)
    if candidate.is_absolute():
        return candidate
    root = base_dir or BUNDLE_DIR
    return (root / candidate).resolve()
