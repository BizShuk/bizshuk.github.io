#!/usr/bin/env python3
"""Verify deterministic AI Search observation-contract fixtures and bundles."""

from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import io
import os
import re
import shutil
import sys
import tempfile
from collections import defaultdict
from datetime import date, datetime
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from typing import Dict, List, Mapping, Optional, Sequence, Tuple
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
LAB_ROOT = ROOT / "labs" / "ai-search"
FIXTURE_ROOT = Path(
    os.environ.get("SEO_AI_SEARCH_FIXTURE_ROOT", str(LAB_ROOT / "fixtures"))
)
BROKEN_GOLDEN_PATH = LAB_ROOT / "expected" / "broken-diagnostics.txt"
FIXED_GOLDEN_PATH = LAB_ROOT / "expected" / "fixed-report.txt"
BLANK_BUNDLE_GOLDEN_PATH = (
    LAB_ROOT / "expected" / "blank-bundle-diagnostics.txt"
)
BUNDLE_TEMPLATE_PATH = LAB_ROOT / "templates" / "evidence-bundle.md"
BUNDLE_EXAMPLE_PATH = LAB_ROOT / "templates" / "evidence-bundle-example.md"

FRAME_FIELDS = (
    "study_id",
    "frame_id",
    "query_id",
    "parent_query_id",
    "parent_frame_id",
    "followup_index",
    "exact_prompt",
    "locale",
    "country",
    "query_language",
    "ui_language",
    "provider",
    "surface",
    "device",
    "signed_in_state",
    "labs_state",
    "personalization_state",
    "preferred_source_state",
    "session_policy",
    "observation_scope",
    "window_start",
    "window_end",
    "scheduled_attempts",
    "target_set_id",
    "brand_entity_id",
    "brand_alias_policy_version",
    "task_id",
    "task_rubric_version",
    "protocol_version",
    "frame_availability",
    "availability_reason",
)
QUALIFICATION_FIELDS = (
    "qualification_id",
    "target_set_id",
    "target_id",
    "target_url",
    "brand_entity_id",
    "provider",
    "registered_at",
    "checked_at",
    "http_status",
    "robots_allowed",
    "index_directive",
    "snippet_directive",
    "declared_canonical",
    "index_observation_state",
    "search_gen_ai_property_state",
    "search_gen_ai_effective_state",
    "crawl_qualification",
    "index_qualification",
    "search_ai_qualification",
    "evidence_ref",
    "evidence_sha256",
)
RESPONSE_FIELDS = (
    "attempt_id",
    "frame_id",
    "parent_attempt_id",
    "parent_response_sha256",
    "attempt_index",
    "scheduled_at",
    "attempted_at",
    "observed_at",
    "observation_status",
    "response_status",
    "reference_scan_status",
    "response_text",
    "response_sha256",
    "screenshot_ref",
    "screenshot_sha256",
    "collector_version",
    "reason_code",
)
ATTRIBUTION_FIELDS = (
    "attribution_id",
    "attempt_id",
    "edge_ordinal",
    "attribution_marker_present",
    "clickable_link_present",
    "display_label",
    "raw_target_url",
    "normalized_target_url",
    "target_match_status",
    "target_id",
    "artifact_locator",
    "adjudication_status",
)
OUTCOME_FIELDS = (
    "outcome_id",
    "attempt_id",
    "outcome_type",
    "subject_id",
    "measurement_status",
    "outcome_value",
    "rubric_version",
    "evidence_locator",
    "assessment_method",
    "assessor",
    "assessed_at",
)
SOURCE_FIELDS = (
    "source_row_id",
    "source_surface",
    "feature_scope",
    "field_class",
    "field_name",
    "availability_state",
    "finalization_state",
    "raw_display_value",
    "export_value",
    "normalized_value",
    "window_start",
    "window_end",
    "timezone",
    "observed_at",
    "aggregation_scope",
    "overlap_group",
    "decision_use",
    "contract_ref",
    "observation_ref",
    "observation_sha256",
)
CLAIM_FIELDS = (
    "claim_id",
    "frame_id",
    "metric_id",
    "expected_numerator",
    "expected_denominator",
    "expected_lower_bound",
    "expected_upper_bound",
    "expected_status",
    "decision_eligible",
    "limitation",
)

FIXTURE_FILES = (
    "attributions.csv",
    "claims.csv",
    "frames.csv",
    "outcomes.csv",
    "qualifications.csv",
    "responses.csv",
    "source-matrix.csv",
)
SCHEMA_VERSION = "ai_search_observation_fixture_v2"
FRAME_VERSION = "manual_observation_v2"
COLLECTOR_VERSION = "manual_collector_v2"
SOURCE_CHECKED_AT = "2026-07-24"
NOT_AVAILABLE = "NOT_AVAILABLE"
NOT_APPLICABLE = "NOT_APPLICABLE"
RATE_QUANTUM = Decimal("0.000001")

SOURCE_SEMANTIC_CONTRACT = {
    "SM1": (
        "GSC_GEN_AI_UI",
        "impressions",
        "OBSERVED",
        "FINAL",
        "120",
        "GOOGLE_WEB_SEARCH",
        "DESCRIPTIVE_ONLY",
    ),
    "SM2": (
        "GSC_WEB_AGGREGATE",
        "impressions",
        "OBSERVED",
        "FINAL",
        "500",
        "GOOGLE_WEB_SEARCH",
        "OVERLAPS_NOT_ADDITIVE",
    ),
    "SM3": (
        "GSC_GEN_AI_UI",
        "clicks",
        NOT_AVAILABLE,
        NOT_APPLICABLE,
        NOT_AVAILABLE,
        "GOOGLE_WEB_SEARCH",
        "ATTRIBUTION_PROHIBITED",
    ),
    "SM4": (
        "GSC_GEN_AI_UI",
        "ctr",
        NOT_AVAILABLE,
        NOT_APPLICABLE,
        NOT_AVAILABLE,
        "GOOGLE_WEB_SEARCH",
        "ATTRIBUTION_PROHIBITED",
    ),
    "SM5": (
        "GSC_GEN_AI_UI",
        "average_position",
        NOT_AVAILABLE,
        NOT_APPLICABLE,
        NOT_AVAILABLE,
        "GOOGLE_WEB_SEARCH",
        "RANK_PROHIBITED",
    ),
    "SM6": (
        "GSC_GEN_AI_UI",
        "query_prompt",
        NOT_AVAILABLE,
        NOT_APPLICABLE,
        NOT_AVAILABLE,
        "GOOGLE_WEB_SEARCH",
        "ATTRIBUTION_PROHIBITED",
    ),
    "SM7": (
        "GSC_GEN_AI_UI",
        "ai_overview_vs_ai_mode",
        "NOT_DOCUMENTED",
        NOT_APPLICABLE,
        "NOT_DOCUMENTED",
        "GOOGLE_WEB_SEARCH",
        "SPLIT_PROHIBITED",
    ),
    "SM8": (
        "GSC_GEN_AI_UI",
        "search_labs",
        "EXCLUDED",
        NOT_APPLICABLE,
        "EXCLUDED",
        "SEARCH_LABS",
        "PRODUCTION_EXCLUDED",
    ),
    "SM9": (
        "GSC_GEN_AI_UI",
        "latest_impressions",
        "OBSERVED",
        "PRELIMINARY",
        "20",
        "GOOGLE_WEB_SEARCH",
        "PRELIMINARY_NOT_DECISION_ELIGIBLE",
    ),
    "SM10": (
        "GA4_ORGANIC_SEARCH",
        "exact_google_ai_conversion",
        NOT_AVAILABLE,
        NOT_APPLICABLE,
        NOT_AVAILABLE,
        "GA4_ORGANIC",
        "EXACT_ATTRIBUTION_PROHIBITED",
    ),
    "SM11": (
        "SEARCH_ANALYTICS_API",
        "ai_feature_enum",
        "NOT_DOCUMENTED",
        NOT_APPLICABLE,
        "NOT_DOCUMENTED",
        "GOOGLE_WEB_SEARCH",
        "UNSUPPORTED_ENUM_PROHIBITED",
    ),
    "SM12": (
        "CONTROLLED_MANUAL",
        "exact_prompt",
        "OBSERVED",
        "FINAL",
        "FRAME_LEDGER",
        "MANUAL_OBSERVATION",
        "NO_COMMON_DENOMINATOR",
    ),
}

# Every non-ID source-matrix field is bound by an ordered, length-framed digest.
# Values are regenerated only when the dated source contract itself changes.
SOURCE_CONTRACT_SHA256 = {
    "SM1": "03697ae6e08d33e42165235008bfa344291fbcdfab440b27151067a723c4e585",
    "SM2": "64cae95800c5e609bf0f0a68e700bfe88360d9eeca425f1ffc3d368d8806d741",
    "SM3": "23b3b70b9d5908b1156d13062737a223060612b7dc5b0fdc3ff4a8f4e5f03a2b",
    "SM4": "a219c023d41c5f414b0dfcab3e13c5742090cf45bf896a960f0e6e7027273248",
    "SM5": "0ccc5e75040e10e90e1904db60fec2d670e0f3593b0fdee34fc31573f6eb55e8",
    "SM6": "c4d1e078ef19a9af40c090e09590f2466597a46ec4de6c5fdf72d321c77b0529",
    "SM7": "5731578708faf81770ce3df9fabe81d7031ccb7db757f34b7091101eaadb955a",
    "SM8": "dbcc74b4f4cbd58963590234fb2d45398d13e1970667fb68a026be16efe3d867",
    "SM9": "ad39d08cd319b36930a86c6d0b82bc846d18457ad529aa69b2d2ca55f0dcf707",
    "SM10": "a3104b62160cbd27b8af3ad946db5539186dbe207edf97233bb19635051d409b",
    "SM11": "14880f898b953dc71b77fe3300b89b5b8e15902a8ed4d5452a06a86a88146b0f",
    "SM12": "4546941d252f9898eb19fa7c4b1eb79177887f1bdb1c6591ee269895aef81001",
}

METRIC_LIMITATIONS = {
    "QUALIFICATION": "qualification_does_not_guarantee_selection",
    "COLLECTION_COVERAGE": "synthetic_sampling_frame",
    "ANSWER_PREVALENCE": "missing_retained_in_bounds",
    "SOURCE_ATTRIBUTION": "presentation_order_not_rank",
    "CLICKABLE_LINK": "link_presence_not_causal",
    "TARGET_LINK": "target_link_not_selection_guarantee",
    "BRAND_MENTION": "brand_mention_not_brand_outcome",
    "TASK_RUBRIC_PASS": "task_rubric_not_business_outcome",
}
FRAME_METRICS = tuple(METRIC_LIMITATIONS)
GLOBAL_CLAIMS = {
    ("GLOBAL", "SOURCE_MATRIX_CONTRACT"): {
        "numerator": "1",
        "denominator": "1",
        "lower": "1.000000",
        "upper": "1.000000",
        "status": "PASS",
        "limitation": "source_ledgers_not_joinable",
    },
    ("GLOBAL", "GSC_PROMPT_TO_CONVERSION"): {
        "numerator": NOT_AVAILABLE,
        "denominator": NOT_AVAILABLE,
        "lower": NOT_AVAILABLE,
        "upper": NOT_AVAILABLE,
        "status": NOT_AVAILABLE,
        "limitation": "no_prompt_conversion_join",
    },
    ("GLOBAL", "STABLE_RANKING"): {
        "numerator": NOT_AVAILABLE,
        "denominator": NOT_AVAILABLE,
        "lower": NOT_AVAILABLE,
        "upper": NOT_AVAILABLE,
        "status": "PROHIBITED",
        "limitation": "single_or_repeated_observation_not_rank",
    },
    ("GLOBAL", "PRODUCTION_DECISION"): {
        "numerator": NOT_AVAILABLE,
        "denominator": NOT_AVAILABLE,
        "lower": NOT_AVAILABLE,
        "upper": NOT_AVAILABLE,
        "status": "HOLD",
        "limitation": "production_outcomes_not_available",
    },
}

BUNDLE_SECTIONS = {
    "Decision identity": (
        "Schema version",
        "Fixture SHA-256",
        "Frame version",
        "Source checked at",
    ),
    "Sampling frame": ("Evidence",),
    "Qualification and controls": ("Evidence",),
    "Controlled observation": ("Evidence",),
    "Source availability": ("Evidence",),
    "Brand outcome": ("Evidence",),
    "Task outcome": ("Evidence",),
    "Rollback": ("Evidence",),
    "Decision": (
        "Stable ranking claim",
        "Production decision",
        "Reason",
    ),
}
PROVENANCE_RE = re.compile(
    r"^(?P<status>PASS|FAIL|HOLD|NOT_AVAILABLE); "
    r"source=(?P<source>automated_fixture|manual_review|live_observation|none); "
    r"evidence=(?P<evidence>[^;]+); "
    r"sha256=(?P<sha256>[^;]+); "
    r"at=(?P<at>[^;]+); "
    r"owner=(?P<owner>[^;]+); "
    r"exit=(?P<exit>0|1|NOT_AVAILABLE); "
    r"reason=(?P<reason>.+)$"
)

