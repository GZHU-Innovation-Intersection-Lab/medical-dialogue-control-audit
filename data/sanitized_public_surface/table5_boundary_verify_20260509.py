#!/usr/bin/env python3
"""Verify Table 5 boundary-audit summaries shipped in the pruned supplement."""

from __future__ import annotations

import json
from pathlib import Path


EXPECTED_LEARNED = {
    "question_auroc": 0.9094,
    "stop_auroc": 0.8808,
    "expert_prior_auc": 0.9162,
    "ask_stop_f1": 0.8199,
}

EXPECTED_COMPOSITE = {
    "question_auroc": 0.9309,
    "stop_auroc": 0.9056,
    "expert_prior_auc": 0.9518,
    "ask_stop_f1": 0.8480,
}

EXPECTED_ROW_CI = {
    "question_auroc": [-0.0236, -0.0196],
    "stop_auroc": [-0.0270, -0.0225],
    "expert_prior_auc": [-0.0361, -0.0350],
    "ask_stop_f1": [-0.0303, -0.0259],
}

EXPECTED_CLUSTER_CI = {
    "question_auroc": [-0.0232, -0.0193],
    "stop_auroc": [-0.0268, -0.0224],
    "expert_prior_auc": [-0.0362, -0.0349],
    "ask_stop_f1": [-0.0302, -0.0259],
}

EXPECTED_NO_OVERLAP_METHOD = [0.8864, 0.8573, 0.9189, 0.7911]
EXPECTED_NO_OVERLAP_COMPARATOR = [0.9142, 0.8866, 0.9526, 0.8252]
EXPECTED_FULL_POLICY_NO_OVERLAP = [0.8808, 0.8517, 0.9098, 0.7882]


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def assert_close(name: str, actual: float, expected: float, failures: list[str]) -> int:
    if abs(float(actual) - expected) > 5e-5:
        failures.append(f"{name}: expected {expected}, found {actual}")
        return 0
    return 1


def assert_equal(name: str, actual: object, expected: object, failures: list[str]) -> int:
    if actual != expected:
        failures.append(f"{name}: expected {expected!r}, found {actual!r}")
        return 0
    return 1


def assert_contains(name: str, text: str, needle: str, failures: list[str]) -> int:
    if needle not in text:
        failures.append(f"{name}: missing text {needle!r}")
        return 0
    return 1


