"""High-confidence privacy scan for the anonymous public-surface release.

The scan is intentionally conservative about direct identifiers and raw-dialogue
markers. It does not certify institutional de-identification status; it checks
that this repository's public surface does not contain obvious private content.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SELF = Path(__file__).resolve()
TEXT_SUFFIXES = {
    "",
    ".cff",
    ".gitattributes",
    ".gitignore",
    ".json",
    ".md",
    ".ps1",
    ".py",
    ".sha256",
    ".txt",
}

HIGH_CONFIDENCE_PATTERNS = {
    "email": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "cn_mobile": re.compile(r"(?<![\d.])(?:\+?86[- ]?)?1[3-9]\d{9}(?![\d.])"),
    "cn_id": re.compile(
        r"(?<!\d)\d{6}(?:19|20)\d{2}(?:0[1-9]|1[0-2])"
        r"(?:0[1-9]|[12]\d|3[01])\d{3}[0-9Xx](?!\d)"
    ),
    "local_private_path": re.compile(
        r"(?:[A-Za-z]:\\Users\\|[A-Za-z]:\\.*(?:资料|论文工作|医疗对话大模型)|/home/[^/\s]+/|/mnt/)"
    ),
    "author_or_org_identity": re.compile(
        r"(?:GZHU|GZU|Innovation-Intersection|iiikun|gmail\.com|广州大学)",
        re.IGNORECASE,
    ),
    "raw_dialogue_marker": re.compile(
        r"(?:Current case:|<thinking>|Patient:|Doctor:|患者[:：]|医生[:：]|病人[:：]|医师[:：])"
    ),
}


def release_files() -> list[Path]:
    try:
        result = subprocess.run(
            ["git", "ls-files"],
            cwd=ROOT,
            check=True,
            text=True,
            capture_output=True,
        )
        files = [ROOT / line.strip() for line in result.stdout.splitlines() if line.strip()]
        if files:
            return files
    except Exception:
        pass

    skipped_dirs = {".git", "__pycache__"}
    files = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in skipped_dirs for part in path.parts):
            continue
        files.append(path)
    return sorted(files)


def iter_text_files(paths: list[Path]) -> list[Path]:
    out: list[Path] = []
    for path in paths:
        if path.resolve() == SELF:
            continue
        if path.suffix.lower() in TEXT_SUFFIXES and path.name != "paper.pdf":
            out.append(path)
    return out


def scan_text(path: Path, findings: list[str]) -> None:
    text = path.read_text(encoding="utf-8", errors="replace")
    rel = path.relative_to(ROOT).as_posix()
    for name, pattern in HIGH_CONFIDENCE_PATTERNS.items():
        for match in pattern.finditer(text):
            line = text.count("\n", 0, match.start()) + 1
            findings.append(f"{rel}:{line}: {name}: {match.group(0)!r}")


def scan_json_long_strings(path: Path, findings: list[str]) -> None:
    if path.suffix.lower() != ".json":
        return
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        findings.append(f"{path.relative_to(ROOT).as_posix()}: JSON parse error: {exc}")
        return

    rel = path.relative_to(ROOT).as_posix()

    def walk(obj: object, object_path: str) -> None:
        if isinstance(obj, dict):
            for key, value in obj.items():
                walk(value, f"{object_path}.{key}" if object_path else str(key))
        elif isinstance(obj, list):
            for idx, value in enumerate(obj):
                walk(value, f"{object_path}[{idx}]")
        elif isinstance(obj, str) and len(obj) >= 500:
            findings.append(
                f"{rel}:{object_path}: unusually long string ({len(obj)} chars)"
            )

    walk(payload, "")


def main() -> int:
    paths = release_files()
    text_paths = iter_text_files(paths)
    findings: list[str] = []

    for path in text_paths:
        scan_text(path, findings)
        scan_json_long_strings(path, findings)

    if findings:
        print("PRIVACY SCAN FAIL")
        for finding in findings:
            print(f"- {finding}")
        return 1

    print("PRIVACY SCAN PASS")
    print(f"- release files checked: {len(paths)}")
    print(f"- text/json/code files checked: {len(text_paths)}")
    print("- high-confidence direct identifier patterns: 0")
    print("- raw-dialogue markers: 0")
    print("- unusually long JSON strings >=500 chars: 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