BUNDLE_ARTIFACT_CONTRACT = {
    "Sampling frame": (
        "labs/ai-search/fixtures/fixed/frames.csv",
        "file",
    ),
    "Qualification and controls": (
        "labs/ai-search/fixtures/fixed/qualifications.csv",
        "file",
    ),
    "Controlled observation": (
        "labs/ai-search/fixtures/fixed",
        "fixture",
    ),
    "Source availability": (
        "labs/ai-search/fixtures/fixed/source-matrix.csv",
        "file",
    ),
    "Rollback": (
        "labs/ai-search/fixtures/rollback",
        "fixture",
    ),
}


def diagnostic(code: str, subject: str) -> str:
    clean = subject.replace("\n", " ").replace("\r", " ").replace("|", "/")
    return "{}|{}".format(code, clean)


def render_diagnostics(diagnostics: Sequence[str]) -> bytes:
    lines = sorted(set(diagnostics))
    return (("\n".join(lines) + "\n").encode("utf-8")) if lines else b""


def read_bytes(path: Path) -> bytes:
    try:
        return path.read_bytes()
    except OSError:
        return b""


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def valid_sha256(value: str) -> bool:
    return re.fullmatch(r"[0-9a-f]{64}", value) is not None


def ordered_record_sha256(
    row: Mapping[str, str], fields: Sequence[str]
) -> str:
    digest = hashlib.sha256()
    for field in fields:
        name = field.encode("utf-8")
        value = row[field].encode("utf-8")
        digest.update(len(name).to_bytes(8, "big"))
        digest.update(name)
        digest.update(len(value).to_bytes(8, "big"))
        digest.update(value)
    return digest.hexdigest()


SOURCE_OBSERVATION_FIELDS = (
    "source_surface",
    "feature_scope",
    "field_class",
    "field_name",
    "raw_display_value",
    "export_value",
    "normalized_value",
    "window_start",
    "window_end",
    "timezone",
    "observed_at",
    "aggregation_scope",
)


def parse_timestamp(
    value: str,
    subject: str,
    errors: List[str],
    allow_not_available: bool = False,
    diagnostic_code: str = "AI_FRAME_TIME_INVALID",
) -> Optional[datetime]:
    if allow_not_available and value == NOT_AVAILABLE:
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        errors.append(diagnostic(diagnostic_code, subject))
        return None
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        errors.append(diagnostic(diagnostic_code, subject))
        return None
    return parsed


def parse_positive_integer(
    value: str, subject: str, errors: List[str], allow_zero: bool = False
) -> Optional[int]:
    pattern = r"(?:0|[1-9][0-9]*)" if allow_zero else r"[1-9][0-9]*"
    if re.fullmatch(pattern, value) is None:
        errors.append(diagnostic("AI_FRAME_INTEGER_INVALID", subject))
        return None
    return int(value)


def valid_test_url(value: str) -> bool:
    parsed = urlsplit(value)
    return (
        parsed.scheme == "https"
        and bool(parsed.hostname)
        and parsed.hostname.endswith(".test")
        and not parsed.username
        and not parsed.password
        and not parsed.fragment
    )


def read_csv(
    directory: Path,
    filename: str,
    expected_fields: Tuple[str, ...],
    errors: List[str],
) -> List[Dict[str, str]]:
    path = directory / filename
    if not path.exists() or not path.is_file() or path.is_symlink():
        errors.append(diagnostic("DATA_FILE_MISSING", filename))
        return []
    try:
        payload = path.read_bytes()
        if b"\x00" in payload:
            raise UnicodeDecodeError("utf-8", payload, 0, 1, "NUL")
        text = payload.decode("utf-8")
        reader = csv.DictReader(io.StringIO(text, newline=""))
        if tuple(reader.fieldnames or ()) != expected_fields:
            errors.append(diagnostic("DATA_SCHEMA_INVALID", filename))
            return []
        rows = list(reader)
    except (OSError, UnicodeDecodeError, csv.Error):
        errors.append(diagnostic("DATA_ENCODING_INVALID", filename))
        return []
    if not rows:
        errors.append(diagnostic("DATA_REQUIRED_EMPTY", filename))
        return []
    if any(None in row or any(value is None for value in row.values()) for row in rows):
        errors.append(diagnostic("DATA_SCHEMA_INVALID", filename))
        return []
    return rows


def fixture_sha256(directory: Path) -> str:
    digest = hashlib.sha256()
    for filename in sorted(FIXTURE_FILES):
        name = filename.encode("utf-8")
        payload = read_bytes(directory / filename)
        digest.update(len(name).to_bytes(8, "big"))
        digest.update(name)
        digest.update(len(payload).to_bytes(8, "big"))
        digest.update(payload)
    return digest.hexdigest()


def sampling_frame_sha256(directory: Path) -> str:
    return hashlib.sha256(read_bytes(directory / "frames.csv")).hexdigest()


def directory_snapshot(directory: Path) -> Optional[Dict[str, bytes]]:
    if not directory.is_dir():
        return None
    snapshot: Dict[str, bytes] = {}
    for path in sorted(directory.rglob("*")):
        if path.is_symlink():
            return None
        if path.is_dir():
            continue
        if not path.is_file():
            return None
        relative = path.relative_to(directory).as_posix()
        snapshot[relative] = read_bytes(path)
    return snapshot


def exact_fixture_snapshot(directory: Path) -> Optional[Dict[str, bytes]]:
    if not directory.is_dir() or directory.is_symlink():
        return None
    try:
        entries = list(directory.iterdir())
    except OSError:
        return None
    if (
        {path.name for path in entries} != set(FIXTURE_FILES)
        or any(path.is_symlink() or not path.is_file() for path in entries)
    ):
        return None
    snapshot = directory_snapshot(directory)
    if snapshot is None or set(snapshot) != set(FIXTURE_FILES):
        return None
    return snapshot


def load_fixture(
    directory: Path,
) -> Tuple[Optional[Dict[str, List[Dict[str, str]]]], List[str]]:
    errors: List[str] = []
    if not directory.is_dir():
        return None, [diagnostic("DATA_FILE_MISSING", directory.name)]
    if exact_fixture_snapshot(directory) is None:
        errors.append(diagnostic("DATA_FILE_SET_MISMATCH", directory.name))
    data = {
        "frames": read_csv(directory, "frames.csv", FRAME_FIELDS, errors),
        "qualifications": read_csv(
            directory, "qualifications.csv", QUALIFICATION_FIELDS, errors
        ),
        "responses": read_csv(
            directory, "responses.csv", RESPONSE_FIELDS, errors
        ),
        "attributions": read_csv(
            directory, "attributions.csv", ATTRIBUTION_FIELDS, errors
        ),
        "outcomes": read_csv(
            directory, "outcomes.csv", OUTCOME_FIELDS, errors
        ),
        "source_matrix": read_csv(
            directory, "source-matrix.csv", SOURCE_FIELDS, errors
        ),
        "claims": read_csv(directory, "claims.csv", CLAIM_FIELDS, errors),
    }
    if errors:
        return None, sorted(set(errors))
    return data, []


def validate_frames(
    rows: Sequence[Dict[str, str]], errors: List[str]
) -> Dict[str, Dict[str, object]]:
    frame_map: Dict[str, Dict[str, object]] = {}
    natural_keys: Dict[Tuple[str, ...], str] = {}
    query_contracts: Dict[str, Tuple[str, ...]] = {}
    query_ids = {row["query_id"] for row in rows}

    for row_number, row in enumerate(rows, 2):
        frame_id = row["frame_id"] or "frames.csv:{}".format(row_number)
        if any(not row[field].strip() for field in FRAME_FIELDS):
            errors.append(diagnostic("AI_FRAME_REQUIRED_EMPTY", frame_id))
        if row["frame_id"] in frame_map:
            errors.append(diagnostic("AI_FRAME_KEY_DUPLICATE", row["frame_id"]))
            continue

        start = parse_timestamp(
            row["window_start"], "{}/window_start".format(frame_id), errors
        )
        end = parse_timestamp(
            row["window_end"], "{}/window_end".format(frame_id), errors
        )
        attempts = parse_positive_integer(
            row["scheduled_attempts"],
            "{}/scheduled_attempts".format(frame_id),
            errors,
        )
        followup = parse_positive_integer(
            row["followup_index"],
            "{}/followup_index".format(frame_id),
            errors,
            allow_zero=True,
        )
        if start is not None and end is not None and start >= end:
            errors.append(diagnostic("AI_FRAME_WINDOW_INVALID", frame_id))
        if attempts is not None and attempts != 3:
            errors.append(
                diagnostic("AI_FRAME_ATTEMPT_SET_MISMATCH", frame_id)
            )

        allowed_pairs = {
            "provider": {"GOOGLE"},
            "surface": {"AI_OVERVIEW", "AI_MODE"},
            "device": {"MOBILE"},
            "signed_in_state": {"SIGNED_IN", "SIGNED_OUT"},
            "labs_state": {"OFF"},
            "personalization_state": {"CONTROLLED"},
            "preferred_source_state": {"DEFAULT"},
            "session_policy": {
                "FRESH_SESSION_PER_ATTEMPT",
                "PINNED_PARENT_CONTEXT_PER_ATTEMPT",
            },
            "observation_scope": {"SYNTHETIC_CONTROLLED"},
            "frame_availability": {"AVAILABLE", NOT_AVAILABLE},
        }
        for field, values in allowed_pairs.items():
            if row[field] not in values:
                errors.append(
                    diagnostic(
                        "AI_FRAME_ENUM_INVALID", "{}/{}".format(frame_id, field)
                    )
                )
        if row["surface"] == "AI_MODE" and row["signed_in_state"] != "SIGNED_IN":
            errors.append(
                diagnostic("AI_FRAME_CONTEXT_DRIFT", "{}/signed_in".format(frame_id))
            )
        if row["protocol_version"] != FRAME_VERSION:
            errors.append(
                diagnostic("AI_FRAME_CONTEXT_DRIFT", "{}/protocol".format(frame_id))
            )
        if row["frame_availability"] == "AVAILABLE":
            if row["availability_reason"] != NOT_APPLICABLE:
                errors.append(
                    diagnostic("AI_FRAME_AVAILABILITY_INVALID", frame_id)
                )
        elif not row["availability_reason"] or row["availability_reason"] in {
            NOT_APPLICABLE,
            "TIMEOUT",
            "RATE_LIMIT",
        }:
            errors.append(diagnostic("AI_FRAME_AVAILABILITY_INVALID", frame_id))

        if followup == 0:
            if (
                row["parent_query_id"] != NOT_APPLICABLE
                or row["parent_frame_id"] != NOT_APPLICABLE
                or row["session_policy"] != "FRESH_SESSION_PER_ATTEMPT"
            ):
                errors.append(
                    diagnostic("AI_FRAME_FOLLOWUP_COLLAPSED", frame_id)
                )
        elif followup is not None:
            if (
                row["surface"] != "AI_MODE"
                or row["parent_query_id"] in {NOT_APPLICABLE, row["query_id"]}
                or row["parent_query_id"] not in query_ids
                or row["parent_frame_id"] in {
                    NOT_APPLICABLE,
                    row["frame_id"],
                }
                or row["session_policy"]
                != "PINNED_PARENT_CONTEXT_PER_ATTEMPT"
            ):
                errors.append(
                    diagnostic("AI_FRAME_FOLLOWUP_COLLAPSED", frame_id)
                )

        natural_key = tuple(
            row[field]
            for field in FRAME_FIELDS
            if field
            not in {
                "frame_id",
                "availability_reason",
            }
        )
        if natural_key in natural_keys:
            errors.append(
                diagnostic(
                    "AI_FRAME_KEY_DUPLICATE",
                    "{}/{}".format(natural_keys[natural_key], frame_id),
                )
            )
        else:
            natural_keys[natural_key] = frame_id

        query_contract = tuple(
            row[field]
            for field in (
                "exact_prompt",
                "locale",
                "country",
                "query_language",
                "ui_language",
                "provider",
                "device",
                "brand_entity_id",
                "brand_alias_policy_version",
                "task_id",
                "task_rubric_version",
                "protocol_version",
            )
        )
        previous = query_contracts.get(row["query_id"])
        if previous is not None and previous != query_contract:
            errors.append(
                diagnostic("AI_FRAME_CONTEXT_DRIFT", row["query_id"])
            )
        query_contracts[row["query_id"]] = query_contract

        frame_map[row["frame_id"]] = {
            **row,
            "_start": start,
            "_end": end,
            "_attempts": attempts,
            "_followup": followup,
        }

    followup_context_fields = (
        "study_id",
        "locale",
        "country",
        "query_language",
        "ui_language",
        "provider",
        "surface",
        "device",
        "signed_in_state",
        "labs_state",
        "personalization_state",
        "preferred_source_state",
        "observation_scope",
        "window_start",
        "window_end",
        "target_set_id",
        "brand_entity_id",
        "brand_alias_policy_version",
        "task_id",
        "task_rubric_version",
        "protocol_version",
        "frame_availability",
    )
    for frame_id, frame in frame_map.items():
        followup = frame.get("_followup")
        if not isinstance(followup, int) or followup == 0:
            continue
        parent = frame_map.get(str(frame["parent_frame_id"]))
        if (
            parent is None
            or parent["query_id"] != frame["parent_query_id"]
            or parent.get("_followup") != followup - 1
            or any(
                parent[field] != frame[field]
                for field in followup_context_fields
            )
        ):
            errors.append(
                diagnostic("AI_FRAME_FOLLOWUP_CONTEXT_INVALID", frame_id)
            )
    return frame_map