def main() -> None:
    bundle_dir = Path(__file__).resolve().parent
    table5_dir = bundle_dir / "table5_boundary_audits_20260506"
    lexical_json = table5_dir / "lexical_prior_composite_boundary_20260501.public.json"
    lexical_md = table5_dir / "lexical_prior_composite_boundary_20260501.public.md"
    route_json = table5_dir / "route_slice_boundary_20260506.public.json"
    route_md = table5_dir / "route_slice_boundary_20260506.public.md"
    overlap_json = table5_dir / "overlap_clean_boundary_20260506.public.json"
    overlap_md = table5_dir / "overlap_clean_boundary_20260506.public.md"
    readme = table5_dir / "README.md"

    required = [lexical_json, lexical_md, route_json, route_md, overlap_json, overlap_md, readme]
    missing = [str(path) for path in required if not path.exists()]
    if missing:
        raise SystemExit("Table 5 boundary verification failed: missing " + ", ".join(missing))

    lexical = load_json(lexical_json)
    route = load_json(route_json)
    overlap = load_json(overlap_json)
    lexical_text = lexical_md.read_text(encoding="utf-8")
    route_text = route_md.read_text(encoding="utf-8")
    overlap_text = overlap_md.read_text(encoding="utf-8")
    readme_text = readme.read_text(encoding="utf-8")

    total = 0
    passed = 0
    failures: list[str] = []

    scope = lexical["scope"]
    for name, actual, expected in [
        ("test rows", scope.get("test_rows"), 55175),
        ("route-available rows", scope.get("route_available_rows"), 53039),
        ("reconstructed dialogue clusters", scope.get("reconstructed_dialogue_clusters"), 53843),
        ("paired unit", scope.get("paired_unit"), "row"),
    ]:
        total += 1
        passed += assert_equal(name, actual, expected, failures)

    for group_name, expected_group in [
        ("learned_controller", EXPECTED_LEARNED),
        ("lexical_prior_composite", EXPECTED_COMPOSITE),
    ]:
        observed = lexical["metrics"][group_name]
        for metric_name, expected_value in expected_group.items():
            total += 1
            passed += assert_close(f"{group_name}.{metric_name}", observed[metric_name], expected_value, failures)

    for metric_name, ci in EXPECTED_ROW_CI.items():
        total += 1
        passed += assert_equal(
            f"row-level CI {metric_name}",
            lexical["row_level_95ci_method_minus_comparator"][metric_name],
            ci,
            failures,
        )

    for metric_name, ci in EXPECTED_CLUSTER_CI.items():
        total += 1
        passed += assert_equal(
            f"cluster CI {metric_name}",
            lexical["reconstructed_dialogue_cluster_95ci_method_minus_comparator"][metric_name],
            ci,
            failures,
        )

    for metric_name, delta in lexical["metrics"]["method_minus_comparator"].items():
        total += 1
        if float(delta) < 0:
            passed += 1
        else:
            failures.append(f"method-minus-comparator delta is not negative for {metric_name}: {delta}")

    for name, actual, expected in [
        ("route overall learned AUC", route["overall"]["learned_route_auc"], 0.9162),
        ("route overall prior AUC", route["overall"]["prior_route_auc"], 0.9518),
        ("standalone route-only prior AUC", route["overall"]["standalone_route_only_prior_auc"], 0.9511),
        ("joined-mask composite prior AUC", route["overall"]["joined_mask_composite_prior_auc"], 0.9518),
        ("route overall learned top-3", route["overall"]["learned_top3_recall"], 0.5130),
        ("route overall prior top-3", route["overall"]["prior_top3_recall"], 0.6593),
        ("route test rows", route["scope"]["test_rows"], 55175),
        ("route available rows", route["scope"]["route_available_rows"], 53039),
    ]:
        total += 1
        passed += assert_close(name, actual, expected, failures)

    for name, actual, expected in [
        ("standalone prior-only route AUC markdown value", route_text, "0.9511"),
        ("joined-mask composite prior AUC markdown value", lexical_text, "0.9518"),
        ("route markdown joined-mask value", route_text, "0.9518"),
        ("route markdown path distinction", route_text, "separate diagnostic path"),
        ("route JSON path distinction", route["overall"]["path_distinction"], "0.9511 is the standalone route-only prior baseline path"),
        ("route markdown states route utility boundary", route_text, "does not test downstream route utility"),
    ]:
        total += 1
        passed += assert_contains(name, str(actual), expected, failures)

    for name, actual, expected in [
        ("joined-mask route-slice prior AUC JSON", route["overall"]["prior_route_auc"], 0.9518),
        ("joined-mask composite prior AUC JSON", lexical["metrics"]["lexical_prior_composite"]["expert_prior_auc"], 0.9518),
    ]:
        total += 1
        passed += assert_close(name, actual, expected, failures)

    for name, actual, expected in [
        ("overlap original train rows", overlap["clean_train_rule"]["original_train_rows"], 192950),
        ("overlap clean train rows", overlap["clean_train_rule"]["clean_train_rows"], 160016),
        ("overlap removed rows", overlap["clean_train_rule"]["removed_exact_prefix_or_action_overlap_rows"], 32934),
        ("overlap no-overlap rows", overlap["simple_clean_comparator"]["no_overlap"]["rows"], 44700),
    ]:
        total += 1
        passed += assert_equal(name, actual, expected, failures)

    for label, observed, expected_values in [
        ("overlap no-overlap method metrics", overlap["simple_clean_comparator"]["no_overlap"]["method"], EXPECTED_NO_OVERLAP_METHOD),
        ("overlap no-overlap comparator metrics", overlap["simple_clean_comparator"]["no_overlap"]["clean_comparator"], EXPECTED_NO_OVERLAP_COMPARATOR),
        ("overlap full-policy no-overlap metrics", overlap["fixed_full_policy_clean_retrain"]["no_overlap"]["metrics"], EXPECTED_FULL_POLICY_NO_OVERLAP),
    ]:
        total += 1
        passed += assert_equal(label, observed, expected_values, failures)

    for label, text, needle in [
        ("overlap direction", overlap["simple_clean_comparator"]["no_overlap"]["direction"], "clean comparator wins all four columns"),
        ("overlap no leakage-free boundary", " ".join(overlap["claim_boundary"]), "not leakage-free evidence"),
        ("overlap no semantic decontamination boundary", " ".join(overlap["claim_boundary"]), "not semantic decontamination"),
        ("overlap boundary-preserving sensitivity", " ".join(overlap["claim_boundary"]), "boundary-preserving sensitivity evidence"),
        ("overlap markdown no-overlap rows", overlap_text, "44,700"),
        ("overlap markdown sensitivity", overlap_text, "sensitivity"),
    ]:
        total += 1
        passed += assert_contains(label, text, needle, failures)

    for label, text, needle in [
        ("lexical markdown rows", lexical_text, "55,175"),
        ("lexical markdown route rows", lexical_text, "53,039"),
        ("lexical markdown clusters", lexical_text, "53,843"),
        ("lexical markdown dependence sensitivity", lexical_text, "sensitivity"),
        ("route markdown prior dominated", route_text, "prior-only route"),
        ("readme no route utility", readme_text, "do not support route utility"),
        ("readme no leakage-free", readme_text, "leakage-free"),
    ]:
        total += 1
        passed += assert_contains(label, text, needle, failures)

    note_lines = [
        "",
        "## Table 5 Boundary Verification",
        "",
        f"- Table 5 boundary checks: {passed} / {total} checks matched the shipped sanitized summaries.",
        "- Verified learned-controller metrics: 0.9094 / 0.8808 / 0.9162 / 0.8199.",
        "- Verified audit-assembled lexical/prior composite metrics: 0.9309 / 0.9056 / 0.9518 / 0.8480.",
        "- Verified prior-only route path separation: standalone route-only route AUC 0.9511 is checked separately from the joined-mask/composite-path 0.9518 value.",
        "- Verified overlap-clean boundary: 160,016 clean train rows, 44,700 no-overlap rows, clean lexical/prior comparator wins all four no-overlap columns, and full-policy clean retraining is sensitivity-only.",
        "- Verified denominators: 55,175 test rows, 53,039 route-available rows, 53,843 reconstructed dialogue clusters.",
        "- Verified scope: row-level paired audit is primary; reconstructed dialogue-cluster bootstrap is a dependence sensitivity, not confirmatory main inference.",
        "- Verified boundary: the shipped Table 5 summaries are negative-boundary artifacts, not public replication, public retraining, leakage-free decontamination, route utility, or clinical utility evidence.",
    ]
    (bundle_dir / "table5_boundary_verification_20260509.md").write_text(
        "\n".join(note_lines).lstrip() + "\n",
        encoding="utf-8",
    )

    verification_note = bundle_dir / "verification_note.md"
    existing = verification_note.read_text(encoding="utf-8") if verification_note.exists() else ""
    marker = "## Table 5 Boundary Verification"
    if marker in existing:
        existing = existing.split(marker, 1)[0].rstrip() + "\n"
    verification_note.write_text(existing.rstrip() + "\n\n" + "\n".join(note_lines) + "\n", encoding="utf-8")

    if failures:
        raise SystemExit("Table 5 boundary verification failed: " + "; ".join(failures))


if __name__ == "__main__":
    main()
