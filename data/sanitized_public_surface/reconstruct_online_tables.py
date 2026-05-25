#!/usr/bin/env python3
"""Reconstruct the current online package-facing table summaries from frozen artifacts."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


TABLE3_ROWS = [
    ("7B", "Simple", "simple_single_shot", "Single-shot"),
    ("7B", "Simple", "simple_legacy_interactive", "Legacy interactive"),
    ("7B", "Simple", "simple_budgeted_policy", "Budgeted policy"),
    ("7B", "Stronger", "7b_legacy", "Legacy controller"),
    ("7B", "Stronger", "7b_controller_baseline", "Controller baseline"),
    ("7B", "Stronger", "7b_no_route", "No-route policy"),
    ("7B", "Stronger", "7b_guided", "Guided policy"),
    ("14B", "Stronger", "14b_legacy", "Legacy controller"),
    ("14B", "Stronger", "14b_no_route", "No-route policy"),
    ("14B", "Stronger", "14b_guided", "Guided policy"),
]

TABLE4_SIMPLE_PAIRS = [
    ("simple_single_shot", "simple_legacy_interactive", "Simple single-shot -> simple legacy interactive"),
    ("simple_single_shot", "simple_budgeted_policy", "Simple single-shot -> simple budgeted policy"),
    ("simple_legacy_interactive", "simple_budgeted_policy", "Simple legacy interactive -> simple budgeted policy"),
]

TABLE4_ROUTE_PAIRS = [
    ("7b_legacy", "7b_guided", "7B", "Stronger legacy controller -> stronger guided policy"),
    ("7b_controller", "7b_guided", "7B", "Stronger controller baseline -> stronger guided policy"),
    ("7b_no_route", "7b_guided", "7B", "Stronger no-route policy -> stronger guided policy"),
    ("14b_legacy", "14b_guided", "14B", "Stronger legacy controller -> stronger guided policy"),
    ("14b_no_route", "14b_guided", "14B", "Stronger no-route policy -> stronger guided policy"),
]

def fmt(value: float) -> str:
    return f"{value:0.4f}"


def fmt_signed_delta(value: float) -> str:
    if abs(value) < 5e-8:
        return "0.0000"
    return f"{value:+0.4f}"


def fmt_ci(bounds: list[float]) -> str:
    return f"[{bounds[0]:0.4f}, {bounds[1]:0.4f}]"


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def build_summary_rows(summary_payload: dict, completed_payload: dict) -> dict:
    rows = {row["name"]: row for row in summary_payload["online"]}
    rows.update({row["name"]: row for row in completed_payload["summaries"]})
    return rows


def build_table3(summary_json: Path, completed_json: Path) -> str:
    rows = build_summary_rows(load_json(summary_json), load_json(completed_json))
    lines = [
        "# Table 3. Open-Local Online Protocol Action-Cost Evaluation on Audited `Qwen2.5` 7B/14B Settings",
        "",
        "| Backbone | Family | Setting | Benchmark Accuracy | Avg Clarification | Avg Route Protocol Action-Cost | Avg Total Protocol Action-Cost |",
        "| --- | --- | --- | ---: | ---: | ---: | ---: |",
    ]
    for backbone, family, key, label in TABLE3_ROWS:
        row = rows[key]
        lines.append(
            "| {backbone} | {family} | {label} | {acc} | {clar} | {route} | {total} |".format(
                backbone=backbone,
                family=family,
                label=label,
                acc=fmt(row["accuracy"]),
                clar=fmt(row["avg_clarification_turns"]),
                route=fmt(row["avg_route_cost"]),
                total=fmt(row["avg_total_budget_cost"]),
            )
        )

    lines.extend(
        [
            "",
            "## Notes",
            "",
            "- Audited backbones: `Qwen2.5-7B-Instruct` and `Qwen2.5-14B-Instruct`",
            "- Case pool per row: `all_test_convo = 1273`",
            "- Within the 7B simple family, point estimates still favor simple single-shot; these rows remain a boundary condition rather than a headline positive result.",
            "- Main-text interpretation: paired paper-defined protocol action-cost reduction at fixed audited operating points within `Qwen2.5` 7B/14B settings, not benchmark-accuracy superiority.",
            "- Operating-point boundary: the simple budgeted row uses fixed `askstop_policy_l005`; stronger no-route/guided rows use fixed `l020`, and guided rows use fixed route-prior weight `0.35`. These are fixed audited operating points, not a new online tuning sweep.",
            "- The no-route rows mean no learned route-policy selection under the fixed accounting schedule; their nonzero route action-cost entries are default-route accounting, not zero-cost absence of all route accounting.",
            "- Cost values are the paper's action-cost accounting variables, not clinical cost, operational workload, or real-world use-cost measurements.",
            "- The 14B stronger-family rows and the 7B controller-baseline row extend scope coverage; they do not justify broader cross-family or transfer wording.",
        ]
    )
    return "\n".join(lines) + "\n"


def build_table4(claim_json: Path, route_downstream_json: Path) -> str:
    claim_payload = load_json(claim_json)
    claim_rows = {
        (row["left_label"], row["right_label"]): row
        for row in claim_payload["pairwise_comparisons"]
    }
    route_payload = load_json(route_downstream_json)
    route_rows = {
        (row["baseline"], row["guided"]): row["summary"]
        for row in route_payload["pairs"]
    }

    lines = [
        "# Table 4. Paired Statistical Analysis for Audited Open-Local Online Protocol Action-Cost Results",
        "",
        "| Backbone | Comparison | Delta Benchmark Accuracy | 95% CI | Delta Protocol Action-Cost | Protocol Action-Cost 95% CI | McNemar p | Paired N |",
        "| --- | --- | ---: | --- | ---: | --- | ---: | ---: |",
    ]

    for left, right, label in TABLE4_SIMPLE_PAIRS:
        row = claim_rows[(left, right)]
        lines.append(
            "| 7B | {label} | {delta_acc} | {acc_ci} | {delta_cost} | {cost_ci} | {pvalue} | {n} |".format(
                label=label,
                delta_acc=fmt_signed_delta(row["delta_accuracy"]),
                acc_ci=fmt_ci(row["delta_accuracy_ci95"]),
                delta_cost=fmt_signed_delta(row["delta_avg_total_cost"]),
                cost_ci=fmt_ci(row["delta_avg_total_cost_ci95"]),
                pvalue=fmt(row["mcnemar_exact_p"]),
                n=row["paired_cases"],
            )
        )

    for left, right, backbone, label in TABLE4_ROUTE_PAIRS:
        row = route_rows[(left, right)]
        lines.append(
            "| {backbone} | {label} | {delta_acc} | {acc_ci} | {delta_cost} | {cost_ci} | {pvalue} | {n} |".format(
                backbone=backbone,
                label=label,
                delta_acc=fmt_signed_delta(row["delta_accuracy"]),
                acc_ci=fmt_ci(row["delta_accuracy_ci95"]),
                delta_cost=fmt_signed_delta(row["delta_cost"]),
                cost_ci=fmt_ci(row["delta_cost_ci95"]),
                pvalue=fmt(row["mcnemar_exact_p"]),
                n=row["n"],
            )
        )

    lines.extend(
        [
            "",
            "## Notes",
            "",
            "- For rows written as `left -> right`, all deltas are computed as `right minus left`; positive accuracy favors the right-hand policy, and negative protocol action-cost means the right-hand policy is cheaper under the paper's action-cost accounting.",
            "- For every cited row here, the matched successful pool covers all `1,273` evaluation cases.",
            "- Confidence intervals and McNemar p-values are reconstructed from frozen source artifacts: the three 7B simple-family rows come from `local_open_qwen25_7b_claim_analysis.md`/`.json` (simple-family rows only; 10,000 resamples), and the five stronger-family route rows come from `route_downstream_outcome_audit_20260428.public.json` (`bootstrap_samples=5000`, with row-level `mcnemar_exact_p` values).",
            "- In the cited rows, pairing uses the full `1,273`-case pool for each audited comparison.",
            "- The stable main-paper conclusion is driven by audited in-lab protocol action-cost reduction across the stronger 7B/14B comparisons, not by statistically established benchmark-accuracy improvements, clinical cost measurement, route utility, or learned-guided route value; this accounting observation is separate from the completed negative route-top3 triad, where all paired cost deltas are zero.",
            "- The `route_prior_weight` family remains auxiliary frontier evidence and is outside the scope of this table.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Reconstruct Table 3 and Table 4 from frozen public-bridge artifacts.")
    parser.add_argument(
        "--artifact-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "artifacts",
        help="Directory containing the canonical frozen JSON artifacts.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "reconstructed",
        help="Directory to write reconstructed markdown tables.",
    )
    args = parser.parse_args()

    artifact_dir = args.artifact_dir
    output_dir = args.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)

    summary_json = artifact_dir / "local_open_qwen25_7b_experiment_summary.json"
    claim_json = artifact_dir / "local_open_qwen25_7b_claim_analysis.json"
    completed_json = artifact_dir / "completed_online_audit_20260420.json"
    route_downstream_json = artifact_dir / "route_downstream_outcome_audit_20260428.public.json"
    required = [summary_json, claim_json, completed_json, route_downstream_json]
    if any(not path.exists() for path in required):
        missing = [str(path) for path in required if not path.exists()]
        raise FileNotFoundError(f"Missing frozen artifacts: {missing}")

    (output_dir / "table3_online_summary.reconstructed.md").write_text(
        build_table3(summary_json, completed_json),
        encoding="utf-8",
    )
    (output_dir / "table4_paired_stats.reconstructed.md").write_text(
        build_table4(claim_json, route_downstream_json),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