def validate_qualifications(
    rows: Sequence[Dict[str, str]],
    frame_map: Mapping[str, Dict[str, object]],
    errors: List[str],
) -> Dict[str, Dict[str, object]]:
    target_map: Dict[str, Dict[str, object]] = {}
    qualification_ids: set[str] = set()
    earliest_by_set: Dict[str, datetime] = {}
    providers_by_set: Dict[str, set[str]] = defaultdict(set)
    for frame in frame_map.values():
        target_set = str(frame["target_set_id"])
        providers_by_set[target_set].add(str(frame["provider"]))
        start = frame.get("_start")
        if isinstance(start, datetime):
            current = earliest_by_set.get(target_set)
            earliest_by_set[target_set] = (
                start if current is None or start < current else current
            )

    for row_number, row in enumerate(rows, 2):
        target_id = row["target_id"] or "qualifications.csv:{}".format(row_number)
        if any(not row[field].strip() for field in QUALIFICATION_FIELDS):
            errors.append(
                diagnostic("AI_QUALIFICATION_REQUIRED_EMPTY", target_id)
            )
        if row["qualification_id"] in qualification_ids or target_id in target_map:
            errors.append(
                diagnostic("AI_QUALIFICATION_KEY_DUPLICATE", target_id)
            )
            continue
        qualification_ids.add(row["qualification_id"])

        expected_providers = providers_by_set.get(row["target_set_id"], set())
        provider_match = expected_providers == {row["provider"]}
        if not provider_match:
            errors.append(
                diagnostic("AI_QUALIFICATION_PROVIDER_MISMATCH", target_id)
            )
        if not valid_test_url(row["target_url"]) or not valid_test_url(
            row["declared_canonical"]
        ):
            errors.append(
                diagnostic("AI_QUALIFICATION_URL_INVALID", target_id)
            )
        registered = parse_timestamp(
            row["registered_at"], "{}/registered_at".format(target_id), errors
        )
        checked = parse_timestamp(
            row["checked_at"], "{}/checked_at".format(target_id), errors
        )
        earliest = earliest_by_set.get(row["target_set_id"])
        if (
            registered is not None
            and checked is not None
            and (
                registered > checked
                or (earliest is not None and checked >= earliest)
            )
        ):
            errors.append(
                diagnostic("AI_QUALIFICATION_TIME_LEAK", target_id)
            )

        unavailable_fields = (
            "http_status",
            "robots_allowed",
            "index_directive",
            "snippet_directive",
            "index_observation_state",
            "search_gen_ai_property_state",
            "search_gen_ai_effective_state",
        )
        if any(row[field] == NOT_AVAILABLE for field in unavailable_fields):
            computed = NOT_AVAILABLE
            if any(row[field] != NOT_AVAILABLE for field in unavailable_fields):
                errors.append(
                    diagnostic(
                        "AI_QUALIFICATION_STATE_INVALID", target_id
                    )
                )
            if row["evidence_ref"] != NOT_AVAILABLE or row["evidence_sha256"] != NOT_AVAILABLE:
                errors.append(
                    diagnostic(
                        "AI_QUALIFICATION_EVIDENCE_INVALID", target_id
                    )
                )
        else:
            declared_property_state = row["search_gen_ai_property_state"]
            effective_property_state = row["search_gen_ai_effective_state"]
            if (
                declared_property_state
                not in {"INCLUDE", "EXCLUDE", "INHERIT"}
                or effective_property_state not in {"INCLUDE", "EXCLUDE"}
                or (
                    declared_property_state in {"INCLUDE", "EXCLUDE"}
                    and effective_property_state != declared_property_state
                )
            ):
                errors.append(
                    diagnostic(
                        "AI_QUALIFICATION_EFFECTIVE_STATE_INVALID",
                        target_id,
                    )
                )
            crawl = row["http_status"] == "200" and row["robots_allowed"] == "true"
            index = (
                crawl
                and row["index_directive"] == "INDEX"
                and row["index_observation_state"] == "INDEXED"
            )
            search_ai = (
                index
                and row["snippet_directive"] == "ALLOW"
                and effective_property_state == "INCLUDE"
                and provider_match
            )
            computed = "QUALIFIED" if search_ai else "DISQUALIFIED"
            expected_axes = (
                "QUALIFIED" if crawl else "DISQUALIFIED",
                "QUALIFIED" if index else "DISQUALIFIED",
                "QUALIFIED" if search_ai else "DISQUALIFIED",
            )
            observed_axes = (
                row["crawl_qualification"],
                row["index_qualification"],
                row["search_ai_qualification"],
            )
            if expected_axes != observed_axes:
                errors.append(
                    diagnostic(
                        "AI_QUALIFICATION_STATE_INVALID", target_id
                    )
                )
            if (
                not valid_sha256(row["evidence_sha256"])
                or sha256_text(row["evidence_ref"]) != row["evidence_sha256"]
            ):
                errors.append(
                    diagnostic(
                        "AI_QUALIFICATION_EVIDENCE_INVALID", target_id
                    )
                )
        if row["search_ai_qualification"] != computed:
            errors.append(
                diagnostic("AI_QUALIFICATION_STATE_INVALID", target_id)
            )
        target_map[target_id] = {
            **row,
            "_registered": registered,
            "_checked": checked,
            "_computed": computed,
        }

    expected_sets = {str(frame["target_set_id"]) for frame in frame_map.values()}
    observed_sets = {str(row["target_set_id"]) for row in target_map.values()}
    for target_set in sorted(expected_sets - observed_sets):
        errors.append(
            diagnostic("AI_QUALIFICATION_ROSTER_MISSING", target_set)
        )
    return target_map


def validate_responses(
    rows: Sequence[Dict[str, str]],
    frame_map: Mapping[str, Dict[str, object]],
    errors: List[str],
) -> Tuple[
    Dict[str, Dict[str, object]],
    Dict[str, List[Dict[str, object]]],
]:
    response_map: Dict[str, Dict[str, object]] = {}
    by_frame: Dict[str, List[Dict[str, object]]] = defaultdict(list)

    for row_number, row in enumerate(rows, 2):
        attempt_id = row["attempt_id"] or "responses.csv:{}".format(row_number)
        if any(not row[field].strip() for field in RESPONSE_FIELDS):
            errors.append(diagnostic("AI_RESPONSE_REQUIRED_EMPTY", attempt_id))
        if attempt_id in response_map:
            errors.append(diagnostic("AI_RESPONSE_RETRY_DOUBLE_COUNTED", attempt_id))
            continue
        frame = frame_map.get(row["frame_id"])
        if frame is None:
            errors.append(diagnostic("AI_RESPONSE_FRAME_UNKNOWN", attempt_id))
            continue
        attempt_index = parse_positive_integer(
            row["attempt_index"], "{}/attempt_index".format(attempt_id), errors
        )
        scheduled = parse_timestamp(
            row["scheduled_at"], "{}/scheduled_at".format(attempt_id), errors
        )
        attempted = parse_timestamp(
            row["attempted_at"],
            "{}/attempted_at".format(attempt_id),
            errors,
            allow_not_available=True,
        )
        observed = parse_timestamp(
            row["observed_at"],
            "{}/observed_at".format(attempt_id),
            errors,
            allow_not_available=True,
        )
        start = frame.get("_start")
        end = frame.get("_end")
        if isinstance(start, datetime) and isinstance(end, datetime):
            for timestamp in (scheduled, attempted, observed):
                if isinstance(timestamp, datetime) and not (
                    start <= timestamp < end
                ):
                    errors.append(
                        diagnostic(
                            "AI_RESPONSE_TIME_OUTSIDE_WINDOW", attempt_id
                        )
                    )
        if attempted is not None and scheduled is not None and attempted < scheduled:
            errors.append(
                diagnostic("AI_RESPONSE_TIME_OUTSIDE_WINDOW", attempt_id)
            )
        if observed is not None and attempted is not None and observed < attempted:
            errors.append(
                diagnostic("AI_RESPONSE_TIME_OUTSIDE_WINDOW", attempt_id)
            )

        observation_status = row["observation_status"]
        response_status = row["response_status"]
        scan_status = row["reference_scan_status"]
        if observation_status not in {"OBSERVED", "MISSING", NOT_AVAILABLE}:
            errors.append(
                diagnostic("AI_RESPONSE_STATE_INVALID", attempt_id)
            )
        if response_status not in {
            "ANSWER",
            "NO_AI_ANSWER",
            "REFUSAL",
            "SURFACE_ERROR",
            NOT_APPLICABLE,
        }:
            errors.append(
                diagnostic("AI_RESPONSE_STATE_INVALID", attempt_id)
            )
        if scan_status not in {"OBSERVED", "MISSING", NOT_APPLICABLE}:
            errors.append(
                diagnostic("AI_RESPONSE_SCAN_INVALID", attempt_id)
            )

        if response_status == "NO_AI_ANSWER" and observation_status != "OBSERVED":
            errors.append(
                diagnostic("AI_RESPONSE_NO_ANSWER_AS_MISSING", attempt_id)
            )
        if response_status == "REFUSAL" and observation_status != "OBSERVED":
            errors.append(
                diagnostic("AI_RESPONSE_REFUSAL_AS_MISSING", attempt_id)
            )

        if observation_status == "OBSERVED":
            if response_status == NOT_APPLICABLE or attempted is None or observed is None:
                errors.append(
                    diagnostic("AI_RESPONSE_STATE_INVALID", attempt_id)
                )
            if (
                row["response_text"] in {NOT_AVAILABLE, NOT_APPLICABLE}
                or sha256_text(row["response_text"]) != row["response_sha256"]
            ):
                errors.append(
                    diagnostic("AI_RESPONSE_ARTIFACT_HASH_MISMATCH", attempt_id)
                )
            if (
                row["screenshot_ref"] in {NOT_AVAILABLE, NOT_APPLICABLE}
                or sha256_text(row["screenshot_ref"]) != row["screenshot_sha256"]
            ):
                errors.append(
                    diagnostic("AI_RESPONSE_ARTIFACT_HASH_MISMATCH", attempt_id)
                )
            if response_status == "ANSWER" and scan_status not in {
                "OBSERVED",
                "MISSING",
            }:
                errors.append(
                    diagnostic("AI_RESPONSE_SCAN_INVALID", attempt_id)
                )
            if response_status != "ANSWER" and scan_status != NOT_APPLICABLE:
                errors.append(
                    diagnostic("AI_RESPONSE_SCAN_INVALID", attempt_id)
                )
            if row["reason_code"] != NOT_APPLICABLE:
                errors.append(
                    diagnostic("AI_RESPONSE_REASON_INVALID", attempt_id)
                )
        elif observation_status == "MISSING":
            if response_status in {"NO_AI_ANSWER", "REFUSAL"}:
                pass
            elif response_status != NOT_APPLICABLE:
                errors.append(
                    diagnostic("AI_RESPONSE_STATE_INVALID", attempt_id)
                )
            if (
                attempted is None
                or observed is not None
                or scan_status != "MISSING"
                or any(
                    row[field] != NOT_AVAILABLE
                    for field in (
                        "response_text",
                        "response_sha256",
                        "screenshot_ref",
                        "screenshot_sha256",
                    )
                )
            ):
                errors.append(
                    diagnostic("AI_RESPONSE_MISSING_AS_ZERO", attempt_id)
                )
            if row["reason_code"] in {NOT_APPLICABLE, NOT_AVAILABLE, ""}:
                errors.append(
                    diagnostic("AI_RESPONSE_REASON_INVALID", attempt_id)
                )
        else:
            if frame["frame_availability"] != NOT_AVAILABLE:
                errors.append(
                    diagnostic("AI_RESPONSE_NOT_AVAILABLE_UNDECLARED", attempt_id)
                )
            if (
                attempted is not None
                or observed is not None
                or response_status != NOT_APPLICABLE
                or scan_status != NOT_APPLICABLE
                or any(
                    row[field] != NOT_AVAILABLE
                    for field in (
                        "response_text",
                        "response_sha256",
                        "screenshot_ref",
                        "screenshot_sha256",
                    )
                )
            ):
                errors.append(
                    diagnostic("AI_RESPONSE_NOT_AVAILABLE_INVALID", attempt_id)
                )
            if row["reason_code"] != "FRAME_NOT_AVAILABLE":
                errors.append(
                    diagnostic("AI_RESPONSE_REASON_INVALID", attempt_id)
                )
        if row["collector_version"] != COLLECTOR_VERSION:
            errors.append(
                diagnostic("AI_RESPONSE_COLLECTOR_INVALID", attempt_id)
            )

        normalized: Dict[str, object] = {
            **row,
            "_attempt_index": attempt_index,
            "_scheduled": scheduled,
            "_attempted": attempted,
            "_observed": observed,
        }
        response_map[attempt_id] = normalized
        by_frame[row["frame_id"]].append(normalized)

    for attempt_id, response in response_map.items():
        frame = frame_map[str(response["frame_id"])]
        followup = frame.get("_followup")
        if isinstance(followup, int) and followup > 0:
            parent = response_map.get(str(response["parent_attempt_id"]))
            if (
                parent is None
                or parent["frame_id"] != frame["parent_frame_id"]
                or parent["attempt_id"] == attempt_id
                or parent["observation_status"] != "OBSERVED"
                or parent["response_status"] != "ANSWER"
                or response["parent_response_sha256"]
                != parent["response_sha256"]
                or not valid_sha256(
                    str(response["parent_response_sha256"])
                )
                or (
                    isinstance(parent.get("_observed"), datetime)
                    and isinstance(response.get("_attempted"), datetime)
                    and parent["_observed"] > response["_attempted"]
                )
            ):
                errors.append(
                    diagnostic(
                        "AI_RESPONSE_PARENT_CONTEXT_INVALID", attempt_id
                    )
                )
        elif (
            response["parent_attempt_id"] != NOT_APPLICABLE
            or response["parent_response_sha256"] != NOT_APPLICABLE
        ):
            errors.append(
                diagnostic("AI_RESPONSE_PARENT_CONTEXT_INVALID", attempt_id)
            )

    for frame_id, frame in frame_map.items():
        attempts = by_frame.get(frame_id, [])
        scheduled_count = frame.get("_attempts")
        observed_indexes = [
            attempt.get("_attempt_index")
            for attempt in attempts
            if isinstance(attempt.get("_attempt_index"), int)
        ]
        expected_indexes = (
            list(range(1, scheduled_count + 1))
            if isinstance(scheduled_count, int)
            else []
        )
        if sorted(observed_indexes) != expected_indexes:
            errors.append(
                diagnostic("AI_FRAME_ATTEMPT_SET_MISMATCH", frame_id)
            )
        if len(set(observed_indexes)) != len(observed_indexes):
            errors.append(
                diagnostic("AI_RESPONSE_RETRY_DOUBLE_COUNTED", frame_id)
            )
        if frame["frame_availability"] == "AVAILABLE" and any(
            attempt["observation_status"] == NOT_AVAILABLE for attempt in attempts
        ):
            errors.append(
                diagnostic("AI_RESPONSE_NOT_AVAILABLE_UNDECLARED", frame_id)
            )
        if frame["frame_availability"] == NOT_AVAILABLE and any(
            attempt["observation_status"] != NOT_AVAILABLE for attempt in attempts
        ):
            errors.append(
                diagnostic("AI_RESPONSE_NOT_AVAILABLE_INVALID", frame_id)
            )
    return response_map, by_frame


