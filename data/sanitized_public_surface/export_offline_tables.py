#!/usr/bin/env python3
"""Reconstruct the stable offline package-facing table summaries from frozen artifacts."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Dict, List, Tuple

from project_paths import ARTIFACTS_DIR, REPO_ROOT, resolve_repo_path


TABLE1_RUNS: List[Tuple[str, str]] = [
    ("Audited controller", "budgeted_interaction_policy_test.json"),
    ("Uniform non-missing route weight", "ablation_uniform_route_weight_test.json"),
    ("Hard-route", "ablation_hard_route_test.json"),
    ("No-route", "ablation_no_route_test.json"),
    ("No-stop", "ablation_no_stop_test.json"),
    ("No-ask", "ablation_no_ask_test.json"),
]

TABLE2_GROUPS: List[Tuple[str, str, str, str]] = [
    ("normalized_department", "口腔科", "Department", "Oral and maxillofacial"),
    ("normalized_department", "肿瘤科", "Department", "Oncology"),
    ("normalized_department", "眼科", "Department", "Ophthalmology"),
    ("consultation_type", "图片诊断", "Consultation Type", "Image-based consultation"),
    ("consultation_type", "文本问诊", "Consultation Type", "Text consultation"),
    ("source_bucket", "未知医院", "Source Bucket", "Missing institution metadata"),
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--artifacts-dir",
        default=str(ARTIFACTS_DIR),
        help="Directory containing frozen offline artifacts.",
    )
    parser.add_argument(
        "--output-json",
        required=True,
        help="Output path for the reconstructed offline tables JSON.",
    )
    parser.add_argument(
        "--output-table1-md",
        required=True,
        help="Output path for the reconstructed Table 1 markdown.",
    )
    parser.add_argument(
        "--output-table2-md",
        required=True,
        help="Output path for the reconstructed Table 2 markdown.",
    )
    return parser.parse_args()


def load_json(path: Path) -> Dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def build_table1_payload(artifacts_dir: Path) -> Dict[str, object]:
    rows = []
    sample_count = None
    threshold_protocol = None
    for label, filename in TABLE1_RUNS:
        payload = load_json(artifacts_dir / filename)
        metrics = payload["metrics"]
        rows.append(
            {
                "setting": label,
                "question_utility_auc": metrics["question_utility_auc"],
                "stop_auc": metrics["stop_auc"],
                "expert_prior_auc": metrics["expert_prior_auc"],
                "macro_f1": metrics["macro_f1"],
            }
        )
        if sample_count is None:
            sample_count = payload["sample_count"]
            threshold_protocol = payload["threshold_protocol"]["applied_source"]
    return {
        "rows": rows,
        "sample_count": sample_count,
        "threshold_protocol": threshold_protocol,
    }


def build_table2_payload(artifacts_dir: Path) -> Dict[str, object]:
    payload = load_json(artifacts_dir / "offline_group_analysis_test.json")
    groups = payload["groups"]
    rows = []
    for group_key, group_value, slice_type, display_name in TABLE2_GROUPS:
        candidates = groups[group_key]
        match = next(item for item in candidates if item["group_value"] == group_value)
        rows.append(
            {
                "slice_type": slice_type,
                "group": display_name,
                "sample_count": match["sample_count"],
                "macro_f1": match["macro_f1"],
            }
        )
    return {
        "rows": rows,
        "sample_count": payload["sample_count"],
        "thresholds": payload["thresholds"],
    }


def table1_markdown(payload: Dict[str, object]) -> str:
    lines = [
        "# Table 1. Dev-Fixed Offline Performance and Core Ablations",
        "",
        "| Setting | Question Utility AUROC | Stop AUROC | Expert-Prior AUC | Ask/Stop Macro-F1 |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for row in payload["rows"]:
        lines.append(
            "| {setting} | {q:.4f} | {s:.4f} | {r:.4f} | {m:.4f} |".format(
                setting=row["setting"],
                q=row["question_utility_auc"],
                s=row["stop_auc"],
                r=row["expert_prior_auc"],
                m=row["macro_f1"],
            )
        )
    lines.extend(
        [
            "",
            "## Notes",
            "",
            f"- Test split size: `{payload['sample_count']:,}`",
            f"- Threshold protocol: dev-fixed bundled thresholds (`{payload['threshold_protocol']}`)",
            "- `Ask/Stop Macro-F1` is the current artifact-compatible name for the reported macro-F1 quantity.",
            "- Route-side AUC diagnostics use the artifact route-target mask when a route denominator applies; route-only sidecars report `53,039 / 55,175` route-available rows for all-test diagnostics.",
            "- The uniform non-missing route-weight row is included as a sensitivity/reference row and is verified from `ablation_uniform_route_weight_test.json`; its slight advantage over the audited weighting rule reinforces the negative-boundary interpretation rather than supporting learned-controller mechanism value.",
            "- The intended reading is diagnostic head-specific degradation under the current protocol: each ablation removes or distorts one supervision pathway, not a generic weaker baseline.",
        ]
    )
    return "\n".join(lines) + "\n"


def table2_markdown(payload: Dict[str, object]) -> str:
    lines = [
        "# Table 2. Representative Difficult Subgroups on the Offline Test Split",
        "",
        "| Slice Type | Group | Rows | Macro-F1 |",
        "| --- | --- | ---: | ---: |",
    ]
    for row in payload["rows"]:
        lines.append(
            "| {slice_type} | {group} | {sample_count:,} | {macro_f1:.4f} |".format(
                slice_type=row["slice_type"],
                group=row["group"],
                sample_count=row["sample_count"],
                macro_f1=row["macro_f1"],
            )
        )
    lines.extend(
        [
            "",
            "## Notes",
            "",
            "- This is a main-paper failure slice rather than an exhaustive subgroup matrix.",
            "- A fuller group-shift matrix belongs in a parallel appendix table rather than in this main-paper failure slice.",
            "- Rows are per-slice test-set denominators from `offline_group_analysis_test.json`.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    args = parse_args()
    artifacts_dir = resolve_repo_path(args.artifacts_dir)
    output_json_path = resolve_repo_path(args.output_json)
    output_table1_path = resolve_repo_path(args.output_table1_md)
    output_table2_path = resolve_repo_path(args.output_table2_md)

    output_json_path.parent.mkdir(parents=True, exist_ok=True)
    output_table1_path.parent.mkdir(parents=True, exist_ok=True)
    output_table2_path.parent.mkdir(parents=True, exist_ok=True)

    table1 = build_table1_payload(artifacts_dir)
    table2 = build_table2_payload(artifacts_dir)
    payload = {"table1": table1, "table2": table2}

    output_json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    output_table1_path.write_text(table1_markdown(table1), encoding="utf-8")
    output_table2_path.write_text(table2_markdown(table2), encoding="utf-8")


if __name__ == "__main__":
    main()
