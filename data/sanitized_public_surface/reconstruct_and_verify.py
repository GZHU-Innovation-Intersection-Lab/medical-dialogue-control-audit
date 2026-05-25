#!/usr/bin/env python3
"""Cross-platform entry point for fresh supplement reconstruction and verification."""

from __future__ import annotations

import shutil
import subprocess
import sys
import os
from pathlib import Path

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")


def run(args: list[str], cwd: Path) -> None:
    completed = subprocess.run(args, cwd=cwd)
    if completed.returncode != 0:
        raise SystemExit(f"{' '.join(args)} failed with exit code {completed.returncode}")


def main() -> None:
    bundle_dir = Path(__file__).resolve().parent
    recon_dir = bundle_dir / "reconstructed"
    verification_note = bundle_dir / "verification_note.md"
    if recon_dir.exists():
        shutil.rmtree(recon_dir)
    recon_dir.mkdir(parents=True)
    if verification_note.exists():
        verification_note.unlink()

    python = sys.executable
    run(
        [
            python,
            str(bundle_dir / "export_offline_tables.py"),
            "--artifacts-dir",
            str(bundle_dir / "artifacts"),
            "--output-json",
            str(recon_dir / "offline_tables.reconstructed.json"),
            "--output-table1-md",
            str(recon_dir / "table1_offline_main.reconstructed.md"),
            "--output-table2-md",
            str(recon_dir / "table2_subgroup.reconstructed.md"),
        ],
        cwd=bundle_dir,
    )
    run(
        [
            python,
            str(bundle_dir / "reconstruct_online_tables.py"),
            "--artifact-dir",
            str(bundle_dir / "artifacts"),
            "--output-dir",
            str(recon_dir),
        ],
        cwd=bundle_dir,
    )
    run([python, str(bundle_dir / "verify_public_bridge_bundle.py")], cwd=bundle_dir)
    run([python, str(bundle_dir / "table5_boundary_verify_20260509.py")], cwd=bundle_dir)
    if not verification_note.exists():
        raise SystemExit("verification_note.md was not generated")
    print("Fresh supplement reconstruction and verification completed.")


if __name__ == "__main__":
    main()