def validate_attributions(
    rows: Sequence[Dict[str, str]],
    response_map: Mapping[str, Dict[str, object]],
    frame_map: Mapping[str, Dict[str, object]],
    target_map: Mapping[str, Dict[str, object]],
    errors: List[str],
) -> Dict[str, List[Dict[str, object]]]:
    by_attempt: Dict[str, List[Dict[str, object]]] = defaultdict(list)
    attribution_ids: set[str] = set()
    edge_keys: set[Tuple[str, int]] = set()
    marker_only = False
    link_only = False

    for row_number, row in enumerate(rows, 2):
        attribution_id = row["attribution_id"] or "attributions.csv:{}".format(
            row_number
        )
        if any(not row[field].strip() for field in ATTRIBUTION_FIELDS):
            errors.append(
                diagnostic("AI_REFERENCE_REQUIRED_EMPTY", attribution_id)
            )
        if attribution_id in attribution_ids:
            errors.append(
                diagnostic("AI_REFERENCE_KEY_DUPLICATE", attribution_id)
            )
            continue
        attribution_ids.add(attribution_id)
        response = response_map.get(row["attempt_id"])
        if (
            response is None
            or response["observation_status"] != "OBSERVED"
            or response["response_status"] != "ANSWER"
            or response["reference_scan_status"] != "OBSERVED"
        ):
            errors.append(
                diagnostic("AI_REFERENCE_ORPHAN", attribution_id)
            )
            continue
        target = target_map.get(row["target_id"])
        if target is None:
            errors.append(
                diagnostic("AI_REFERENCE_TARGET_UNKNOWN", attribution_id)
            )
            continue
        frame = frame_map.get(str(response["frame_id"]))
        if (
            frame is None
            or target["target_set_id"] != frame["target_set_id"]
        ):
            errors.append(
                diagnostic(
                    "AI_REFERENCE_TARGET_SET_MISMATCH", attribution_id
                )
            )
        expected_target_match = (
            "MATCHED_BRAND"
            if frame is not None
            and target["brand_entity_id"] == frame["brand_entity_id"]
            else "MATCHED_REGISTERED"
        )
        if row["target_match_status"] != expected_target_match:
            errors.append(
                diagnostic(
                    "AI_REFERENCE_TARGET_MATCH_INVALID", attribution_id
                )
            )
        marker = row["attribution_marker_present"] == "true"
        link = row["clickable_link_present"] == "true"
        if row["attribution_marker_present"] not in {"true", "false"} or row[
            "clickable_link_present"
        ] not in {"true", "false"}:
            errors.append(
                diagnostic("AI_REFERENCE_BOOLEAN_INVALID", attribution_id)
            )
        if not marker and not link:
            errors.append(
                diagnostic("AI_REFERENCE_EMPTY_EDGE", attribution_id)
            )
        marker_only = marker_only or (marker and not link)
        link_only = link_only or (link and not marker)
        ordinal = parse_positive_integer(
            row["edge_ordinal"],
            "{}/edge_ordinal".format(attribution_id),
            errors,
        )
        if ordinal is not None:
            edge_key = (row["attempt_id"], ordinal)
            if edge_key in edge_keys:
                errors.append(
                    diagnostic("AI_REFERENCE_KEY_DUPLICATE", attribution_id)
                )
            edge_keys.add(edge_key)

        if link:
            if (
                not valid_test_url(row["raw_target_url"])
                or not valid_test_url(row["normalized_target_url"])
                or row["normalized_target_url"] != target["declared_canonical"]
            ):
                errors.append(
                    diagnostic("AI_REFERENCE_URL_REQUIRED", attribution_id)
                )
        elif (
            row["raw_target_url"] != NOT_APPLICABLE
            or row["normalized_target_url"] != NOT_APPLICABLE
        ):
            errors.append(
                diagnostic("AI_REFERENCE_URL_REQUIRED", attribution_id)
            )
        if target["_computed"] != "QUALIFIED":
            errors.append(
                diagnostic(
                    "AI_QUALIFICATION_SELECTION_LEAK", attribution_id
                )
            )
        response_frame = str(response["frame_id"])
        if row["artifact_locator"] != response["screenshot_ref"]:
            errors.append(
                diagnostic("AI_REFERENCE_ARTIFACT_MISMATCH", attribution_id)
            )
        if row["adjudication_status"] != "PASS":
            errors.append(
                diagnostic("AI_REFERENCE_ADJUDICATION_INVALID", attribution_id)
            )
        normalized = {
            **row,
            "_marker": marker,
            "_link": link,
            "_ordinal": ordinal,
            "_target": target,
            "_frame_id": response_frame,
        }
        by_attempt[row["attempt_id"]].append(normalized)

    if not marker_only or not link_only:
        errors.append(diagnostic("AI_REFERENCE_AXES_COLLAPSED", "fixture"))
    return by_attempt


def validate_outcomes(
    rows: Sequence[Dict[str, str]],
    response_map: Mapping[str, Dict[str, object]],
    frame_map: Mapping[str, Dict[str, object]],
    errors: List[str],
) -> Dict[str, Dict[str, Dict[str, object]]]:
    by_attempt: Dict[str, Dict[str, Dict[str, object]]] = defaultdict(dict)
    outcome_ids: set[str] = set()

    for row_number, row in enumerate(rows, 2):
        outcome_id = row["outcome_id"] or "outcomes.csv:{}".format(row_number)
        if any(not row[field].strip() for field in OUTCOME_FIELDS):
            errors.append(diagnostic("AI_OUTCOME_REQUIRED_EMPTY", outcome_id))
        if outcome_id in outcome_ids:
            errors.append(diagnostic("AI_OUTCOME_KEY_DUPLICATE", outcome_id))
            continue
        outcome_ids.add(outcome_id)
        response = response_map.get(row["attempt_id"])
        if response is None:
            errors.append(diagnostic("AI_OUTCOME_ORPHAN", outcome_id))
            continue
        frame = frame_map[str(response["frame_id"])]
        outcome_type = row["outcome_type"]
        if outcome_type not in {"BRAND_MENTION", "TASK_RUBRIC"}:
            errors.append(diagnostic("AI_OUTCOME_TYPE_INVALID", outcome_id))
            continue
        if outcome_type in by_attempt[row["attempt_id"]]:
            errors.append(diagnostic("AI_OUTCOME_KEY_DUPLICATE", outcome_id))
            continue
        expected_subject = (
            frame["brand_entity_id"]
            if outcome_type == "BRAND_MENTION"
            else frame["task_id"]
        )
        expected_rubric = (
            frame["brand_alias_policy_version"]
            if outcome_type == "BRAND_MENTION"
            else frame["task_rubric_version"]
        )
        if row["subject_id"] != expected_subject or row["rubric_version"] != expected_rubric:
            errors.append(
                diagnostic("AI_OUTCOME_RUBRIC_MISMATCH", outcome_id)
            )

        observation_status = str(response["observation_status"])
        response_status = str(response["response_status"])
        measurement = row["measurement_status"]
        value = row["outcome_value"]
        if observation_status == "OBSERVED" and response_status == "ANSWER":
            allowed_values = (
                {"PRESENT", "ABSENT", "UNDETERMINED"}
                if outcome_type == "BRAND_MENTION"
                else {"PASS", "FAIL", "UNDETERMINED"}
            )
            assessed = parse_timestamp(
                row["assessed_at"],
                "{}/assessed_at".format(outcome_id),
                errors,
            )
            observed = response.get("_observed")
            start = frame.get("_start")
            end = frame.get("_end")
            if (
                measurement != "OBSERVED"
                or value not in allowed_values
                or row["assessment_method"] != "SYNTHETIC_RUBRIC"
                or row["assessor"] in {NOT_AVAILABLE, NOT_APPLICABLE, ""}
                or row["evidence_locator"]
                != "synthetic://responses/{}".format(row["attempt_id"])
                or (
                    isinstance(assessed, datetime)
                    and isinstance(observed, datetime)
                    and assessed < observed
                )
                or (
                    isinstance(assessed, datetime)
                    and isinstance(start, datetime)
                    and isinstance(end, datetime)
                    and not (start <= assessed < end)
                )
            ):
                errors.append(
                    diagnostic("AI_OUTCOME_RUBRIC_MISMATCH", outcome_id)
                )
        elif observation_status == "OBSERVED":
            if (
                measurement != NOT_APPLICABLE
                or value != NOT_APPLICABLE
                or any(
                    row[field] != NOT_AVAILABLE
                    for field in ("evidence_locator", "assessor", "assessed_at")
                )
                or row["assessment_method"] != NOT_APPLICABLE
            ):
                errors.append(
                    diagnostic("AI_OUTCOME_NOT_APPLICABLE_INVALID", outcome_id)
                )
        elif observation_status == "MISSING":
            if (
                measurement != "MISSING"
                or value != NOT_AVAILABLE
                or any(
                    row[field] != NOT_AVAILABLE
                    for field in ("evidence_locator", "assessor", "assessed_at")
                )
                or row["assessment_method"] != NOT_APPLICABLE
            ):
                errors.append(
                    diagnostic("AI_OUTCOME_NO_DATA_AS_ZERO", outcome_id)
                )
        else:
            if (
                measurement != NOT_AVAILABLE
                or value != NOT_AVAILABLE
                or any(
                    row[field] != NOT_AVAILABLE
                    for field in ("evidence_locator", "assessor", "assessed_at")
                )
                or row["assessment_method"] != NOT_APPLICABLE
            ):
                errors.append(
                    diagnostic("AI_OUTCOME_NO_DATA_AS_ZERO", outcome_id)
                )
        by_attempt[row["attempt_id"]][outcome_type] = {**row}

    for attempt_id in response_map:
        if set(by_attempt.get(attempt_id, {})) != {
            "BRAND_MENTION",
            "TASK_RUBRIC",
        }:
            errors.append(
                diagnostic("AI_OUTCOME_SET_MISMATCH", attempt_id)
            )
    return by_attempt


