#!/usr/bin/env python3
"""Reproduce and verify the OrbitNote capstone from aggregate CSV data."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
from pathlib import Path
from statistics import NormalDist
from typing import Any, Dict, List, Mapping, Tuple


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "docs" / "tutorials" / "data" / "capstone-experiment.csv"
MANIFEST_PATH = (
    ROOT
    / "docs"
    / "tutorials"
    / "data"
    / "capstone-evidence-manifest.json"
)

AGGREGATE_REPRODUCTION = "AGGREGATE_REPRODUCTION"
CASE_ASSERTION = "CASE_ASSERTION"
EXPECTED_QA_IDS = {
    "assignment_uniqueness",
    "variant_stability",
    "temporal_ordering",
    "eligibility_exclusions",
    "event_dedup",
    "template_exclusion",
    "version_allowlist",
    "outcome_maturity",
    "aggregate_reconciliation",
    "source_completeness",
}
EXPECTED_GOVERNANCE_DOMAINS = {
    "privacy",
    "ethics",
    "security",
    "fairness",
    "accessibility",
    "reversibility",
}
EXPECTED_QA_CONTRACT_SHA256 = {
    "assignment_uniqueness": (
        "2fd1227b4601db82cb4780fd7db27f256c380c2e4288c34e552de86a62ea8b3a"
    ),
    "variant_stability": (
        "1ff32ae5e7690361c48fb0c80e6b253a4373faad916f9f3edf460e91132fc0cf"
    ),
    "temporal_ordering": (
        "333e8dad1b27989f4884df5ed51de3605ab806d3da167aa446ed5f17c36a052e"
    ),
    "eligibility_exclusions": (
        "88ed5b8960c45fa734277326aebaf3289a3f8a2bfd570afb25f03e9061310515"
    ),
    "event_dedup": (
        "5bde86d1b9fe8f211a4b0d29833adec59b0646beb9fb03b0947afd707f737586"
    ),
    "template_exclusion": (
        "8f7c7c44af4d497a12a92b67157afee9f381ae5b0b64b87dc861b7c8ce6b48f9"
    ),
    "version_allowlist": (
        "b05c1aba23f6344c5645d3d28c9a6dbf989a7065763ac03e108c69588e42fe70"
    ),
    "outcome_maturity": (
        "cfa595ac1000a051a8baa794c9b0697fb1a0fe2386d1404c8ebb4202f13fd874"
    ),
    "aggregate_reconciliation": (
        "cfddc7d1d636db7ae968d3f66b4dc80cc629565184aea41f9d698c85c3912c0b"
    ),
    "source_completeness": (
        "833d70cdc5e5356c350fa22a07658f969d48c4a613452f02697dde6271dad345"
    ),
}
EXPECTED_GOVERNANCE_CONTRACT_SHA256 = {
    "privacy": (
        "fa2096d4903c4a08ca87ceb8c3a998fb5da03e9deb4e61c5f6a0f7958c15a10a"
    ),
    "ethics": (
        "991ff27dfd0792ba1a15748dab27f2117ba45ac1f5338c7d104a4771a37728f4"
    ),
    "security": (
        "3c511bb295cd2de6edeffbf43a220c721c9bdab325c970b3a4ceb7ac90e2598a"
    ),
    "fairness": (
        "69ea8f60b0d382100c0d606b5d0247969adb301c485b6adfcb602cba356e6edd"
    ),
    "accessibility": (
        "171e6e9f505dd56317c8717ba1ec694146bfe76a4b6987d870b44dd37f339315"
    ),
    "reversibility": (
        "07c26da2271086db3184de2c50ce0cb67bdc4286011f59231d2476c2462ad716"
    ),
}
EXPECTED_APPLICABILITY = {
    "fixed_ab": ("APPLICABLE", True),
    "triggered": ("NOT_APPLICABLE", False),
    "survival": ("NOT_APPLICABLE", False),
    "cuped": ("NOT_APPLICABLE", False),
    "sequential": ("NOT_APPLICABLE", False),
    "bayesian": ("NOT_APPLICABLE", False),
    "hte": ("NOT_APPLICABLE", False),
    "interference": ("NOT_APPLICABLE", False),
    "interleaving": ("NOT_APPLICABLE", False),
    "bandit": ("NOT_APPLICABLE", False),
    "quasi": ("NOT_APPLICABLE", False),
    "fractional_factorial": ("NOT_APPLICABLE", False),
}
EXPECTED_APPLICABILITY_CONTRACT_SHA256 = {
    "fixed_ab": (
        "e377794ddf6717e9ac40be8846d178bd6c4e0b8036863bb3b2bbc50bb5fa9289"
    ),
    "triggered": (
        "034f060419bdfdefebd4f930e5c5f2da967e39e0b7c13b6a0b79d16c94dee86b"
    ),
    "survival": (
        "016042608daf45a57c92f18b2b286ef465bdfa21dc974515bcb8d00f9d6430b2"
    ),
    "cuped": (
        "cf6fa9dc338195766fdbe79c5fb83fdb645bc5f87d5b30585c9962b68192b460"
    ),
    "sequential": (
        "bb4387020eb050d2f1808e52f05003b47489836e3a8e5c28c583bf2d991c1e9d"
    ),
    "bayesian": (
        "c35999eec6d344c4c33c7f47f89572c419556ff15c33e5d7e413bd5148a86893"
    ),
    "hte": (
        "328ba1543ed8ac2b617ff4a9ea299df947d3f7802d7e659451195cc730426b58"
    ),
    "interference": (
        "4e146dd774ce8062764334ac8b409a1889268ef5d011ea413f6b1fe3c32204eb"
    ),
    "interleaving": (
        "7f1bba6698d0dab597f299b73c01fea63f5ecc16ad53f4997dc66eb0e392a763"
    ),
    "bandit": (
        "cb62dad737a678bf5ccf215db0aa00e597d2405290e3d00410cdbf352b198d0a"
    ),
    "quasi": (
        "261aa42c26311089c51b7df315c829242dcfbee9be36847ffface1a68820805a"
    ),
    "fractional_factorial": (
        "ae07abbaf569420f65cd28e8d91961b440d54813a2eb9e2eeeeee0a570d09947"
    ),
}
EXPECTED_CASE_ID = "orbitnote_onboarding_starter_map_v1"
EXPECTED_AGGREGATE_SHA256 = (
    "d626e654d3176e5602d5872682d90f1183b1a237bb308679c4bfadbfdef80c50"
)
EXPECTED_AGGREGATE_SOURCE_SHA256 = (
    "27cc8ac165df2425fea3bcf43d42dd37e1a0075397726b929c5e3ccddec6300d"
)
EXPECTED_EVIDENCE_BOUNDARY = {
    "aggregate_reproduction": (
        "AGGREGATE_REPRODUCTION verifies only the checked-in aggregate CSV "
        "hash and the statistics recomputed from that CSV."
    ),
    "case_assertion": (
        "CASE_ASSERTION is an explicit premise of this fictional worked case. "
        "It is not production evidence and does not prove source truth, "
        "unit-level behavior, or completeness."
    ),
    "proves_production_truth": False,
    "proves_unit_level_completeness": False,
}
EXPECTED_VERSION_LINEAGE_CONTRACT = {
    "result": "PASS",
    "verification_mode": CASE_ASSERTION,
    "inventory_snapshot_id": "orbitnote-version-inventory-2026-07-23",
    "inventory_snapshot_version": "v1",
    "checked_at": "2026-07-23T00:00:00Z",
    "assignment_contract_version": "assignment-contract/v3",
    "allocator_version": "allocator/2026.07.20",
    "configuration_contract_version": "starter-map-config/v4",
    "treatment_build_version": "starter-map-web/2026.07.22.1",
    "event_schema_versions": {
        "assignment": "experiment-assignment/v2",
        "exposure": "starter-map-render/v3",
        "outcome": "activation-d7/v5",
    },
    "metric_definition_version": "activation-and-guardrails/v7",
    "analysis_query_version": "orbitnote-capstone-query/v1",
    "data_snapshot_sha256": EXPECTED_AGGREGATE_SHA256,
    "join_contract_version": "assignment-exposure-outcome-join/v3",
    "expected_version_allowlist": {
        "assignment_contract": "assignment-contract/v3",
        "allocator": "allocator/2026.07.20",
        "configuration_contract": "starter-map-config/v4",
        "treatment_build": "starter-map-web/2026.07.22.1",
        "assignment_event_schema": "experiment-assignment/v2",
        "exposure_event_schema": "starter-map-render/v3",
        "outcome_event_schema": "activation-d7/v5",
        "metric_definition": "activation-and-guardrails/v7",
        "analysis_query": "orbitnote-capstone-query/v1",
        "join_contract": "assignment-exposure-outcome-join/v3",
    },
    "compatibility_result": "PASS",
    "drift_decision": "NO_UNRESOLVED_DRIFT",
    "owner": "orbitnote-data-lineage-owner",
    "evidence_ref": "case-assertion://orbitnote/lineage/version-inventory",
    "limitation": (
        "The complete version inventory is a fictional worked-case premise; "
        "no production registry export or unit-level lineage trace is "
        "included."
    ),
}
EXPECTED_PLATFORM_CONTEXT_REVIEW = {
    "result": "PASS",
    "verification_mode": CASE_ASSERTION,
    "registry_snapshot_id": "orbitnote-experiment-registry-2026-07-23",
    "registry_snapshot_version": "v1",
    "checked_at": "2026-07-23T00:00:00Z",
    "concurrent_experiment_ids": [],
    "namespace": "onboarding",
    "layer": "starter-map",
    "randomization_unit": "stable logged-in user_id",
    "shared_surfaces": ["web/onboarding/starter-map"],
    "shared_resources": ["assignment-namespace/onboarding"],
    "overlap_decision": "NO_CONCURRENT_EXPERIMENTS",
    "interaction_action": (
        "HOLD if the registry snapshot, namespace isolation, shared-surface "
        "inventory, or interaction assessment cannot be reconstructed."
    ),
    "owner": "orbitnote-experiment-platform-owner",
    "evidence_ref": "case-assertion://orbitnote/platform/concurrency-review",
    "limitation": (
        "The registry snapshot and no-overlap conclusion are fictional "
        "worked-case premises; no production registry export is included."
    ),
}
EXPECTED_CLAIM_APPLICABILITY_LEDGER = {
    "record_id": "orbitnote-claim-applicability-2026-07-23-v1",
    "result": "PASS",
    "verification_mode": CASE_ASSERTION,
    "ledger_snapshot_id": "orbitnote-claim-ledger-2026-07-23",
    "ledger_snapshot_version": "v1",
    "checked_at": "2026-07-23T00:00:00Z",
    "claim_id": "orbitnote-starter-map-d7-activation-v1",
    "claim_text": (
        "For eligible new personal Web users, Starter Map build "
        "starter-map-web/2026.07.22.1 improves D7 activation and passes the "
        "three preregistered short-term guardrails in the fixed worked case."
    ),
    "claim_status": "active",
    "review_by": "2026-10-23T00:00:00Z",
    "replication_status": "REQUIRED_BEFORE_SCOPE_EXPANSION",
    "supersession_invalidation_policy": (
        "Mark superseded when a reviewed replacement claim is approved; mark "
        "invalidated on unresolved lineage, QA, governance, or contradictory "
        "replication evidence."
    ),
    "dimensions": {
        "population": {
            "supported_scope": (
                "new personal Web users with a stable logged-in user_id"
            ),
            "excluded_scope": (
                "team users, employees, QA accounts, bots, and duplicate "
                "accounts"
            ),
            "evidence_and_version": (
                "eligibility contract orbitnote-eligibility/v3"
            ),
            "residual_action_and_owner": (
                "experiment owner must rerun before expanding eligibility"
            ),
        },
        "product_surface": {
            "supported_scope": "OrbitNote Web onboarding Starter Map",
            "excluded_scope": "mobile applications and team onboarding",
            "evidence_and_version": (
                "surface inventory orbitnote-web-onboarding/v2"
            ),
            "residual_action_and_owner": (
                "product owner must commission a surface-specific experiment"
            ),
        },
        "context": {
            "supported_scope": (
                "English-language personal Web onboarding in the worked-case "
                "locale"
            ),
            "excluded_scope": (
                "other locales, devices, and collaborative contexts"
            ),
            "evidence_and_version": "context registry orbitnote-context/v1",
            "residual_action_and_owner": (
                "localization owner must validate each added locale"
            ),
        },
        "treatment_version": {
            "supported_scope": "starter-map-web/2026.07.22.1",
            "excluded_scope": "all other Starter Map builds or configurations",
            "evidence_and_version": (
                "treatment artifact manifest starter-map-web/2026.07.22.1"
            ),
            "residual_action_and_owner": (
                "release owner must revalidate any behavior-changing build"
            ),
        },
        "outcome_window": {
            "supported_scope": (
                "D7 activation and the three preregistered short-term "
                "guardrails after 168 hours of maturity"
            ),
            "excluded_scope": (
                "long-term retention, delayed harms, and immature cohorts"
            ),
            "evidence_and_version": (
                "metric definitions activation-and-guardrails/v7"
            ),
            "residual_action_and_owner": (
                "metrics owner must run a separately powered long-term study"
            ),
        },
        "decision_claim": {
            "supported_scope": (
                "the fixed worked-case D7 activation recommendation with "
                "account deletion, editor error, and support contact "
                "guardrails"
            ),
            "excluded_scope": (
                "production truth, universal rollout safety, causal long-term "
                "retention, and any unmeasured outcome"
            ),
            "evidence_and_version": (
                "aggregate reproduction plus CASE_ASSERTION manifest v2.0.0"
            ),
            "residual_action_and_owner": (
                "decision owner must HOLD outside the supported claim scope"
            ),
        },
    },
    "owner": "orbitnote-decision-owner",
    "evidence_ref": "case-assertion://orbitnote/claims/starter-map-d7",
    "limitation": (
        "This ledger row governs only the fictional worked case and does not "
        "prove production truth or support excluded populations, surfaces, "
        "contexts, versions, windows, or claims."
    ),
}
EXPECTED_SECURITY_HARD_STOP_CONTRACT = {
    "result": "PASS",
    "verification_mode": CASE_ASSERTION,
    "signal": (
        "unauthorized assignment/config change or privileged-access anomaly"
    ),
    "unacceptable_threshold": (
        "any confirmed unauthorized change or access affecting assignment, "
        "treatment delivery, telemetry, or rollback controls"
    ),
    "controls": (
        "signed configuration allowlist, least-privilege access, append-only "
        "audit events, and continuous authorization monitoring"
    ),
    "owner": "orbitnote-security-incident-commander",
    "stop_new_exposure_action": (
        "freeze new Starter Map assignments and disable treatment exposure "
        "immediately"
    ),
    "rollback_target": (
        "restore control onboarding for every eligible new user"
    ),
    "rollback_path_and_authority": (
        "the security incident commander invokes the independently operable "
        "server-side kill switch; the release owner verifies control "
        "restoration"
    ),
    "rollback_readiness": {
        "result": "PASS",
        "verification_mode": CASE_ASSERTION,
        "evidence_ref": (
            "case-assertion://orbitnote/security/rollback-readiness-drill"
        ),
        "limitation": (
            "The rollback drill is a fictional worked-case premise; no "
            "production drill trace is included."
        ),
    },
    "checked_at": "2026-07-23T00:00:00Z",
    "evidence_ref": "case-assertion://orbitnote/security/hard-stop-contract",
    "limitation": (
        "The controls, stop authority, kill switch, and rollback path are "
        "fictional worked-case premises; no production drill is included."
    ),
}

EXPECTED_COLUMNS = [
    "metric_id",
    "metric_name",
    "role",
    "control_events",
    "control_units",
    "treatment_events",
    "treatment_units",
    "planning_baseline_rate",
    "planning_mde_pp",
    "alpha",
    "power",
    "interval_method",
    "confidence_level",
    "decision_threshold_pp",
    "expected_statistic",
    "expected_control_rate_pct",
    "expected_treatment_rate_pct",
    "expected_diff_pp",
    "expected_ci_low_pp",
    "expected_ci_high_pp",
    "expected_p_value",
]

ROW_CONTRACT_FIELDS = tuple(EXPECTED_COLUMNS[1:])
EXPECTED_ROW_CONTRACT: Mapping[str, Tuple[str, ...]] = {
    "assignment": (
        "隨機指派數", "srm", "6635", "", "6565", "", "", "", "", "", "",
        "", "", "0.371212", "", "", "", "", "", "0.542344",
    ),
    "exposure": (
        "成功曝露率", "diagnostic", "6410", "6635", "6336", "6565", "", "",
        "", "", "wald", "0.95", "", "", "96.608892", "96.511805",
        "-0.097087", "-0.718912", "0.524738", "0.759594",
    ),
    "activation_7d": (
        "七日啟用率", "primary", "1327", "6635", "1477", "6565", "0.20",
        "2.00", "0.05", "0.80", "wald", "0.95", "1.00", "",
        "20.000000", "22.498096", "2.498096", "1.102879", "3.893313",
        "0.000449",
    ),
    "first_session_note": (
        "首次工作階段產出率", "secondary", "2521", "6635", "2954", "6565",
        "", "", "", "", "wald", "0.95", "", "", "37.995479",
        "44.996192", "7.000713", "5.323754", "8.677673", "0.000000",
    ),
    "retained_author_d14": (
        "D14 留存作者率", "secondary", "995", "6635", "1064", "6565", "",
        "", "", "", "wald", "0.95", "", "", "14.996232", "16.207159",
        "1.210927", "-0.027088", "2.448942", "0.055228",
    ),
    "account_deletion_7d": (
        "七日帳號刪除率", "guardrail", "80", "6635", "82", "6565", "0.012",
        "", "0.05", "0.80", "newcombe", "0.90", "0.50", "", "1.205727",
        "1.249048", "0.043321", "-0.273969", "0.361521", "0.821197",
    ),
    "editor_error_user": (
        "編輯器錯誤使用者率", "guardrail", "33", "6635", "35", "6565",
        "0.005", "", "0.05", "0.80", "newcombe", "0.90", "0.40", "",
        "0.497362", "0.533130", "0.035768", "-0.172487", "0.245418",
        "0.774144",
    ),
    "support_contact_7d": (
        "七日客服聯絡率", "guardrail", "100", "6635", "103", "6565",
        "0.015", "", "0.05", "0.80", "newcombe", "0.90", "0.60", "",
        "1.507159", "1.568926", "0.061767", "-0.292296", "0.416790",
        "0.773105",
    ),
}

EXPECTED_MANIFEST_KEYS = {
    "schema_version",
    "case_id",
    "evidence_scope",
    "evidence_boundary",
    "aggregate_source",
    "data_quality_premises",
    "version_lineage_contract",
    "platform_context_review",
    "claim_applicability_ledger",
    "governance_reviews",
    "applicability_ledger",
}
EXPECTED_AGGREGATE_SOURCE_KEYS = {
    "path",
    "sha256",
    "verification_mode",
    "limitation",
}
EXPECTED_QA_KEYS = {
    "id",
    "result",
    "verification_mode",
    "evidence_ref",
    "owner",
    "checked_at",
    "limitation",
}
EXPECTED_GOVERNANCE_KEYS = {
    "domain",
    "result",
    "veto",
    "verification_mode",
    "owner",
    "reviewer",
    "reviewer_independent",
    "checked_at",
    "rationale",
    "evidence_ref",
    "limitation",
}
EXPECTED_SECURITY_GOVERNANCE_KEYS = EXPECTED_GOVERNANCE_KEYS | {
    "hard_stop_contract",
}
EXPECTED_REVERSIBILITY_KEYS = EXPECTED_GOVERNANCE_KEYS | {
    "rollout_readiness",
    "rollback_readiness",
}
EXPECTED_READINESS_KEYS = {
    "result",
    "verification_mode",
    "evidence_ref",
    "limitation",
}
EXPECTED_APPLICABILITY_KEYS = {
    "method_id",
    "status",
    "selected",
    "verification_mode",
    "rationale",
    "evidence_or_assumption",
}

EXPECTED_DECISION = "SHIP_B"
EXPECTED_REQUIRED_PER_ARM = 6510
EXPECTED_GUARDRAIL_REQUIRED_PER_ARM = {
    "account_deletion_7d": 5865,
    "editor_error_user": 3845,
    "support_contact_7d": 5075,
}
EXPECTED_PRIMARY_ALPHA_CRITICAL_SCALE_PP = 1.399252
SRM_ALPHA = 0.001
DISPLAY_TOLERANCE = 0.00000051
STATISTICAL_GATE_NAMES = (
    "sample_size",
    "srm",
    "primary",
    "guardrails",
)
REVERSIBILITY_READINESS_NAMES = (
    "rollout_readiness",
    "rollback_readiness",
)
GATE_ALGEBRA_SELF_TEST_MARKER = "CAPSTONE_GATE_ALGEBRA_SELF_TEST_V1"


def require_nonempty_string(
    item: Mapping[str, Any], field: str, context: str
) -> str:
    value = item.get(field)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{context} 缺少非空字串欄位 {field}")
    return value


def require_exact_keys(
    item: Mapping[str, Any], expected: set[str], context: str
) -> None:
    actual = set(item)
    if actual != expected:
        raise ValueError(
            f"{context} keys 漂移："
            f"missing={sorted(expected - actual)}, "
            f"extra={sorted(actual - expected)}"
        )


def indexed_by(
    items: Any, key: str, context: str
) -> Dict[str, Mapping[str, Any]]:
    if not isinstance(items, list):
        raise ValueError(f"{context} 必須是陣列")
    indexed: Dict[str, Mapping[str, Any]] = {}
    for index, item in enumerate(items):
        if not isinstance(item, dict):
            raise ValueError(f"{context}[{index}] 必須是物件")
        item_id = require_nonempty_string(item, key, f"{context}[{index}]")
        if item_id in indexed:
            raise ValueError(f"{context} 重複 {key}：{item_id}")
        indexed[item_id] = item
    return indexed


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()


def canonical_json_sha256(value: Any) -> str:
    encoded = json.dumps(
        value,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def reject_duplicate_json_keys(
    pairs: List[Tuple[str, Any]],
) -> Dict[str, Any]:
    result: Dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Capstone evidence manifest JSON key 重複：{key}")
        result[key] = value
    return result


def reject_nonfinite_json(value: str) -> None:
    raise ValueError(f"Capstone evidence manifest 不允許非有限數值：{value}")


def load_evidence_manifest() -> Dict[str, Any]:
    with MANIFEST_PATH.open(encoding="utf-8") as handle:
        manifest = json.load(
            handle,
            object_pairs_hook=reject_duplicate_json_keys,
            parse_constant=reject_nonfinite_json,
        )
    if not isinstance(manifest, dict):
        raise ValueError("Capstone evidence manifest 根節點必須是物件")
    require_exact_keys(
        manifest, EXPECTED_MANIFEST_KEYS, "Capstone evidence manifest"
    )
    if manifest.get("schema_version") != "2.0.0":
        raise ValueError("Capstone evidence manifest schema_version 必須是 2.0.0")
    if manifest.get("case_id") != EXPECTED_CASE_ID:
        raise ValueError(
            "Capstone evidence manifest case_id 漂移："
            f"expected={EXPECTED_CASE_ID}, actual={manifest.get('case_id')}"
        )
    if manifest.get("evidence_scope") != "fixed_aggregate_fixture":
        raise ValueError(
            "Capstone evidence manifest evidence_scope 必須是 "
            "fixed_aggregate_fixture"
        )

    boundary = manifest.get("evidence_boundary")
    if not isinstance(boundary, dict):
        raise ValueError("manifest.evidence_boundary 必須是物件")
    boundary_flags_are_false = all(
        type(boundary.get(field)) is bool
        and boundary.get(field) is False
        for field in (
            "proves_production_truth",
            "proves_unit_level_completeness",
        )
    )
    if (
        boundary != EXPECTED_EVIDENCE_BOUNDARY
        or not boundary_flags_are_false
    ):
        raise ValueError(
            "manifest.evidence_boundary 漂移；必須逐欄符合 canonical "
            "boundary，且 proves_production_truth 與 "
            "proves_unit_level_completeness 都必須是 false"
        )

    aggregate_source = manifest.get("aggregate_source")
    if not isinstance(aggregate_source, dict):
        raise ValueError("manifest.aggregate_source 必須是物件")
    require_exact_keys(
        aggregate_source,
        EXPECTED_AGGREGATE_SOURCE_KEYS,
        "manifest.aggregate_source",
    )
    if (
        canonical_json_sha256(aggregate_source)
        != EXPECTED_AGGREGATE_SOURCE_SHA256
    ):
        raise ValueError(
            "manifest.aggregate_source metadata 漂移；必須逐欄符合 "
            "canonical aggregate source，且 limitation 不得反轉 "
            "production evidence boundary"
        )
    expected_relative_path = DATA_PATH.relative_to(ROOT).as_posix()
    if aggregate_source.get("path") != expected_relative_path:
        raise ValueError(
            "manifest aggregate_source.path 漂移："
            f"expected={expected_relative_path}, "
            f"actual={aggregate_source.get('path')}"
        )
    if aggregate_source.get("verification_mode") != AGGREGATE_REPRODUCTION:
        raise ValueError(
            "manifest aggregate_source.verification_mode 必須是 "
            f"{AGGREGATE_REPRODUCTION}"
        )
    expected_hash = require_nonempty_string(
        aggregate_source, "sha256", "manifest.aggregate_source"
    )
    if expected_hash != EXPECTED_AGGREGATE_SHA256:
        raise ValueError(
            "Capstone aggregate CSV canonical sha256 漂移："
            f"expected={EXPECTED_AGGREGATE_SHA256}, actual={expected_hash}"
        )
    actual_hash = file_sha256(DATA_PATH)
    if actual_hash != expected_hash:
        raise ValueError(
            "Capstone aggregate CSV sha256 與 manifest 不符："
            f"expected={expected_hash}, actual={actual_hash}"
        )
    require_nonempty_string(
        aggregate_source, "limitation", "manifest.aggregate_source"
    )

    qa_items = indexed_by(
        manifest.get("data_quality_premises"),
        "id",
        "manifest.data_quality_premises",
    )
    if set(qa_items) != EXPECTED_QA_IDS:
        raise ValueError(
            "manifest QA IDs 漂移："
            f"missing={sorted(EXPECTED_QA_IDS - set(qa_items))}, "
            f"extra={sorted(set(qa_items) - EXPECTED_QA_IDS)}"
        )
    for qa_id, item in qa_items.items():
        context = f"manifest.data_quality_premises[{qa_id}]"
        require_exact_keys(item, EXPECTED_QA_KEYS, context)
        expected_item_hash = EXPECTED_QA_CONTRACT_SHA256.get(qa_id)
        if (
            expected_item_hash is None
            or canonical_json_sha256(item) != expected_item_hash
        ):
            raise ValueError(
                f"{context} metadata 漂移；result、mode、evidence_ref、"
                "owner、checked_at 與 limitation 必須逐欄符合 "
                "canonical CASE_ASSERTION"
            )
        if item.get("result") not in {"PASS", "FAIL"}:
            raise ValueError(f"{context}.result 必須是 PASS 或 FAIL")
        if item.get("verification_mode") != CASE_ASSERTION:
            raise ValueError(
                f"{context}.verification_mode 必須是 {CASE_ASSERTION}"
            )
        for field in (
            "evidence_ref",
            "owner",
            "checked_at",
            "limitation",
        ):
            require_nonempty_string(item, field, context)

    version_lineage_contract = manifest.get("version_lineage_contract")
    if not isinstance(version_lineage_contract, dict):
        raise ValueError("manifest.version_lineage_contract 必須是物件")
    if version_lineage_contract != EXPECTED_VERSION_LINEAGE_CONTRACT:
        raise ValueError(
            "manifest.version_lineage_contract 漂移；必須逐欄符合 "
            "canonical CASE_ASSERTION，所有 observed/expected versions "
            "必須相容，且不得以 N/A 或 UNKNOWN 取代 inventory"
        )

    platform_context_review = manifest.get("platform_context_review")
    if not isinstance(platform_context_review, dict):
        raise ValueError("manifest.platform_context_review 必須是物件")
    if platform_context_review != EXPECTED_PLATFORM_CONTEXT_REVIEW:
        raise ValueError(
            "manifest.platform_context_review 漂移；必須逐欄符合 "
            "canonical CASE_ASSERTION，且不得以 N/A 或 UNKNOWN "
            "取代併發實驗盤點"
        )

    claim_applicability_ledger = manifest.get(
        "claim_applicability_ledger"
    )
    if not isinstance(claim_applicability_ledger, dict):
        raise ValueError("manifest.claim_applicability_ledger 必須是物件")
    if (
        claim_applicability_ledger
        != EXPECTED_CLAIM_APPLICABILITY_LEDGER
    ):
        raise ValueError(
            "manifest.claim_applicability_ledger 漂移；必須逐欄符合 "
            "canonical CASE_ASSERTION，六個 scope dimensions、claim "
            "status、freshness、replication 與 supersession policy "
            "不得缺失或填 N/A/UNKNOWN"
        )

    governance_items = indexed_by(
        manifest.get("governance_reviews"),
        "domain",
        "manifest.governance_reviews",
    )
    if set(governance_items) != EXPECTED_GOVERNANCE_DOMAINS:
        raise ValueError(
            "manifest governance domains 漂移："
            f"missing={sorted(EXPECTED_GOVERNANCE_DOMAINS - set(governance_items))}, "
            f"extra={sorted(set(governance_items) - EXPECTED_GOVERNANCE_DOMAINS)}"
        )
    for domain, item in governance_items.items():
        context = f"manifest.governance_reviews[{domain}]"
        if domain == "reversibility":
            expected_keys = EXPECTED_REVERSIBILITY_KEYS
        elif domain == "security":
            expected_keys = EXPECTED_SECURITY_GOVERNANCE_KEYS
        else:
            expected_keys = EXPECTED_GOVERNANCE_KEYS
        require_exact_keys(item, expected_keys, context)
        expected_item_hash = EXPECTED_GOVERNANCE_CONTRACT_SHA256.get(
            domain
        )
        if (
            expected_item_hash is None
            or canonical_json_sha256(item) != expected_item_hash
        ):
            raise ValueError(
                f"{context} metadata 漂移；result、veto、mode、owner、"
                "reviewer、checked_at、rationale、evidence、limitation "
                "與 nested readiness/hard-stop 必須逐欄符合 canonical "
                "CASE_ASSERTION"
            )
        if item.get("result") not in {"PASS", "FAIL"}:
            raise ValueError(f"{context}.result 必須是 PASS 或 FAIL")
        if item.get("veto") not in {"NONE", "VETO"}:
            raise ValueError(f"{context}.veto 必須是 NONE 或 VETO")
        if item.get("verification_mode") != CASE_ASSERTION:
            raise ValueError(
                f"{context}.verification_mode 必須是 {CASE_ASSERTION}"
            )
        if item.get("reviewer_independent") is not True:
            raise ValueError(f"{context}.reviewer_independent 必須是 true")
        reviewer = require_nonempty_string(item, "reviewer", context)
        owner = require_nonempty_string(item, "owner", context)
        if reviewer == owner:
            raise ValueError(f"{context}.reviewer 不得與 owner 相同")
        for field in (
            "checked_at",
            "rationale",
            "evidence_ref",
            "limitation",
        ):
            require_nonempty_string(item, field, context)
        if domain == "reversibility":
            for readiness_name in (
                "rollout_readiness",
                "rollback_readiness",
            ):
                readiness = item.get(readiness_name)
                readiness_context = f"{context}.{readiness_name}"
                if not isinstance(readiness, dict):
                    raise ValueError(f"{readiness_context} 必須是物件")
                require_exact_keys(
                    readiness, EXPECTED_READINESS_KEYS, readiness_context
                )
                if readiness.get("result") not in {"PASS", "FAIL"}:
                    raise ValueError(
                        f"{readiness_context}.result 必須是 PASS 或 FAIL"
                    )
                if readiness.get("verification_mode") != CASE_ASSERTION:
                    raise ValueError(
                        f"{readiness_context}.verification_mode 必須是 "
                        f"{CASE_ASSERTION}"
                    )
                for field in ("evidence_ref", "limitation"):
                    require_nonempty_string(
                        readiness, field, readiness_context
                    )
        elif domain == "security":
            hard_stop_contract = item.get("hard_stop_contract")
            hard_stop_context = f"{context}.hard_stop_contract"
            if not isinstance(hard_stop_contract, dict):
                raise ValueError(f"{hard_stop_context} 必須是物件")
            if hard_stop_contract != EXPECTED_SECURITY_HARD_STOP_CONTRACT:
                raise ValueError(
                    f"{hard_stop_context} 漂移；必須逐欄符合 canonical "
                    "CASE_ASSERTION，且不得以 N/A 或 UNKNOWN 取代 "
                    "security hard stop"
                )

    applicability_items = indexed_by(
        manifest.get("applicability_ledger"),
        "method_id",
        "manifest.applicability_ledger",
    )
    if set(applicability_items) != set(EXPECTED_APPLICABILITY):
        raise ValueError(
            "manifest applicability methods 漂移："
            f"missing={sorted(set(EXPECTED_APPLICABILITY) - set(applicability_items))}, "
            f"extra={sorted(set(applicability_items) - set(EXPECTED_APPLICABILITY))}"
        )
    for method_id, expected in EXPECTED_APPLICABILITY.items():
        item = applicability_items[method_id]
        context = f"manifest.applicability_ledger[{method_id}]"
        require_exact_keys(item, EXPECTED_APPLICABILITY_KEYS, context)
        if (
            canonical_json_sha256(item)
            != EXPECTED_APPLICABILITY_CONTRACT_SHA256[method_id]
        ):
            raise ValueError(
                f"{context} metadata 漂移；status、selected、mode、"
                "rationale 與 evidence_or_assumption 必須逐欄符合 "
                "canonical method applicability contract"
            )
        selected = item.get("selected")
        if type(selected) is not bool:
            raise ValueError(f"{context}.selected 必須是 boolean")
        if (
            item.get("status") != expected[0]
            or selected is not expected[1]
        ):
            raise ValueError(
                f"{context} 應為 status={expected[0]}, selected={expected[1]}"
            )
        if item.get("verification_mode") != CASE_ASSERTION:
            raise ValueError(
                f"{context}.verification_mode 必須是 {CASE_ASSERTION}"
            )
        for field in ("rationale", "evidence_or_assumption"):
            require_nonempty_string(item, field, context)
    return manifest


def parse_required_float(row: Mapping[str, str], field: str) -> float:
    value = row[field]
    if not value:
        raise ValueError(f"{row['metric_id']} 缺少 {field}")
    return float(value)


def load_rows() -> Dict[str, Dict[str, str]]:
    with DATA_PATH.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != EXPECTED_COLUMNS:
            raise ValueError(
                "CSV 欄位漂移：\n"
                f"expected={EXPECTED_COLUMNS}\n"
                f"actual={reader.fieldnames}"
            )
        rows: Dict[str, Dict[str, str]] = {}
        for line_number, row in enumerate(reader, start=2):
            if None in row:
                raise ValueError(
                    f"CSV 第 {line_number} 列含欄位外的額外 cell：{row[None]}"
                )
            missing_fields = [
                field for field, value in row.items() if value is None
            ]
            if missing_fields:
                raise ValueError(
                    f"CSV 第 {line_number} 列缺少欄位值：{missing_fields}"
                )
            metric_id = row["metric_id"]
            if not metric_id:
                raise ValueError(f"CSV 第 {line_number} 列缺少 metric_id")
            if metric_id in rows:
                raise ValueError(f"CSV metric_id 重複：{metric_id}")
            rows[metric_id] = row

    expected_ids = set(EXPECTED_ROW_CONTRACT)
    actual_ids = set(rows)
    if actual_ids != expected_ids:
        raise ValueError(
            "CSV metric_id 漂移："
            f"missing={sorted(expected_ids - actual_ids)}, "
            f"extra={sorted(actual_ids - expected_ids)}"
        )
    return rows


def validate_csv_contract(rows: Mapping[str, Mapping[str, str]]) -> None:
    for metric_id, expected in EXPECTED_ROW_CONTRACT.items():
        row = rows[metric_id]
        actual = tuple(row[field] for field in ROW_CONTRACT_FIELDS)
        if actual != expected:
            raise ValueError(
                f"{metric_id} 完整 CSV 語義契約漂移："
                f"fields={ROW_CONTRACT_FIELDS}, "
                f"expected={expected}, actual={actual}"
            )


def normal_two_sided_p(z_score: float) -> float:
    return math.erfc(abs(z_score) / math.sqrt(2.0))


def proportion_summary(
    control_events: int,
    control_units: int,
    treatment_events: int,
    treatment_units: int,
    interval_method: str,
    confidence_level: float,
) -> Dict[str, float]:
    control_rate = control_events / control_units
    treatment_rate = treatment_events / treatment_units
    difference = treatment_rate - control_rate
    standard_error = math.sqrt(
        control_rate * (1.0 - control_rate) / control_units
        + treatment_rate * (1.0 - treatment_rate) / treatment_units
    )
    z_score = difference / standard_error
    interval_z = NormalDist().inv_cdf(
        0.5 + confidence_level / 2.0
    )
    if interval_method == "wald":
        ci_low = difference - interval_z * standard_error
        ci_high = difference + interval_z * standard_error
    elif interval_method == "newcombe":
        control_low, control_high = wilson_score_interval(
            control_events, control_units, interval_z
        )
        treatment_low, treatment_high = wilson_score_interval(
            treatment_events, treatment_units, interval_z
        )
        ci_low = difference - math.sqrt(
            (treatment_rate - treatment_low) ** 2
            + (control_high - control_rate) ** 2
        )
        ci_high = difference + math.sqrt(
            (treatment_high - treatment_rate) ** 2
            + (control_rate - control_low) ** 2
        )
    else:
        raise ValueError(f"不支援的 interval_method：{interval_method}")
    return {
        "control_rate_pct": 100.0 * control_rate,
        "treatment_rate_pct": 100.0 * treatment_rate,
        "diff_pp": 100.0 * difference,
        "ci_low_pp": 100.0 * ci_low,
        "ci_high_pp": 100.0 * ci_high,
        "z_score": z_score,
        "p_value": normal_two_sided_p(z_score),
    }


def wilson_score_interval(
    events: int, units: int, z_value: float
) -> Tuple[float, float]:
    rate = events / units
    denominator = 1.0 + z_value**2 / units
    center = (rate + z_value**2 / (2.0 * units)) / denominator
    half_width = (
        z_value
        * math.sqrt(
            rate * (1.0 - rate) / units
            + z_value**2 / (4.0 * units**2)
        )
        / denominator
    )
    return center - half_width, center + half_width


def srm_summary(control_count: int, treatment_count: int) -> Dict[str, float]:
    expected = (control_count + treatment_count) / 2.0
    chi_square = (
        (control_count - expected) ** 2 / expected
        + (treatment_count - expected) ** 2 / expected
    )
    # A chi-square variable with one degree of freedom is the square of N(0, 1).
    p_value = math.erfc(math.sqrt(chi_square / 2.0))
    return {
        "expected_per_arm": expected,
        "chi_square": chi_square,
        "p_value": p_value,
    }


def required_sample_size(primary: Mapping[str, str]) -> int:
    baseline = parse_required_float(primary, "planning_baseline_rate")
    mde = parse_required_float(primary, "planning_mde_pp") / 100.0
    alpha = parse_required_float(primary, "alpha")
    target_power = parse_required_float(primary, "power")
    treatment_rate = baseline + mde
    pooled_rate = (baseline + treatment_rate) / 2.0
    z_alpha = NormalDist().inv_cdf(1.0 - alpha / 2.0)
    z_power = NormalDist().inv_cdf(target_power)
    numerator = (
        z_alpha * math.sqrt(2.0 * pooled_rate * (1.0 - pooled_rate))
        + z_power
        * math.sqrt(
            baseline * (1.0 - baseline)
            + treatment_rate * (1.0 - treatment_rate)
        )
    ) ** 2
    return math.ceil(numerator / (mde**2))


def required_guardrail_sample_size(guardrail: Mapping[str, str]) -> int:
    """Plan equal arms for a one-sided non-inferiority rule at zero harm."""
    baseline = parse_required_float(
        guardrail, "planning_baseline_rate"
    )
    margin = (
        parse_required_float(guardrail, "decision_threshold_pp") / 100.0
    )
    alpha = parse_required_float(guardrail, "alpha")
    target_power = parse_required_float(guardrail, "power")
    z_alpha = NormalDist().inv_cdf(1.0 - alpha)
    z_power = NormalDist().inv_cdf(target_power)
    numerator = (
        2.0
        * baseline
        * (1.0 - baseline)
        * (z_alpha + z_power) ** 2
    )
    return math.ceil(numerator / margin**2)


def planning_alpha_critical_scale_pp(
    primary: Mapping[str, str], minimum_per_arm: int
) -> float:
    """Return the alpha-critical effect scale used by the planning formula."""
    baseline = parse_required_float(primary, "planning_baseline_rate")
    mde = parse_required_float(primary, "planning_mde_pp") / 100.0
    alpha = parse_required_float(primary, "alpha")
    treatment_rate = baseline + mde
    pooled_rate = (baseline + treatment_rate) / 2.0
    standard_error = math.sqrt(
        2.0 * pooled_rate * (1.0 - pooled_rate) / minimum_per_arm
    )
    return (
        100.0
        * NormalDist().inv_cdf(1.0 - alpha / 2.0)
        * standard_error
    )


def approximate_joint_power_at_mde(
    primary: Mapping[str, str], minimum_per_arm: int
) -> float:
    """Approximate power for the complete positive primary decision rule."""
    baseline = parse_required_float(primary, "planning_baseline_rate")
    mde = parse_required_float(primary, "planning_mde_pp") / 100.0
    treatment_rate = baseline + mde
    pooled_rate = (baseline + treatment_rate) / 2.0
    alpha = parse_required_float(primary, "alpha")
    point_threshold = (
        parse_required_float(primary, "decision_threshold_pp") / 100.0
    )
    significance_boundary = NormalDist().inv_cdf(
        1.0 - alpha / 2.0
    ) * math.sqrt(
        2.0 * pooled_rate * (1.0 - pooled_rate) / minimum_per_arm
    )
    joint_boundary = max(point_threshold, significance_boundary)
    alternative_standard_error = math.sqrt(
        (
            baseline * (1.0 - baseline)
            + treatment_rate * (1.0 - treatment_rate)
        )
        / minimum_per_arm
    )
    return 1.0 - NormalDist().cdf(
        (joint_boundary - mde) / alternative_standard_error
    )


def assert_close(
    errors: List[str], metric_id: str, field: str, actual: float, expected: float
) -> None:
    if not math.isclose(
        actual, expected, rel_tol=0.0, abs_tol=DISPLAY_TOLERANCE
    ):
        errors.append(
            f"{metric_id}.{field} 漂移："
            f"expected={expected:.6f}, actual={actual:.6f}"
        )


def verify_expected_values(
    rows: Mapping[str, Mapping[str, str]],
    summaries: Mapping[str, Mapping[str, float]],
    srm: Mapping[str, float],
) -> List[str]:
    errors: List[str] = []
    assignment = rows["assignment"]
    assert_close(
        errors,
        "assignment",
        "expected_statistic",
        srm["chi_square"],
        parse_required_float(assignment, "expected_statistic"),
    )
    assert_close(
        errors,
        "assignment",
        "expected_p_value",
        srm["p_value"],
        parse_required_float(assignment, "expected_p_value"),
    )

    field_map = {
        "expected_control_rate_pct": "control_rate_pct",
        "expected_treatment_rate_pct": "treatment_rate_pct",
        "expected_diff_pp": "diff_pp",
        "expected_ci_low_pp": "ci_low_pp",
        "expected_ci_high_pp": "ci_high_pp",
        "expected_p_value": "p_value",
    }
    for metric_id, summary in summaries.items():
        row = rows[metric_id]
        for csv_field, summary_field in field_map.items():
            assert_close(
                errors,
                metric_id,
                csv_field,
                summary[summary_field],
                parse_required_float(row, csv_field),
            )
    return errors


def all_guardrails_pass(
    components: Mapping[str, bool],
) -> bool:
    required = tuple(EXPECTED_GUARDRAIL_REQUIRED_PER_ARM)
    return (
        set(components) == set(required)
        and all(
            type(components[metric_id]) is bool
            and components[metric_id] is True
            for metric_id in required
        )
    )


def all_statistical_gates_pass(
    gates: Mapping[str, bool],
) -> bool:
    return (
        set(gates) == set(STATISTICAL_GATE_NAMES)
        and all(
            type(gates[name]) is bool and gates[name] is True
            for name in STATISTICAL_GATE_NAMES
        )
    )


def all_data_quality_premises_pass(
    premise_results: Mapping[str, str],
) -> bool:
    return (
        set(premise_results) == EXPECTED_QA_IDS
        and all(
            premise_results[premise_id] == "PASS"
            for premise_id in EXPECTED_QA_IDS
        )
    )


def all_reversibility_readiness_pass(
    readiness_results: Mapping[str, Tuple[str, str]],
) -> bool:
    return (
        set(readiness_results) == set(REVERSIBILITY_READINESS_NAMES)
        and all(
            readiness_results[name] == ("PASS", CASE_ASSERTION)
            for name in REVERSIBILITY_READINESS_NAMES
        )
    )


def security_hard_stop_gate_pass(
    contract: Mapping[str, Any],
) -> bool:
    return dict(contract) == EXPECTED_SECURITY_HARD_STOP_CONTRACT


def all_governance_domains_clear(
    review_results: Mapping[str, Tuple[str, str, bool]],
    security_hard_stop_pass: bool,
    reversibility_readiness_pass: bool,
) -> bool:
    return (
        set(review_results) == EXPECTED_GOVERNANCE_DOMAINS
        and all(
            review_results[domain] == ("PASS", "NONE", True)
            for domain in EXPECTED_GOVERNANCE_DOMAINS
        )
        and security_hard_stop_pass is True
        and reversibility_readiness_pass is True
    )


def platform_context_gate_pass(
    review: Mapping[str, Any],
) -> bool:
    return dict(review) == EXPECTED_PLATFORM_CONTEXT_REVIEW


def version_lineage_gate_pass(
    contract: Mapping[str, Any],
) -> bool:
    return dict(contract) == EXPECTED_VERSION_LINEAGE_CONTRACT


def claim_applicability_gate_pass(
    ledger: Mapping[str, Any],
) -> bool:
    return dict(ledger) == EXPECTED_CLAIM_APPLICABILITY_LEDGER


def platform_contract_gate_pass(
    version_lineage_pass: bool,
    platform_context_pass: bool,
    security_hard_stop_pass: bool,
    claim_applicability_pass: bool,
) -> bool:
    return (
        version_lineage_pass is True
        and platform_context_pass is True
        and security_hard_stop_pass is True
        and claim_applicability_pass is True
    )


def compute_statistical_recommendation(
    rows: Mapping[str, Mapping[str, str]],
    summaries: Mapping[str, Mapping[str, float]],
    srm: Mapping[str, float],
    minimum_per_arm: int,
) -> Tuple[str, Dict[str, bool], Dict[str, bool]]:
    primary = rows["activation_7d"]
    primary_summary = summaries["activation_7d"]
    primary_alpha = parse_required_float(primary, "alpha")
    minimum_value_pp = parse_required_float(primary, "decision_threshold_pp")

    sample_gate = (
        int(primary["control_units"]) >= minimum_per_arm
        and int(primary["treatment_units"]) >= minimum_per_arm
    )
    primary_gate = (
        primary_summary["p_value"] < primary_alpha
        and primary_summary["diff_pp"] >= minimum_value_pp
    )
    guardrail_components = {
        metric_id: (
            summaries[metric_id]["ci_high_pp"]
            < parse_required_float(
                rows[metric_id], "decision_threshold_pp"
            )
        )
        for metric_id in EXPECTED_GUARDRAIL_REQUIRED_PER_ARM
    }
    gates = {
        "sample_size": sample_gate,
        "srm": srm["p_value"] >= SRM_ALPHA,
        "primary": primary_gate,
        "guardrails": all_guardrails_pass(guardrail_components),
    }
    recommendation = (
        "SHIP_B" if all_statistical_gates_pass(gates) else "HOLD"
    )
    return recommendation, gates, guardrail_components


def compute_evidence_gates(
    manifest: Mapping[str, Any],
) -> Tuple[bool, bool, bool, bool, bool, bool, bool]:
    premise_results = {
        item["id"]: item["result"]
        for item in manifest["data_quality_premises"]
    }
    data_quality_premises_pass = all_data_quality_premises_pass(
        premise_results
    )
    governance_items = {
        item["domain"]: item
        for item in manifest["governance_reviews"]
    }
    review_results = {
        domain: (
            item["result"],
            item["veto"],
            item["reviewer_independent"],
        )
        for domain, item in governance_items.items()
    }
    security_hard_stop_pass = security_hard_stop_gate_pass(
        governance_items["security"]["hard_stop_contract"]
    )
    reversibility = governance_items["reversibility"]
    readiness_results = {
        name: (
            reversibility[name]["result"],
            reversibility[name]["verification_mode"],
        )
        for name in REVERSIBILITY_READINESS_NAMES
    }
    reversibility_readiness_pass = all_reversibility_readiness_pass(
        readiness_results
    )
    governance_gate_pass = all_governance_domains_clear(
        review_results,
        security_hard_stop_pass,
        reversibility_readiness_pass,
    )
    platform_context_pass = platform_context_gate_pass(
        manifest["platform_context_review"]
    )
    version_lineage_pass = version_lineage_gate_pass(
        manifest["version_lineage_contract"]
    )
    claim_applicability_pass = claim_applicability_gate_pass(
        manifest["claim_applicability_ledger"]
    )
    platform_contract_pass = platform_contract_gate_pass(
        version_lineage_pass,
        platform_context_pass,
        security_hard_stop_pass,
        claim_applicability_pass,
    )
    return (
        data_quality_premises_pass,
        governance_gate_pass,
        platform_contract_pass,
        security_hard_stop_pass,
        version_lineage_pass,
        platform_context_pass,
        claim_applicability_pass,
    )


def compute_final_decision(
    statistical_recommendation: str,
    data_quality_premises_pass: bool,
    governance_gate_pass: bool,
    platform_contract_pass: bool,
) -> str:
    return (
        "SHIP_B"
        if statistical_recommendation == "SHIP_B"
        and data_quality_premises_pass is True
        and governance_gate_pass is True
        and platform_contract_pass is True
        else "HOLD"
    )


def run_gate_algebra_self_tests() -> None:
    """Prove every required decision component fails closed in memory."""

    def require(condition: bool, label: str) -> None:
        if condition is not True:
            raise ValueError(
                f"{GATE_ALGEBRA_SELF_TEST_MARKER} failed: {label}"
            )

    def require_hold(
        statistical_pass: bool = True,
        data_quality_pass: bool = True,
        governance_pass: bool = True,
        platform_pass: bool = True,
        label: str = "unknown",
    ) -> None:
        recommendation = "SHIP_B" if statistical_pass else "HOLD"
        decision = compute_final_decision(
            recommendation,
            data_quality_pass,
            governance_pass,
            platform_pass,
        )
        require(decision == "HOLD", label)

    canonical_guardrails = {
        metric_id: True
        for metric_id in EXPECTED_GUARDRAIL_REQUIRED_PER_ARM
    }
    require(
        all_guardrails_pass(canonical_guardrails),
        "canonical guardrails",
    )
    for metric_id in EXPECTED_GUARDRAIL_REQUIRED_PER_ARM:
        mutated = dict(canonical_guardrails)
        mutated[metric_id] = False
        require(
            not all_guardrails_pass(mutated),
            f"guardrail {metric_id}=FAIL",
        )
        statistical = {name: True for name in STATISTICAL_GATE_NAMES}
        statistical["guardrails"] = all_guardrails_pass(mutated)
        require_hold(
            statistical_pass=all_statistical_gates_pass(statistical),
            label=f"guardrail {metric_id}=FAIL must HOLD",
        )

    canonical_statistical = {
        name: True for name in STATISTICAL_GATE_NAMES
    }
    require(
        all_statistical_gates_pass(canonical_statistical),
        "canonical statistical gates",
    )
    for name in STATISTICAL_GATE_NAMES:
        mutated = dict(canonical_statistical)
        mutated[name] = False
        passed = all_statistical_gates_pass(mutated)
        require(not passed, f"statistical {name}=FAIL")
        require_hold(
            statistical_pass=passed,
            label=f"statistical {name}=FAIL must HOLD",
        )

    canonical_qa = {
        premise_id: "PASS" for premise_id in EXPECTED_QA_IDS
    }
    require(
        all_data_quality_premises_pass(canonical_qa),
        "canonical data-quality premises",
    )
    for premise_id in EXPECTED_QA_IDS:
        mutated = dict(canonical_qa)
        mutated[premise_id] = "FAIL"
        passed = all_data_quality_premises_pass(mutated)
        require(not passed, f"QA {premise_id}=FAIL")
        require_hold(
            data_quality_pass=passed,
            label=f"QA {premise_id}=FAIL must HOLD",
        )

    canonical_reviews = {
        domain: ("PASS", "NONE", True)
        for domain in EXPECTED_GOVERNANCE_DOMAINS
    }
    canonical_readiness = {
        name: ("PASS", CASE_ASSERTION)
        for name in REVERSIBILITY_READINESS_NAMES
    }
    require(
        all_reversibility_readiness_pass(canonical_readiness),
        "canonical reversibility readiness",
    )
    for name in REVERSIBILITY_READINESS_NAMES:
        mutated = dict(canonical_readiness)
        mutated[name] = ("FAIL", CASE_ASSERTION)
        passed = all_reversibility_readiness_pass(mutated)
        require(not passed, f"{name}=FAIL")
        governance_pass = all_governance_domains_clear(
            canonical_reviews, True, passed
        )
        require(
            not governance_pass,
            f"{name}=FAIL blocks governance",
        )
        require_hold(
            governance_pass=governance_pass,
            label=f"{name}=FAIL must HOLD",
        )

    canonical_security = dict(EXPECTED_SECURITY_HARD_STOP_CONTRACT)
    security_pass = security_hard_stop_gate_pass(canonical_security)
    require(security_pass, "canonical security hard stop")
    require(
        all_governance_domains_clear(
            canonical_reviews, security_pass, True
        ),
        "canonical governance domains",
    )
    for domain in EXPECTED_GOVERNANCE_DOMAINS:
        for component_index, failed_value, failure_name in (
            (0, "FAIL", "FAIL"),
            (1, "VETO", "VETO"),
            (2, False, "reviewer_independent=false"),
        ):
            mutated = dict(canonical_reviews)
            review = list(mutated[domain])
            review[component_index] = failed_value
            mutated[domain] = (review[0], review[1], review[2])
            passed = all_governance_domains_clear(
                mutated, security_pass, True
            )
            require(
                not passed,
                f"governance {domain}={failure_name}",
            )
            require_hold(
                governance_pass=passed,
                label=(
                    f"governance {domain}={failure_name} must HOLD"
                ),
            )

    canonical_version_lineage = dict(EXPECTED_VERSION_LINEAGE_CONTRACT)
    canonical_platform = dict(EXPECTED_PLATFORM_CONTEXT_REVIEW)
    canonical_claim = dict(EXPECTED_CLAIM_APPLICABILITY_LEDGER)
    version_lineage_pass = version_lineage_gate_pass(
        canonical_version_lineage
    )
    platform_context_pass = platform_context_gate_pass(canonical_platform)
    claim_applicability_pass = claim_applicability_gate_pass(
        canonical_claim
    )
    require(version_lineage_pass, "canonical version lineage")
    require(
        platform_context_pass,
        "canonical platform context",
    )
    require(claim_applicability_pass, "canonical claim applicability")
    require(
        platform_contract_gate_pass(
            version_lineage_pass,
            platform_context_pass,
            security_pass,
            claim_applicability_pass,
        ),
        "canonical platform contract",
    )

    mutated_version_lineage = dict(canonical_version_lineage)
    mutated_version_lineage["result"] = "FAIL"
    version_lineage_pass = version_lineage_gate_pass(
        mutated_version_lineage
    )
    require(not version_lineage_pass, "version lineage=FAIL")
    platform_contract_pass = platform_contract_gate_pass(
        version_lineage_pass,
        platform_context_pass,
        security_pass,
        claim_applicability_pass,
    )
    require(not platform_contract_pass, "version lineage blocks platform")
    require_hold(
        platform_pass=platform_contract_pass,
        label="version lineage=FAIL must HOLD",
    )

    mutated_platform = dict(canonical_platform)
    mutated_platform["result"] = "FAIL"
    platform_context_pass = platform_context_gate_pass(mutated_platform)
    require(not platform_context_pass, "platform context=FAIL")
    platform_contract_pass = platform_contract_gate_pass(
        True,
        platform_context_pass,
        security_pass,
        claim_applicability_pass,
    )
    require(not platform_contract_pass, "platform context blocks platform")
    require_hold(
        platform_pass=platform_contract_pass,
        label="platform context=FAIL must HOLD",
    )

    mutated_security = dict(canonical_security)
    mutated_security["result"] = "FAIL"
    security_pass = security_hard_stop_gate_pass(mutated_security)
    require(not security_pass, "security hard stop=FAIL")
    governance_pass = all_governance_domains_clear(
        canonical_reviews, security_pass, True
    )
    require(not governance_pass, "security hard stop blocks governance")
    platform_contract_pass = platform_contract_gate_pass(
        True, True, security_pass, claim_applicability_pass
    )
    require(
        not platform_contract_pass,
        "security hard stop blocks platform contract",
    )
    require_hold(
        governance_pass=governance_pass,
        platform_pass=platform_contract_pass,
        label="security hard stop=FAIL must HOLD",
    )

    mutated_security_readiness = dict(canonical_security)
    mutated_security_readiness["rollback_readiness"] = dict(
        canonical_security["rollback_readiness"]
    )
    mutated_security_readiness["rollback_readiness"]["result"] = "FAIL"
    security_readiness_pass = security_hard_stop_gate_pass(
        mutated_security_readiness
    )
    require(
        not security_readiness_pass,
        "security rollback readiness=FAIL",
    )
    governance_pass = all_governance_domains_clear(
        canonical_reviews, security_readiness_pass, True
    )
    platform_contract_pass = platform_contract_gate_pass(
        True, True, security_readiness_pass, True
    )
    require(
        not governance_pass and not platform_contract_pass,
        "security rollback readiness blocks governance and platform",
    )
    require_hold(
        governance_pass=governance_pass,
        platform_pass=platform_contract_pass,
        label="security rollback readiness=FAIL must HOLD",
    )

    mutated_claim = dict(canonical_claim)
    mutated_claim["result"] = "FAIL"
    claim_applicability_pass = claim_applicability_gate_pass(mutated_claim)
    require(not claim_applicability_pass, "claim applicability=FAIL")
    platform_contract_pass = platform_contract_gate_pass(
        True, True, True, claim_applicability_pass
    )
    require(
        not platform_contract_pass,
        "claim applicability blocks platform contract",
    )
    require_hold(
        platform_pass=platform_contract_pass,
        label="claim applicability=FAIL must HOLD",
    )

    require(
        compute_final_decision("SHIP_B", True, True, True) == "SHIP_B",
        "canonical final decision",
    )
    for label, inputs in (
        ("statistical recommendation", ("HOLD", True, True, True)),
        ("data quality", ("SHIP_B", False, True, True)),
        ("governance", ("SHIP_B", True, False, True)),
        ("platform contract", ("SHIP_B", True, True, False)),
    ):
        require(
            compute_final_decision(*inputs) == "HOLD",
            f"final {label}=FAIL must HOLD",
        )


def print_report(
    manifest: Mapping[str, Any],
    rows: Mapping[str, Mapping[str, str]],
    summaries: Mapping[str, Mapping[str, float]],
    srm: Mapping[str, float],
    primary_minimum_per_arm: int,
    guardrail_minimums_per_arm: Mapping[str, int],
    overall_minimum_per_arm: int,
    primary_alpha_critical_scale_pp: float,
    approximate_joint_power: float,
    statistical_recommendation: str,
    data_quality_premises_pass: bool,
    governance_gate_pass: bool,
    platform_contract_pass: bool,
    security_hard_stop_pass: bool,
    version_lineage_pass: bool,
    platform_context_pass: bool,
    claim_applicability_pass: bool,
    decision: str,
    gates: Mapping[str, bool],
    guardrail_components: Mapping[str, bool],
) -> None:
    print("OrbitNote Starter Map capstone reproduction")
    print(
        "planning: "
        f"primary_minimum_per_arm={primary_minimum_per_arm}, "
        f"overall_minimum_per_arm={overall_minimum_per_arm}, "
        f"actual_control={rows['activation_7d']['control_units']}, "
        f"actual_treatment={rows['activation_7d']['treatment_units']}"
    )
    print(
        "guardrail planning minimums per arm: "
        + ", ".join(
            f"{metric_id}={minimum}"
            for metric_id, minimum in guardrail_minimums_per_arm.items()
        )
    )
    print(
        "primary planning alignment: "
        "alpha_critical_scale_at_planning_rates="
        f"{primary_alpha_critical_scale_pp:.6f} pp, "
        "point_estimate_threshold="
        f"{parse_required_float(rows['activation_7d'], 'decision_threshold_pp'):.6f} pp, "
        f"approximate_joint_power_at_mde={approximate_joint_power:.6f}"
    )
    print(
        "SRM: "
        f"chi_square={srm['chi_square']:.6f}, "
        f"p_value={srm['p_value']:.6f}"
    )
    for metric_id, row in rows.items():
        if metric_id == "assignment":
            continue
        summary = summaries[metric_id]
        confidence_pct = (
            100.0 * parse_required_float(row, "confidence_level")
        )
        print(
            f"{metric_id} [{row['role']}]: "
            f"A={summary['control_rate_pct']:.6f}%, "
            f"B={summary['treatment_rate_pct']:.6f}%, "
            f"diff={summary['diff_pp']:+.6f} pp, "
            f"{confidence_pct:.0f}% {row['interval_method']} CI="
            f"[{summary['ci_low_pp']:+.6f}, "
            f"{summary['ci_high_pp']:+.6f}] pp, "
            f"p={summary['p_value']:.6f}"
        )
    statistical_gate_text = ", ".join(
        f"{name}={'PASS' if passed else 'FAIL'}" for name, passed in gates.items()
    )
    guardrail_component_text = ", ".join(
        f"{metric_id}={'PASS' if passed else 'FAIL'}"
        for metric_id, passed in guardrail_components.items()
    )
    governance_items = manifest["governance_reviews"]
    governance_text = ", ".join(
        f"{item['domain']}={item['result']}/veto={item['veto']}"
        for item in governance_items
    )
    reversibility = next(
        item for item in governance_items
        if item["domain"] == "reversibility"
    )
    reversibility_readiness_text = ", ".join(
        f"{name}={reversibility[name]['result']}"
        for name in ("rollout_readiness", "rollback_readiness")
    )
    print(
        "case_evidence_contract: PASS "
        "(schema=2.0.0, aggregate_sha256=PASS, "
        "non_aggregate_mode=CASE_ASSERTION, "
        "proves_production_truth=false, "
        "proves_unit_level_completeness=false)"
    )
    print(
        "data_quality_premises: "
        f"{'PASS' if data_quality_premises_pass else 'FAIL'} "
        f"({len(manifest['data_quality_premises'])}/"
        f"{len(EXPECTED_QA_IDS)} CASE_ASSERTION premises)"
    )
    print(
        "statistical_recommendation: "
        f"{statistical_recommendation} ({statistical_gate_text}; "
        f"required_guardrails: {guardrail_component_text})"
    )
    print(
        "data_lineage_gate: "
        f"{'PASS' if version_lineage_pass else 'FAIL'} "
        "(inventory_snapshot=PASS, compatibility=PASS, "
        "drift_decision=NO_UNRESOLVED_DRIFT)"
    )
    print(
        "platform_context_gate: "
        f"{'PASS' if platform_context_pass else 'FAIL'} "
        "(registry_snapshot=PASS, "
        "overlap_decision=NO_CONCURRENT_EXPERIMENTS)"
    )
    print(
        "claim_applicability_gate: "
        f"{'PASS' if claim_applicability_pass else 'FAIL'} "
        "(ledger_snapshot=PASS, six_scope_dimensions=PASS)"
    )
    print(
        "platform_contract_gate: "
        f"{'PASS' if platform_contract_pass else 'FAIL'} "
        "(data_lineage AND platform_context AND security_hard_stop "
        "AND claim_applicability)"
    )
    print(
        "governance_gate: "
        f"{'PASS' if governance_gate_pass else 'FAIL'} "
        f"({governance_text}; {reversibility_readiness_text}; "
        "independent_reviewers=PASS; "
        f"security_hard_stop="
        f"{'PASS' if security_hard_stop_pass else 'FAIL'})"
    )
    print(f"decision: {decision}")


def main() -> int:
    try:
        run_gate_algebra_self_tests()
        manifest = load_evidence_manifest()
        rows = load_rows()
        validate_csv_contract(rows)

        assignment = rows["assignment"]
        srm = srm_summary(
            int(assignment["control_events"]),
            int(assignment["treatment_events"]),
        )
        summaries = {
            metric_id: proportion_summary(
                int(row["control_events"]),
                int(row["control_units"]),
                int(row["treatment_events"]),
                int(row["treatment_units"]),
                row["interval_method"],
                parse_required_float(row, "confidence_level"),
            )
            for metric_id, row in rows.items()
            if metric_id != "assignment"
        }
        minimum_per_arm = required_sample_size(rows["activation_7d"])
        guardrail_minimums_per_arm = {
            metric_id: required_guardrail_sample_size(row)
            for metric_id, row in rows.items()
            if row["role"] == "guardrail"
        }
        overall_minimum_per_arm = max(
            minimum_per_arm, *guardrail_minimums_per_arm.values()
        )
        primary_alpha_critical_scale_pp = planning_alpha_critical_scale_pp(
            rows["activation_7d"], minimum_per_arm
        )
        approximate_joint_power = approximate_joint_power_at_mde(
            rows["activation_7d"], minimum_per_arm
        )
        errors = verify_expected_values(rows, summaries, srm)
        if minimum_per_arm != EXPECTED_REQUIRED_PER_ARM:
            errors.append(
                "規劃樣本數漂移："
                f"expected={EXPECTED_REQUIRED_PER_ARM}, actual={minimum_per_arm}"
            )
        for metric_id, expected in (
            EXPECTED_GUARDRAIL_REQUIRED_PER_ARM.items()
        ):
            actual = guardrail_minimums_per_arm[metric_id]
            if actual != expected:
                errors.append(
                    f"{metric_id} 規劃樣本數漂移："
                    f"expected={expected}, actual={actual}"
                )
        assert_close(
            errors,
            "activation_7d",
            "alpha_critical_scale_pp",
            primary_alpha_critical_scale_pp,
            EXPECTED_PRIMARY_ALPHA_CRITICAL_SCALE_PP,
        )
        primary_threshold_pp = parse_required_float(
            rows["activation_7d"], "decision_threshold_pp"
        )
        if primary_threshold_pp > primary_alpha_critical_scale_pp:
            errors.append(
                "Primary gate 與 power plan 不一致："
                "點估計門檻比規劃率下零效果檢定的 alpha 臨界尺度更嚴，"
                "必須對 joint gate 重新規劃樣本"
            )
        target_power = parse_required_float(
            rows["activation_7d"], "power"
        )
        if approximate_joint_power + 1e-12 < target_power:
            errors.append(
                "Primary gate 與 power plan 不一致："
                f"joint power={approximate_joint_power:.6f} "
                f"低於目標 {target_power:.6f}"
            )

        (
            statistical_recommendation,
            gates,
            guardrail_components,
        ) = (
            compute_statistical_recommendation(
            rows, summaries, srm, overall_minimum_per_arm
            )
        )
        (
            data_quality_premises_pass,
            governance_gate_pass,
            platform_contract_pass,
            security_hard_stop_pass,
            version_lineage_pass,
            platform_context_pass,
            claim_applicability_pass,
        ) = compute_evidence_gates(
            manifest
        )
        decision = compute_final_decision(
            statistical_recommendation,
            data_quality_premises_pass,
            governance_gate_pass,
            platform_contract_pass,
        )
        if decision != EXPECTED_DECISION:
            errors.append(
                f"決策漂移：expected={EXPECTED_DECISION}, actual={decision}"
            )

        print_report(
            manifest,
            rows,
            summaries,
            srm,
            minimum_per_arm,
            guardrail_minimums_per_arm,
            overall_minimum_per_arm,
            primary_alpha_critical_scale_pp,
            approximate_joint_power,
            statistical_recommendation,
            data_quality_premises_pass,
            governance_gate_pass,
            platform_contract_pass,
            security_hard_stop_pass,
            version_lineage_pass,
            platform_context_pass,
            claim_applicability_pass,
            decision,
            gates,
            guardrail_components,
        )
        if errors:
            print("Capstone 驗證失敗：", file=sys.stderr)
            for error in errors:
                print(f"- {error}", file=sys.stderr)
            return 1
        print("verification: PASS")
        return 0
    except (OSError, ValueError, ZeroDivisionError) as error:
        print(f"Capstone 驗證失敗：{error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