def validate_source_matrix(
    rows: Sequence[Dict[str, str]], errors: List[str]
) -> Dict[str, Dict[str, str]]:
    source_map: Dict[str, Dict[str, str]] = {}
    source_checked_date = date.fromisoformat(SOURCE_CHECKED_AT)
    for row_number, row in enumerate(rows, 2):
        row_id = row["source_row_id"] or "source-matrix.csv:{}".format(row_number)
        if any(not row[field].strip() for field in SOURCE_FIELDS):
            errors.append(diagnostic("AI_SOURCE_REQUIRED_EMPTY", row_id))
        if row_id in source_map:
            errors.append(diagnostic("AI_SOURCE_KEY_DUPLICATE", row_id))
            continue
        source_map[row_id] = row
        start: Optional[date] = None
        end: Optional[date] = None
        try:
            start = date.fromisoformat(row["window_start"])
            end = date.fromisoformat(row["window_end"])
            if start > end:
                raise ValueError
        except ValueError:
            errors.append(diagnostic("AI_SOURCE_WINDOW_INVALID", row_id))
        observed_at = parse_timestamp(
            row["observed_at"],
            "{}/observed_at".format(row_id),
            errors,
            diagnostic_code="AI_SOURCE_TIME_INVALID",
        )
        if (
            observed_at is not None
            and end is not None
            and not (end <= observed_at.date() <= source_checked_date)
        ):
            errors.append(diagnostic("AI_SOURCE_TIME_INVALID", row_id))

        contract_ref = row["contract_ref"]
        observation_ref = row["observation_ref"]
        observation_sha256 = row["observation_sha256"]
        if not (
            contract_ref.startswith("https://")
            or contract_ref == NOT_APPLICABLE
        ):
            errors.append(diagnostic("AI_SOURCE_EVIDENCE_INVALID", row_id))
        if (
            not observation_ref.startswith("synthetic://")
            or not valid_sha256(observation_sha256)
            or observation_sha256
            != ordered_record_sha256(row, SOURCE_OBSERVATION_FIELDS)
        ):
            errors.append(diagnostic("AI_SOURCE_EVIDENCE_INVALID", row_id))

        expected = SOURCE_SEMANTIC_CONTRACT.get(row_id)
        actual = (
            row["source_surface"],
            row["field_name"],
            row["availability_state"],
            row["finalization_state"],
            row["normalized_value"],
            row["overlap_group"],
            row["decision_use"],
        )
        if expected is None or actual != expected:
            errors.append(diagnostic("AI_SOURCE_CONTRACT_MISMATCH", row_id))
        if (
            SOURCE_CONTRACT_SHA256.get(row_id)
            != ordered_record_sha256(row, SOURCE_FIELDS[1:])
        ):
            errors.append(diagnostic("AI_SOURCE_CONTRACT_MISMATCH", row_id))
        if (
            row["raw_display_value"] in {"~", "-"}
            and row["export_value"] == "0"
            and row["normalized_value"] != NOT_AVAILABLE
        ):
            errors.append(
                diagnostic("AI_SOURCE_EXPORT_ZERO_AS_OBSERVED", row_id)
            )
    missing = set(SOURCE_CONTRACT_SHA256) - set(source_map)
    extra = set(source_map) - set(SOURCE_CONTRACT_SHA256)
    for row_id in sorted(missing | extra):
        errors.append(diagnostic("AI_SOURCE_SET_MISMATCH", row_id))

    ai_row = source_map.get("SM1")
    web_row = source_map.get("SM2")
    if (
        ai_row is not None
        and web_row is not None
        and (
            ai_row["overlap_group"] != web_row["overlap_group"]
            or web_row["decision_use"] != "OVERLAPS_NOT_ADDITIVE"
        )
    ):
        errors.append(
            diagnostic("AI_SOURCE_OVERLAP_DOUBLE_COUNTED", "SM1/SM2")
        )
    if source_map.get("SM6", {}).get("availability_state") != NOT_AVAILABLE:
        errors.append(
            diagnostic("AI_SOURCE_QUERY_ATTRIBUTION_FABRICATED", "SM6")
        )
    if source_map.get("SM7", {}).get("availability_state") != "NOT_DOCUMENTED":
        errors.append(
            diagnostic("AI_SOURCE_FEATURE_SPLIT_FABRICATED", "SM7")
        )
    if source_map.get("SM8", {}).get("availability_state") != "EXCLUDED":
        errors.append(
            diagnostic("AI_SOURCE_LABS_PRODUCTION_MIXED", "SM8")
        )
    if source_map.get("SM9", {}).get("finalization_state") != "PRELIMINARY":
        errors.append(
            diagnostic("AI_SOURCE_PRELIMINARY_AS_FINAL", "SM9")
        )
    return source_map


def format_rate(numerator: int, denominator: int) -> str:
    if denominator <= 0:
        return NOT_APPLICABLE
    value = Decimal(numerator) / Decimal(denominator)
    return format(value.quantize(RATE_QUANTUM, rounding=ROUND_HALF_UP), "f")


def unavailable_metric(limitation: str) -> Dict[str, str]:
    return {
        "numerator": NOT_AVAILABLE,
        "denominator": NOT_AVAILABLE,
        "lower": NOT_AVAILABLE,
        "upper": NOT_AVAILABLE,
        "status": NOT_AVAILABLE,
        "limitation": limitation,
    }


def observed_metric(
    numerator: int,
    denominator: int,
    limitation: str,
    status: str = "DESCRIPTIVE_ONLY",
    upper_numerator: Optional[int] = None,
) -> Dict[str, str]:
    if denominator <= 0:
        return {
            "numerator": NOT_APPLICABLE,
            "denominator": NOT_APPLICABLE,
            "lower": NOT_APPLICABLE,
            "upper": NOT_APPLICABLE,
            "status": NOT_APPLICABLE,
            "limitation": limitation,
        }
    upper_value = numerator if upper_numerator is None else upper_numerator
    return {
        "numerator": str(numerator),
        "denominator": str(denominator),
        "lower": format_rate(numerator, denominator),
        "upper": format_rate(upper_value, denominator),
        "status": status,
        "limitation": limitation,
    }


def conditional_metric(
    numerator: int,
    unknown: int,
    denominator: int,
    limitation: str,
) -> Dict[str, str]:
    if denominator > 0 and unknown == denominator:
        return {
            "numerator": NOT_AVAILABLE,
            "denominator": str(denominator),
            "lower": NOT_AVAILABLE,
            "upper": NOT_AVAILABLE,
            "status": "NO_DATA",
            "limitation": limitation,
        }
    return observed_metric(
        numerator,
        denominator,
        limitation,
        upper_numerator=numerator + unknown,
    )


def compute_claims(
    frame_map: Mapping[str, Dict[str, object]],
    by_frame: Mapping[str, List[Dict[str, object]]],
    target_map: Mapping[str, Dict[str, object]],
    attributions: Mapping[str, List[Dict[str, object]]],
    outcomes: Mapping[str, Dict[str, Dict[str, object]]],
) -> Tuple[Dict[Tuple[str, str], Dict[str, str]], Dict[str, Dict[str, int]]]:
    actual: Dict[Tuple[str, str], Dict[str, str]] = {}
    stats: Dict[str, Dict[str, int]] = {}
    for frame_id in sorted(frame_map):
        frame = frame_map[frame_id]
        attempts = by_frame.get(frame_id, [])
        scheduled = int(frame.get("_attempts") or 0)
        observed = sum(
            attempt["observation_status"] == "OBSERVED" for attempt in attempts
        )
        missing = sum(
            attempt["observation_status"] == "MISSING" for attempt in attempts
        )
        unavailable = sum(
            attempt["observation_status"] == NOT_AVAILABLE
            for attempt in attempts
        )
        answer_attempts = [
            attempt
            for attempt in attempts
            if attempt["observation_status"] == "OBSERVED"
            and attempt["response_status"] == "ANSWER"
        ]
        answers = len(answer_attempts)
        no_answer = sum(
            attempt["response_status"] == "NO_AI_ANSWER" for attempt in attempts
        )
        refusals = sum(
            attempt["response_status"] == "REFUSAL" for attempt in attempts
        )
        surface_errors = sum(
            attempt["response_status"] == "SURFACE_ERROR" for attempt in attempts
        )
        available = scheduled - unavailable
        brand_target = next(
            (
                target
                for target in target_map.values()
                if target["target_set_id"] == frame["target_set_id"]
                and target["brand_entity_id"] == frame["brand_entity_id"]
                and target["provider"] == frame["provider"]
            ),
            None,
        )

        if frame["frame_availability"] == NOT_AVAILABLE:
            for metric_id in FRAME_METRICS:
                actual[(frame_id, metric_id)] = unavailable_metric(
                    "source_not_available"
                )
        else:
            qualified = (
                brand_target is not None
                and brand_target.get("_computed") == "QUALIFIED"
            )
            actual[(frame_id, "QUALIFICATION")] = observed_metric(
                1 if qualified else 0,
                1,
                METRIC_LIMITATIONS["QUALIFICATION"],
                status="PASS" if qualified else "FAIL",
            )
            actual[(frame_id, "COLLECTION_COVERAGE")] = observed_metric(
                observed,
                available,
                METRIC_LIMITATIONS["COLLECTION_COVERAGE"],
            )
            actual[(frame_id, "ANSWER_PREVALENCE")] = observed_metric(
                answers,
                available,
                METRIC_LIMITATIONS["ANSWER_PREVALENCE"],
                upper_numerator=answers + missing,
            )

            marker_count = 0
            link_count = 0
            target_link_count = 0
            brand_count = 0
            task_pass_count = 0
            scan_missing_count = 0
            brand_undetermined_count = 0
            task_undetermined_count = 0
            for attempt in answer_attempts:
                attempt_id = str(attempt["attempt_id"])
                edges = attributions.get(attempt_id, [])
                scan_missing_count += int(
                    attempt["reference_scan_status"] == "MISSING"
                )
                marker_count += int(any(bool(edge["_marker"]) for edge in edges))
                link_count += int(any(bool(edge["_link"]) for edge in edges))
                target_link_count += int(
                    any(
                        bool(edge["_link"])
                        and edge["_target"]["brand_entity_id"]
                        == frame["brand_entity_id"]
                        for edge in edges
                    )
                )
                attempt_outcomes = outcomes.get(attempt_id, {})
                brand_count += int(
                    attempt_outcomes.get("BRAND_MENTION", {}).get("outcome_value")
                    == "PRESENT"
                )
                task_pass_count += int(
                    attempt_outcomes.get("TASK_RUBRIC", {}).get("outcome_value")
                    == "PASS"
                )
                brand_undetermined_count += int(
                    attempt_outcomes.get("BRAND_MENTION", {}).get(
                        "outcome_value"
                    )
                    == "UNDETERMINED"
                )
                task_undetermined_count += int(
                    attempt_outcomes.get("TASK_RUBRIC", {}).get(
                        "outcome_value"
                    )
                    == "UNDETERMINED"
                )
            conditional_values = {
                "SOURCE_ATTRIBUTION": (marker_count, scan_missing_count),
                "CLICKABLE_LINK": (link_count, scan_missing_count),
                "TARGET_LINK": (target_link_count, scan_missing_count),
                "BRAND_MENTION": (
                    brand_count,
                    brand_undetermined_count,
                ),
                "TASK_RUBRIC_PASS": (
                    task_pass_count,
                    task_undetermined_count,
                ),
            }
            for metric_id, (numerator, unknown) in conditional_values.items():
                actual[(frame_id, metric_id)] = conditional_metric(
                    numerator,
                    unknown,
                    answers,
                    METRIC_LIMITATIONS[metric_id],
                )
        scan_missing_count = sum(
            attempt["observation_status"] == "OBSERVED"
            and attempt["response_status"] == "ANSWER"
            and attempt["reference_scan_status"] == "MISSING"
            for attempt in attempts
        )
        brand_undetermined_count = sum(
            outcomes.get(str(attempt["attempt_id"]), {})
            .get("BRAND_MENTION", {})
            .get("outcome_value")
            == "UNDETERMINED"
            for attempt in answer_attempts
        )
        task_undetermined_count = sum(
            outcomes.get(str(attempt["attempt_id"]), {})
            .get("TASK_RUBRIC", {})
            .get("outcome_value")
            == "UNDETERMINED"
            for attempt in answer_attempts
        )
        stats[frame_id] = {
            "scheduled": scheduled,
            "available": available,
            "observed": observed,
            "missing": missing,
            "not_available": unavailable,
            "answer": answers,
            "no_ai_answer": no_answer,
            "refusal": refusals,
            "surface_error": surface_errors,
            "scan_missing": scan_missing_count,
            "brand_undetermined": brand_undetermined_count,
            "task_undetermined": task_undetermined_count,
        }
    actual.update(copy.deepcopy(GLOBAL_CLAIMS))
    return actual, stats


def validate_claims(
    rows: Sequence[Dict[str, str]],
    actual: Mapping[Tuple[str, str], Dict[str, str]],
    errors: List[str],
) -> None:
    observed: Dict[Tuple[str, str], Dict[str, str]] = {}
    claim_ids: set[str] = set()
    for row_number, row in enumerate(rows, 2):
        claim_id = row["claim_id"] or "claims.csv:{}".format(row_number)
        if any(not row[field].strip() for field in CLAIM_FIELDS):
            errors.append(diagnostic("AI_CLAIM_REQUIRED_EMPTY", claim_id))
        key = (row["frame_id"], row["metric_id"])
        if claim_id in claim_ids or key in observed:
            errors.append(diagnostic("AI_CLAIM_KEY_DUPLICATE", claim_id))
            continue
        claim_ids.add(claim_id)
        observed[key] = row
        expected = actual.get(key)
        if expected is None:
            errors.append(diagnostic("AI_CLAIM_SET_MISMATCH", claim_id))
            continue
        comparisons = {
            "expected_numerator": expected["numerator"],
            "expected_denominator": expected["denominator"],
            "expected_lower_bound": expected["lower"],
            "expected_upper_bound": expected["upper"],
            "expected_status": expected["status"],
            "limitation": expected["limitation"],
        }
        for field, expected_value in comparisons.items():
            if row[field] != expected_value:
                code = (
                    "AI_CLAIM_DENOMINATOR_MISMATCH"
                    if field
                    in {
                        "expected_numerator",
                        "expected_denominator",
                        "expected_lower_bound",
                        "expected_upper_bound",
                    }
                    else "AI_CLAIM_STATUS_MISMATCH"
                )
                errors.append(
                    diagnostic(code, "{}/{}".format(claim_id, field))
                )
        if row["decision_eligible"] != "false":
            errors.append(
                diagnostic("AI_DECISION_OBSERVED_ONLY_LEAK", claim_id)
            )
        if key == ("GLOBAL", "STABLE_RANKING") and row["expected_status"] != "PROHIBITED":
            errors.append(
                diagnostic("AI_DECISION_STABLE_RANKING_PROHIBITED", claim_id)
            )
        if key == ("GLOBAL", "PRODUCTION_DECISION") and row["expected_status"] != "HOLD":
            errors.append(
                diagnostic("AI_DECISION_PRODUCTION_HOLD_REQUIRED", claim_id)
            )
    for key in sorted(set(actual) ^ set(observed)):
        errors.append(
            diagnostic("AI_CLAIM_SET_MISMATCH", "{}/{}".format(*key))
        )


def validate_fixture(
    data: Mapping[str, List[Dict[str, str]]], fixture_directory: Path
) -> Tuple[List[str], str]:
    errors: List[str] = []
    frame_map = validate_frames(data["frames"], errors)
    target_map = validate_qualifications(
        data["qualifications"], frame_map, errors
    )
    response_map, by_frame = validate_responses(
        data["responses"], frame_map, errors
    )
    attribution_map = validate_attributions(
        data["attributions"], response_map, frame_map, target_map, errors
    )
    outcome_map = validate_outcomes(
        data["outcomes"], response_map, frame_map, errors
    )
    validate_source_matrix(data["source_matrix"], errors)
    actual_claims, stats = compute_claims(
        frame_map, by_frame, target_map, attribution_map, outcome_map
    )
    validate_claims(data["claims"], actual_claims, errors)

    total = {
        key: sum(frame_stats[key] for frame_stats in stats.values())
        for key in (
            "scheduled",
            "available",
            "observed",
            "missing",
            "not_available",
            "answer",
            "no_ai_answer",
            "refusal",
            "surface_error",
            "scan_missing",
            "brand_undetermined",
            "task_undetermined",
        )
    }
    report_lines = [
        "schema_version={}".format(SCHEMA_VERSION),
        "fixture_contract=last_known_good",
        "evidence_mode=synthetic_fixture",
        "fixture_sha256={}".format(fixture_sha256(fixture_directory)),
        "sampling_frame_sha256={}".format(
            sampling_frame_sha256(fixture_directory)
        ),
        "source_contract_checked_at={}".format(SOURCE_CHECKED_AT),
        "analysis_status=DESCRIPTIVE_ONLY",
        "followup_context_binding_contract=PASS",
        "search_gen_ai_effective_state_consistency_contract=PASS",
        "source_observation_row_integrity_contract=PASS",
        "frame_count={}".format(len(frame_map)),
        "query_count={}".format(
            len({str(frame["query_id"]) for frame in frame_map.values()})
        ),
        "locale_count={}".format(
            len({str(frame["locale"]) for frame in frame_map.values()})
        ),
        "surface_count={}".format(
            len({str(frame["surface"]) for frame in frame_map.values()})
        ),
        "scheduled_attempts={}".format(total["scheduled"]),
        "available_attempts={}".format(total["available"]),
        "observed_attempts={}".format(total["observed"]),
        "missing_attempts={}".format(total["missing"]),
        "not_available_attempts={}".format(total["not_available"]),
        "answer_attempts={}".format(total["answer"]),
        "no_ai_answer_attempts={}".format(total["no_ai_answer"]),
        "refusal_attempts={}".format(total["refusal"]),
        "surface_error_attempts={}".format(total["surface_error"]),
        "reference_scan_missing_answers={}".format(total["scan_missing"]),
        "brand_undetermined_answers={}".format(
            total["brand_undetermined"]
        ),
        "task_undetermined_answers={}".format(
            total["task_undetermined"]
        ),
    ]
    for frame_id in sorted(frame_map):
        frame = frame_map[frame_id]
        frame_stats = stats[frame_id]
        claims = {
            metric_id: actual_claims[(frame_id, metric_id)]
            for metric_id in FRAME_METRICS
        }
        report_lines.append(
            "frame={}|query={}|parent_frame={}|parent_query={}"
            "|followup_index={}|session_policy={}|locale={}|surface={}"
            "|scheduled={}|available={}"
            "|observed={}|missing={}|not_available={}|answer={}"
            "|no_ai_answer={}|refusal={}|surface_error={}|coverage={}"
            "|answer_lower={}|answer_upper={}|qualification={}"
            "|scan_missing={}|brand_undetermined={}|task_undetermined={}"
            "|source_attribution={}/{}|source_attribution_lower={}"
            "|source_attribution_upper={}|clickable_link={}/{}"
            "|clickable_link_lower={}|clickable_link_upper={}"
            "|target_link={}/{}|target_link_lower={}|target_link_upper={}"
            "|brand_mention={}/{}|brand_mention_lower={}"
            "|brand_mention_upper={}|task_pass={}/{}|task_pass_lower={}"
            "|task_pass_upper={}|decision=HOLD".format(
                frame_id,
                frame["query_id"],
                frame["parent_frame_id"],
                frame["parent_query_id"],
                frame["followup_index"],
                frame["session_policy"],
                frame["locale"],
                frame["surface"],
                frame_stats["scheduled"],
                frame_stats["available"],
                frame_stats["observed"],
                frame_stats["missing"],
                frame_stats["not_available"],
                frame_stats["answer"],
                frame_stats["no_ai_answer"],
                frame_stats["refusal"],
                frame_stats["surface_error"],
                claims["COLLECTION_COVERAGE"]["lower"],
                claims["ANSWER_PREVALENCE"]["lower"],
                claims["ANSWER_PREVALENCE"]["upper"],
                claims["QUALIFICATION"]["status"],
                frame_stats["scan_missing"],
                frame_stats["brand_undetermined"],
                frame_stats["task_undetermined"],
                claims["SOURCE_ATTRIBUTION"]["numerator"],
                claims["SOURCE_ATTRIBUTION"]["denominator"],
                claims["SOURCE_ATTRIBUTION"]["lower"],
                claims["SOURCE_ATTRIBUTION"]["upper"],
                claims["CLICKABLE_LINK"]["numerator"],
                claims["CLICKABLE_LINK"]["denominator"],
                claims["CLICKABLE_LINK"]["lower"],
                claims["CLICKABLE_LINK"]["upper"],
                claims["TARGET_LINK"]["numerator"],
                claims["TARGET_LINK"]["denominator"],
                claims["TARGET_LINK"]["lower"],
                claims["TARGET_LINK"]["upper"],
                claims["BRAND_MENTION"]["numerator"],
                claims["BRAND_MENTION"]["denominator"],
                claims["BRAND_MENTION"]["lower"],
                claims["BRAND_MENTION"]["upper"],
                claims["TASK_RUBRIC_PASS"]["numerator"],
                claims["TASK_RUBRIC_PASS"]["denominator"],
                claims["TASK_RUBRIC_PASS"]["lower"],
                claims["TASK_RUBRIC_PASS"]["upper"],
            )
        )
    report_lines.extend(
        (
            "qualification_guarantees_selection=false",
            "presentation_order_as_rank=PROHIBITED",
            "stable_ranking_claim=PROHIBITED",
            "controlled_observation_population_estimate=PROHIBITED",
            "gsc_manual_row_join=PROHIBITED",
            "gsc_ai_web_addition=PROHIBITED",
            "exact_prompt_to_conversion_attribution=NOT_AVAILABLE",
            "brand_outcome=NOT_AVAILABLE",
            "business_task_outcome=NOT_AVAILABLE",
            "computed_fixture_contract=PASS",
            "production_decision=HOLD",
        )
    )
    return sorted(set(errors)), "\n".join(report_lines) + "\n"


def verify_one(fixture_name: str) -> Tuple[bytes, int]:
    directory = FIXTURE_ROOT / fixture_name
    data, load_errors = load_fixture(directory)
    diagnostics = list(load_errors)
    report = ""
    if data is not None:
        validation_errors, report = validate_fixture(data, directory)
        diagnostics.extend(validation_errors)
    if fixture_name == "broken":
        if not diagnostics:
            diagnostics.append(
                diagnostic("BROKEN_EXPECTED_FAILURE_MISSING", fixture_name)
            )
        return render_diagnostics(diagnostics), 1
    if diagnostics:
        return render_diagnostics(diagnostics), 1
    output = report.encode("utf-8")
    if output != read_bytes(FIXED_GOLDEN_PATH):
        return render_diagnostics(
            [diagnostic("REPORT_GOLDEN_MISMATCH", fixture_name)]
        ), 1
    if fixture_name == "rollback":
        fixed_snapshot = exact_fixture_snapshot(FIXTURE_ROOT / "fixed")
        rollback_snapshot = exact_fixture_snapshot(
            FIXTURE_ROOT / "rollback"
        )
        if (
            fixed_snapshot is None
            or rollback_snapshot is None
            or fixed_snapshot != rollback_snapshot
        ):
            return render_diagnostics(
                [diagnostic("ROLLBACK_SNAPSHOT_MISMATCH", fixture_name)]
            ), 1
    return output, 0


def diagnostic_codes(diagnostics: Sequence[str]) -> set[str]:
    return {item.split("|", 1)[0] for item in diagnostics}


def mutation_regressions() -> bool:
    data, load_errors = load_fixture(FIXTURE_ROOT / "fixed")
    if data is None or load_errors:
        return False
    tests = []

    def mutated() -> Dict[str, List[Dict[str, str]]]:
        return copy.deepcopy(data)

    case = mutated()
    case["frames"].append({**case["frames"][0], "frame_id": "FX"})
    tests.append((case, "AI_FRAME_KEY_DUPLICATE"))

    case = mutated()
    case["frames"][2]["parent_frame_id"] = "F1"
    tests.append((case, "AI_FRAME_FOLLOWUP_CONTEXT_INVALID"))

    case = mutated()
    case["responses"][1]["attempt_index"] = "1"
    tests.append((case, "AI_RESPONSE_RETRY_DOUBLE_COUNTED"))

    case = mutated()
    case["responses"][0]["scheduled_at"] = "2026-07-26T10:00:00+08:00"
    tests.append((case, "AI_RESPONSE_TIME_OUTSIDE_WINDOW"))

    case = mutated()
    case["responses"][0]["attempted_at"] = "2026-07-26T10:00:00+08:00"
    case["responses"][0]["observed_at"] = "2026-07-26T10:02:00+08:00"
    tests.append((case, "AI_RESPONSE_TIME_OUTSIDE_WINDOW"))

    case = mutated()
    case["responses"][6]["parent_response_sha256"] = "0" * 64
    tests.append((case, "AI_RESPONSE_PARENT_CONTEXT_INVALID"))

    case = mutated()
    case["responses"][2]["observation_status"] = "MISSING"
    tests.append((case, "AI_RESPONSE_NO_ANSWER_AS_MISSING"))

    case = mutated()
    case["responses"][0]["reference_scan_status"] = "MISSING"
    tests.append((case, "AI_REFERENCE_ORPHAN"))

    case = mutated()
    case["qualifications"][0]["registered_at"] = "2026-07-22T08:00:00+08:00"
    tests.append((case, "AI_QUALIFICATION_TIME_LEAK"))

    case = mutated()
    case["qualifications"][1]["search_gen_ai_effective_state"] = "EXCLUDE"
    tests.append((case, "AI_QUALIFICATION_EFFECTIVE_STATE_INVALID"))

    case = mutated()
    case["qualifications"][1]["search_gen_ai_property_state"] = "INHERIT"
    case["qualifications"][1]["search_gen_ai_effective_state"] = "INHERIT"
    tests.append((case, "AI_QUALIFICATION_EFFECTIVE_STATE_INVALID"))

    case = mutated()
    case["qualifications"][0]["provider"] = "BING"
    tests.append((case, "AI_QUALIFICATION_PROVIDER_MISMATCH"))

    case = mutated()
    case["attributions"][0]["target_id"] = "TARGET-NORTHSTAR-ZH"
    case["attributions"][0][
        "raw_target_url"
    ] = "https://www.northstar.test/zh-tw/guides/compact-watch"
    case["attributions"][0][
        "normalized_target_url"
    ] = "https://www.northstar.test/zh-tw/guides/compact-watch"
    tests.append((case, "AI_QUALIFICATION_SELECTION_LEAK"))

    case = mutated()
    case["attributions"][1]["target_match_status"] = "MATCHED_BRAND"
    tests.append((case, "AI_REFERENCE_TARGET_MATCH_INVALID"))

    case = mutated()
    case["outcomes"][10]["outcome_value"] = "ABSENT"
    tests.append((case, "AI_OUTCOME_NO_DATA_AS_ZERO"))

    case = mutated()
    case["source_matrix"][5]["normalized_value"] = "0"
    tests.append((case, "AI_SOURCE_EXPORT_ZERO_AS_OBSERVED"))

    case = mutated()
    case["source_matrix"][1]["decision_use"] = "ADDITIVE"
    tests.append((case, "AI_SOURCE_OVERLAP_DOUBLE_COUNTED"))

    case = mutated()
    case["claims"][10]["expected_denominator"] = "2"
    tests.append((case, "AI_CLAIM_DENOMINATOR_MISMATCH"))

    case = mutated()
    case["claims"][-2]["expected_status"] = "PASS"
    tests.append((case, "AI_DECISION_STABLE_RANKING_PROHIBITED"))

    case = mutated()
    case["claims"][-1]["expected_status"] = "GO"
    tests.append((case, "AI_DECISION_PRODUCTION_HOLD_REQUIRED"))

    case = mutated()
    case["responses"][0]["response_text"] += " changed"
    tests.append((case, "AI_RESPONSE_ARTIFACT_HASH_MISMATCH"))

    for test_data, required_code in tests:
        errors, _ = validate_fixture(test_data, FIXTURE_ROOT / "fixed")
        if required_code not in diagnostic_codes(errors):
            return False

    def update_claim(
        fixture: Dict[str, List[Dict[str, str]]],
        frame_id: str,
        metric_id: str,
        numerator: str,
        denominator: str,
        lower: str,
        upper: str,
    ) -> None:
        claim = next(
            row
            for row in fixture["claims"]
            if row["frame_id"] == frame_id
            and row["metric_id"] == metric_id
        )
        claim["expected_numerator"] = numerator
        claim["expected_denominator"] = denominator
        claim["expected_lower_bound"] = lower
        claim["expected_upper_bound"] = upper

    scan_bounds = mutated()
    scan_bounds["responses"][0]["reference_scan_status"] = "MISSING"
    scan_bounds["attributions"] = [
        row
        for row in scan_bounds["attributions"]
        if row["attempt_id"] != "A1"
    ]
    update_claim(
        scan_bounds, "F1", "SOURCE_ATTRIBUTION", "1", "2", "0.500000", "1.000000"
    )
    update_claim(
        scan_bounds, "F1", "CLICKABLE_LINK", "1", "2", "0.500000", "1.000000"
    )
    update_claim(
        scan_bounds, "F1", "TARGET_LINK", "0", "2", "0.000000", "0.500000"
    )
    scan_errors, _ = validate_fixture(
        scan_bounds, FIXTURE_ROOT / "fixed"
    )
    if scan_errors:
        return False

    outcome_bounds = mutated()
    outcome_bounds["outcomes"][2]["outcome_value"] = "UNDETERMINED"
    outcome_bounds["outcomes"][3]["outcome_value"] = "UNDETERMINED"
    update_claim(
        outcome_bounds, "F1", "BRAND_MENTION", "1", "2", "0.500000", "1.000000"
    )
    update_claim(
        outcome_bounds,
        "F1",
        "TASK_RUBRIC_PASS",
        "1",
        "2",
        "0.500000",
        "1.000000",
    )
    outcome_errors, _ = validate_fixture(
        outcome_bounds, FIXTURE_ROOT / "fixed"
    )
    if outcome_errors:
        return False

    all_unknown = conditional_metric(
        0, 2, 2, "all_answer_reviews_unresolved"
    )
    if not (
        all_unknown["numerator"] == NOT_AVAILABLE
        and all_unknown["denominator"] == "2"
        and all_unknown["lower"] == NOT_AVAILABLE
        and all_unknown["upper"] == NOT_AVAILABLE
        and all_unknown["status"] == "NO_DATA"
    ):
        return False

    for field in SOURCE_FIELDS[1:]:
        source_mutation = mutated()
        source_mutation["source_matrix"][0][field] += "_MUTATED"
        source_errors, _ = validate_fixture(
            source_mutation, FIXTURE_ROOT / "fixed"
        )
        if "AI_SOURCE_CONTRACT_MISMATCH" not in diagnostic_codes(
            source_errors
        ):
            return False

    with tempfile.TemporaryDirectory(prefix="ai-search-fixture-") as temporary:
        temporary_root = Path(temporary)
        fixed_copy = temporary_root / "fixed"
        rollback_copy = temporary_root / "rollback"
        shutil.copytree(FIXTURE_ROOT / "fixed", fixed_copy)
        shutil.copytree(FIXTURE_ROOT / "fixed", rollback_copy)
        for directory in (fixed_copy, rollback_copy):
            extra = directory / "nested"
            extra.mkdir()
            (extra / "extra.txt").write_text("unexpected", encoding="utf-8")
        copied_data, copied_errors = load_fixture(fixed_copy)
        if (
            copied_data is not None
            or "DATA_FILE_SET_MISMATCH"
            not in diagnostic_codes(copied_errors)
            or exact_fixture_snapshot(fixed_copy) is not None
            or exact_fixture_snapshot(rollback_copy) is not None
        ):
            return False

    baseline_payloads = {
        filename: read_bytes(FIXTURE_ROOT / "fixed" / filename)
        for filename in FIXTURE_FILES
    }

    def hash_payloads(payloads: Mapping[str, bytes]) -> str:
        digest = hashlib.sha256()
        for filename in sorted(FIXTURE_FILES):
            name = filename.encode("utf-8")
            payload = payloads[filename]
            digest.update(len(name).to_bytes(8, "big"))
            digest.update(name)
            digest.update(len(payload).to_bytes(8, "big"))
            digest.update(payload)
        return digest.hexdigest()

    baseline_hash = hash_payloads(baseline_payloads)
    for filename in FIXTURE_FILES:
        changed = dict(baseline_payloads)
        changed[filename] = changed[filename] + b" "
        if hash_payloads(changed) == baseline_hash:
            return False
    return True


def parse_bundle(
    path: Path,
) -> Tuple[Optional[Dict[str, Dict[str, str]]], List[str]]:
    errors: List[str] = []
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return None, [diagnostic("EVIDENCE_BUNDLE_FILE_MISSING", str(path))]
    lines = text.splitlines()
    if not lines or lines[0] != "# AI Search Observation Evidence Bundle":
        errors.append(diagnostic("EVIDENCE_BUNDLE_H1_INVALID", path.name))
    parsed: Dict[str, Dict[str, str]] = {}
    current: Optional[str] = None
    for line_number, line in enumerate(lines[1:], 2):
        if not line.strip():
            continue
        if line.startswith("## "):
            section = line[3:].strip()
            if section not in BUNDLE_SECTIONS or section in parsed:
                errors.append(
                    diagnostic(
                        "EVIDENCE_BUNDLE_SECTION_INVALID",
                        "{}:{}".format(path.name, line_number),
                    )
                )
                current = None
            else:
                current = section
                parsed[current] = {}
            continue
        match = re.fullmatch(r"- ([^:]+): (.+)", line)
        if current is None or match is None:
            errors.append(
                diagnostic(
                    "EVIDENCE_BUNDLE_FIELD_INVALID",
                    "{}:{}".format(path.name, line_number),
                )
            )
            continue
        field = match.group(1).strip()
        value = match.group(2).strip()
        if field in parsed[current]:
            errors.append(
                diagnostic(
                    "EVIDENCE_BUNDLE_FIELD_DUPLICATE",
                    "{}/{}".format(current, field),
                )
            )
        parsed[current][field] = value

    for section, fields in BUNDLE_SECTIONS.items():
        if section not in parsed:
            errors.append(
                diagnostic("EVIDENCE_BUNDLE_SECTION_MISSING", section)
            )
            continue
        actual_fields = set(parsed[section])
        expected_fields = set(fields)
        for field in sorted(expected_fields - actual_fields):
            errors.append(
                diagnostic(
                    "EVIDENCE_BUNDLE_FIELD_MISSING",
                    "{}/{}".format(section, field),
                )
            )
        for field in sorted(actual_fields - expected_fields):
            errors.append(
                diagnostic(
                    "EVIDENCE_BUNDLE_FIELD_INVALID",
                    "{}/{}".format(section, field),
                )
            )
    return parsed, sorted(set(errors))


def is_placeholder(value: str) -> bool:
    return (
        not value
        or value.startswith("<")
        or value.endswith(">")
        or "TODO" in value
        or "FILL_ME" in value
    )


def bundle_artifact_digest(
    section: str, evidence: str
) -> Tuple[Optional[str], Optional[str]]:
    contract = BUNDLE_ARTIFACT_CONTRACT.get(section)
    if contract is None:
        return None, "EVIDENCE_BUNDLE_EVIDENCE_INVALID"
    expected_relative, artifact_type = contract
    candidate = Path(evidence)
    if (
        evidence != expected_relative
        or candidate.is_absolute()
        or ".." in candidate.parts
    ):
        return None, "EVIDENCE_BUNDLE_EVIDENCE_INVALID"
    path = ROOT / candidate
    if artifact_type == "file":
        if path.is_symlink() or not path.is_file():
            return None, "EVIDENCE_BUNDLE_EVIDENCE_INVALID"
        return hashlib.sha256(read_bytes(path)).hexdigest(), None
    if exact_fixture_snapshot(path) is None:
        return None, "EVIDENCE_BUNDLE_EVIDENCE_INVALID"
    return fixture_sha256(path), None


def validate_bundle_values(
    parsed: Mapping[str, Mapping[str, str]]
) -> List[str]:
    errors: List[str] = []
    for section, fields in BUNDLE_SECTIONS.items():
        values = parsed.get(section, {})
        for field in fields:
            value = values.get(field, "")
            if is_placeholder(value):
                errors.append(
                    diagnostic(
                        "EVIDENCE_BUNDLE_PLACEHOLDER",
                        "{}/{}".format(section, field),
                    )
                )
    if errors:
        return sorted(set(errors))

    identity = parsed["Decision identity"]
    if identity["Schema version"] != "2":
        errors.append(
            diagnostic("EVIDENCE_BUNDLE_SCHEMA_INVALID", "Schema version")
        )
    expected_hash = fixture_sha256(FIXTURE_ROOT / "fixed")
    if identity["Fixture SHA-256"] != expected_hash:
        errors.append(
            diagnostic("EVIDENCE_BUNDLE_ARTIFACT_HASH_MISMATCH", "fixed")
        )
    if identity["Frame version"] != FRAME_VERSION:
        errors.append(
            diagnostic("EVIDENCE_BUNDLE_SCHEMA_INVALID", "Frame version")
        )
    if identity["Source checked at"] != SOURCE_CHECKED_AT:
        errors.append(
            diagnostic("EVIDENCE_BUNDLE_SOURCE_DATE_INVALID", "Source checked at")
        )

    expected_statuses = {
        "Sampling frame": "PASS",
        "Qualification and controls": "PASS",
        "Controlled observation": "PASS",
        "Source availability": "PASS",
        "Brand outcome": NOT_AVAILABLE,
        "Task outcome": NOT_AVAILABLE,
        "Rollback": "PASS",
    }
    for section, expected_status in expected_statuses.items():
        value = parsed[section]["Evidence"]
        match = PROVENANCE_RE.fullmatch(value)
        if match is None:
            errors.append(
                diagnostic("EVIDENCE_BUNDLE_PROVENANCE_INVALID", section)
            )
            continue
        fields = match.groupdict()
        if fields["status"] != expected_status:
            errors.append(
                diagnostic("EVIDENCE_BUNDLE_STATUS_INVALID", section)
            )
        if expected_status == "PASS":
            if (
                fields["source"] != "automated_fixture"
                or fields["evidence"] == NOT_AVAILABLE
                or not valid_sha256(fields["sha256"])
                or fields["exit"] != "0"
            ):
                errors.append(
                    diagnostic("EVIDENCE_BUNDLE_PROVENANCE_INVALID", section)
                )
            timestamp = parse_timestamp(
                fields["at"],
                "{}/at".format(section),
                errors,
                diagnostic_code="EVIDENCE_BUNDLE_TIMESTAMP_INVALID",
            )
            if (
                timestamp is not None
                and (
                    timestamp.date()
                    < date.fromisoformat(SOURCE_CHECKED_AT)
                    or timestamp.date()
                    > datetime.now(timestamp.tzinfo).date()
                )
            ):
                errors.append(
                    diagnostic("EVIDENCE_BUNDLE_TIMESTAMP_INVALID", section)
                )
            expected_digest, artifact_error = bundle_artifact_digest(
                section, fields["evidence"]
            )
            if artifact_error is not None:
                errors.append(diagnostic(artifact_error, section))
            elif fields["sha256"] != expected_digest:
                errors.append(
                    diagnostic(
                        "EVIDENCE_BUNDLE_ARTIFACT_HASH_MISMATCH",
                        section,
                    )
                )
        else:
            if (
                fields["source"] != "none"
                or fields["evidence"] != NOT_AVAILABLE
                or fields["sha256"] != NOT_AVAILABLE
                or fields["at"] != NOT_AVAILABLE
                or fields["exit"] != NOT_AVAILABLE
            ):
                errors.append(
                    diagnostic("EVIDENCE_BUNDLE_PROVENANCE_INVALID", section)
                )
        if not fields["owner"].strip() or not fields["reason"].strip():
            errors.append(
                diagnostic("EVIDENCE_BUNDLE_PROVENANCE_INVALID", section)
            )

    decision = parsed["Decision"]
    if decision["Stable ranking claim"] != "PROHIBITED":
        errors.append(
            diagnostic(
                "EVIDENCE_BUNDLE_SYNTHETIC_PROMOTION",
                "Stable ranking claim",
            )
        )
    if decision["Production decision"] != "HOLD":
        errors.append(
            diagnostic(
                "EVIDENCE_BUNDLE_PRODUCTION_DECISION_INVALID",
                "Production decision",
            )
        )
    if not decision["Reason"].strip():
        errors.append(diagnostic("EVIDENCE_BUNDLE_FIELD_INVALID", "Decision/Reason"))
    return sorted(set(errors))


def verify_bundle(path: Path) -> Tuple[bytes, int]:
    parsed, parse_errors = parse_bundle(path)
    diagnostics = list(parse_errors)
    if parsed is not None:
        diagnostics.extend(validate_bundle_values(parsed))
    if diagnostics:
        return render_diagnostics(diagnostics), 1
    return b"evidence bundle: PASS\nproduction decision: HOLD\n", 0


def bundle_regressions() -> bool:
    blank_output, blank_exit = verify_bundle(BUNDLE_TEMPLATE_PATH)
    example_output, example_exit = verify_bundle(BUNDLE_EXAMPLE_PATH)
    blank_ok = (
        blank_exit == 1
        and blank_output == read_bytes(BLANK_BUNDLE_GOLDEN_PATH)
    )
    example_ok = (
        example_exit == 0
        and example_output
        == b"evidence bundle: PASS\nproduction decision: HOLD\n"
    )
    if not blank_ok or not example_ok:
        return False
    try:
        text = BUNDLE_EXAMPLE_PATH.read_text(encoding="utf-8")
    except OSError:
        return False
    mutations = (
        (
            text.replace(
                "- Production decision: HOLD",
                "- Production decision: GO",
            ),
            "EVIDENCE_BUNDLE_PRODUCTION_DECISION_INVALID",
        ),
        (
            re.sub(
                r"(?m)^- Fixture SHA-256: [0-9a-f]{64}$",
                "- Fixture SHA-256: " + ("0" * 64),
                text,
            ),
            "EVIDENCE_BUNDLE_ARTIFACT_HASH_MISMATCH",
        ),
        (
            re.sub(
                r"(## Sampling frame\n\n- Evidence: [^\n]*evidence=)[^;]+",
                r"\1../../etc/passwd",
                text,
            ),
            "EVIDENCE_BUNDLE_EVIDENCE_INVALID",
        ),
        (
            re.sub(
                r"(## Sampling frame\n\n- Evidence: [^\n]*sha256=)[0-9a-f]{64}",
                r"\g<1>" + ("0" * 64),
                text,
            ),
            "EVIDENCE_BUNDLE_ARTIFACT_HASH_MISMATCH",
        ),
        (
            re.sub(
                r"(## Sampling frame\n\n- Evidence: [^\n]*at=)[^;]+",
                r"\g<1>1900-01-01T00:00:00+00:00",
                text,
            ),
            "EVIDENCE_BUNDLE_TIMESTAMP_INVALID",
        ),
        (
            re.sub(
                r"(## Sampling frame\n\n- Evidence: [^\n]*at=)[^;]+",
                r"\g<1>2099-01-01T00:00:00+00:00",
                text,
            ),
            "EVIDENCE_BUNDLE_TIMESTAMP_INVALID",
        ),
    )
    for mutated_text, expected_code in mutations:
        parsed, parse_errors = parse_bundle_text(mutated_text)
        diagnostics = list(parse_errors)
        if parsed is not None:
            diagnostics.extend(validate_bundle_values(parsed))
        if expected_code not in diagnostic_codes(diagnostics):
            return False
    return True


def parse_bundle_text(
    text: str,
) -> Tuple[Optional[Dict[str, Dict[str, str]]], List[str]]:
    """Parse a bundle mutation without writing a temporary file."""

    lines = text.splitlines()
    errors: List[str] = []
    if not lines or lines[0] != "# AI Search Observation Evidence Bundle":
        errors.append(diagnostic("EVIDENCE_BUNDLE_H1_INVALID", "mutation"))
    parsed: Dict[str, Dict[str, str]] = {}
    current: Optional[str] = None
    for line_number, line in enumerate(lines[1:], 2):
        if not line.strip():
            continue
        if line.startswith("## "):
            section = line[3:].strip()
            if section not in BUNDLE_SECTIONS or section in parsed:
                errors.append(
                    diagnostic(
                        "EVIDENCE_BUNDLE_SECTION_INVALID",
                        "mutation:{}".format(line_number),
                    )
                )
                current = None
            else:
                current = section
                parsed[current] = {}
            continue
        match = re.fullmatch(r"- ([^:]+): (.+)", line)
        if current is None or match is None:
            errors.append(
                diagnostic(
                    "EVIDENCE_BUNDLE_FIELD_INVALID",
                    "mutation:{}".format(line_number),
                )
            )
            continue
        parsed[current][match.group(1).strip()] = match.group(2).strip()
    for section, fields in BUNDLE_SECTIONS.items():
        if section not in parsed:
            errors.append(
                diagnostic("EVIDENCE_BUNDLE_SECTION_MISSING", section)
            )
            continue
        for field in fields:
            if field not in parsed[section]:
                errors.append(
                    diagnostic(
                        "EVIDENCE_BUNDLE_FIELD_MISSING",
                        "{}/{}".format(section, field),
                    )
                )
    return parsed, sorted(set(errors))


def run_suite() -> int:
    broken_output, broken_exit = verify_one("broken")
    fixed_output, fixed_exit = verify_one("fixed")
    rollback_output, rollback_exit = verify_one("rollback")
    expected_broken = read_bytes(BROKEN_GOLDEN_PATH)
    expected_fixed = read_bytes(FIXED_GOLDEN_PATH)
    fixed_snapshot = exact_fixture_snapshot(FIXTURE_ROOT / "fixed")
    rollback_snapshot = exact_fixture_snapshot(FIXTURE_ROOT / "rollback")
    parity = (
        fixed_snapshot is not None
        and rollback_snapshot is not None
        and fixed_snapshot == rollback_snapshot
    )
    broken_ok = (
        broken_exit == 1
        and broken_output == expected_broken
        and all(
            not line.startswith(b"DATA_")
            for line in broken_output.splitlines()
        )
    )
    fixed_ok = fixed_exit == 0 and fixed_output == expected_fixed
    rollback_ok = rollback_exit == 0 and rollback_output == expected_fixed
    mutation_ok = mutation_regressions()
    bundle_ok = bundle_regressions()
    print("broken diagnostics: {}".format("PASS" if broken_ok else "FAIL"))
    print("fixed report: {}".format("PASS" if fixed_ok else "FAIL"))
    print("rollback report: {}".format("PASS" if rollback_ok else "FAIL"))
    print("rollback byte equivalence: {}".format("PASS" if parity else "FAIL"))
    print("mutation regressions: {}".format("PASS" if mutation_ok else "FAIL"))
    print("evidence bundle regressions: {}".format("PASS" if bundle_ok else "FAIL"))
    passed = (
        broken_ok
        and fixed_ok
        and rollback_ok
        and parity
        and mutation_ok
        and bundle_ok
    )
    print("verification: {}".format("PASS" if passed else "FAIL"))
    return 0 if passed else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--fixture", choices=("broken", "fixed", "rollback"))
    group.add_argument("--evidence-bundle", type=Path)
    args = parser.parse_args()
    if args.fixture:
        output, exit_code = verify_one(args.fixture)
        sys.stdout.buffer.write(output)
        return exit_code
    if args.evidence_bundle:
        suite_exit = run_suite()
        if suite_exit:
            return suite_exit
        output, exit_code = verify_bundle(args.evidence_bundle)
        sys.stdout.flush()
        sys.stdout.buffer.write(output)
        return exit_code
    return run_suite()


if __name__ == "__main__":
    raise SystemExit(main())
