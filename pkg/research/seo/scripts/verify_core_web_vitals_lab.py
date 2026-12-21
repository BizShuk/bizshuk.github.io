#!/usr/bin/env python3
"""Verify deterministic Core Web Vitals field/lab evidence fixtures."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import os
import re
import sys
from collections import defaultdict
from datetime import datetime, timedelta
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple


ROOT = Path(__file__).resolve().parents[1]
LAB_ROOT = ROOT / "labs" / "core-web-vitals"
FIXTURE_ROOT = Path(
    os.environ.get(
        "SEO_CORE_WEB_VITALS_FIXTURE_ROOT",
        str(LAB_ROOT / "fixtures"),
    )
)
BROKEN_GOLDEN_PATH = LAB_ROOT / "expected" / "broken-diagnostics.txt"
FIXED_GOLDEN_PATH = LAB_ROOT / "expected" / "fixed-report.txt"

OBSERVATION_FIELDS = (
    "observation_id",
    "source_class",
    "page_type",
    "metric_name",
    "metric_version",
    "release_version",
    "window_id",
    "value",
    "count",
    "unit",
    "run_id",
)
WINDOW_FIELDS = (
    "window_id",
    "source_class",
    "form_factor",
    "release_version",
    "window_start",
    "window_end",
    "window_days",
    "aggregation_method",
    "min_observations",
    "decision_use",
)
BUDGET_FIELDS = (
    "page_type",
    "metric_name",
    "good_threshold",
    "poor_threshold",
    "max_p75_regression",
    "unit",
    "policy_version",
)
CLAIM_FIELDS = (
    "page_type",
    "metric_name",
    "expected_baseline_p75",
    "expected_candidate_p75",
    "expected_candidate_status",
    "expected_delta",
    "expected_budget_status",
    "expected_release_eligible",
)
FIXTURE_FILES = ("observations.csv", "windows.csv", "budgets.csv", "claims.csv")

SCHEMA_VERSION = "core_web_vitals_fixture_v1"
METRIC_CONTRACT = "cwv_lcp_inp_cls_2026_07_24"
THRESHOLD_SOURCE = "https://web.dev/articles/defining-core-web-vitals-thresholds"
THRESHOLD_SOURCE_CHECKED_AT = "2026-07-24"
FORM_FACTOR = "mobile"
PAGE_TYPES = ("article", "product")
FIELD_METRIC_ORDER = ("LCP", "INP", "CLS")
LAB_METRIC_ORDER = ("LCP", "TBT", "CLS")
RELEASE_ORDER = ("baseline-v1", "candidate-v2")
SOURCE_CLASSES = ("field", "lab")
POLICY_VERSION = "cwv_release_v1"
P75_NUMERATOR = 75
P75_DENOMINATOR = 100

METRIC_CONTRACTS = {
    "LCP": {
        "version": "LCP_v1",
        "unit": "ms",
        "good": Decimal("2500"),
        "poor": Decimal("4000"),
        "max_regression": Decimal("200"),
        "display_quantum": Decimal("1"),
    },
    "INP": {
        "version": "INP_v1",
        "unit": "ms",
        "good": Decimal("200"),
        "poor": Decimal("500"),
        "max_regression": Decimal("25"),
        "display_quantum": Decimal("1"),
    },
    "CLS": {
        "version": "CLS_v1",
        "unit": "score",
        "good": Decimal("0.1"),
        "poor": Decimal("0.25"),
        "max_regression": Decimal("0.020"),
        "display_quantum": Decimal("0.001"),
    },
    "TBT": {
        "version": "TBT_v1",
        "unit": "ms",
        "display_quantum": Decimal("1"),
    },
}

EXPECTED_WINDOWS = {
    "field-baseline-28d": {
        "source_class": "field",
        "form_factor": FORM_FACTOR,
        "release_version": "baseline-v1",
        "window_days": 28,
        "aggregation_method": "nearest_rank_v1",
        "decision_use": "release_gate_input",
    },
    "field-candidate-28d": {
        "source_class": "field",
        "form_factor": FORM_FACTOR,
        "release_version": "candidate-v2",
        "window_days": 28,
        "aggregation_method": "nearest_rank_v1",
        "decision_use": "release_gate_input",
    },
    "lab-baseline-run": {
        "source_class": "lab",
        "form_factor": FORM_FACTOR,
        "release_version": "baseline-v1",
        "window_days": 1,
        "aggregation_method": "median_v1",
        "decision_use": "diagnostic_only",
    },
    "lab-candidate-run": {
        "source_class": "lab",
        "form_factor": FORM_FACTOR,
        "release_version": "candidate-v2",
        "window_days": 1,
        "aggregation_method": "median_v1",
        "decision_use": "diagnostic_only",
    },
}


def diagnostic(code: str, subject: str) -> str:
    clean_subject = subject.replace("\n", " ").replace("\r", " ").replace("|", "/")
    return "{}|{}".format(code, clean_subject)


def render_diagnostics(diagnostics: Sequence[str]) -> bytes:
    lines = sorted(set(diagnostics))
    return (("\n".join(lines) + "\n").encode("utf-8")) if lines else b""


def read_bytes(path: Path) -> bytes:
    try:
        return path.read_bytes()
    except OSError:
        return b""


def read_csv(
    directory: Path,
    filename: str,
    expected_fields: Tuple[str, ...],
    errors: List[str],
) -> List[Dict[str, str]]:
    path = directory / filename
    if not path.is_file():
        errors.append(diagnostic("DATA_FILE_MISSING", filename))
        return []
    try:
        text = path.read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError):
        errors.append(diagnostic("DATA_ENCODING_INVALID", filename))
        return []
    reader = csv.DictReader(io.StringIO(text, newline=""))
    if tuple(reader.fieldnames or ()) != expected_fields:
        errors.append(diagnostic("DATA_SCHEMA_INVALID", filename))
        return []
    rows = list(reader)
    if not rows:
        errors.append(diagnostic("DATA_REQUIRED_EMPTY", filename))
        return []
    if any(None in row or any(value is None for value in row.values()) for row in rows):
        errors.append(diagnostic("DATA_SCHEMA_INVALID", filename))
        return []
    return rows


def parse_decimal(
    value: str,
    subject: str,
    errors: List[str],
    allow_negative: bool = False,
) -> Optional[Decimal]:
    try:
        parsed = Decimal(value)
    except (InvalidOperation, ValueError):
        errors.append(diagnostic("DATA_NUMBER_INVALID", subject))
        return None
    if not parsed.is_finite() or (parsed < 0 and not allow_negative):
        errors.append(diagnostic("DATA_NUMBER_INVALID", subject))
        return None
    return parsed


def parse_positive_integer(value: str, subject: str, errors: List[str]) -> Optional[int]:
    if re.fullmatch(r"[1-9][0-9]*", value) is None:
        errors.append(diagnostic("DATA_COUNT_INVALID", subject))
        return None
    return int(value)


def parse_timestamp(value: str, subject: str, errors: List[str]) -> Optional[datetime]:
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        errors.append(diagnostic("WINDOW_TIME_INVALID", subject))
        return None
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        errors.append(diagnostic("WINDOW_TIME_INVALID", subject))
        return None
    return parsed


def format_value(metric_name: str, value: Decimal) -> str:
    quantum = METRIC_CONTRACTS[metric_name]["display_quantum"]
    assert isinstance(quantum, Decimal)
    return format(value.quantize(quantum), "f")


def status_for(metric_name: str, value: Decimal) -> str:
    contract = METRIC_CONTRACTS[metric_name]
    good = contract["good"]
    poor = contract["poor"]
    assert isinstance(good, Decimal) and isinstance(poor, Decimal)
    if value <= good:
        return "GOOD"
    if value > poor:
        return "POOR"
    return "NEEDS_IMPROVEMENT"


def nearest_rank_p75(weighted_values: Sequence[Tuple[Decimal, int]]) -> Tuple[Decimal, int]:
    """Return p75 over the logical visit-level expansion of value/count rows.

    Counts are accumulated in sorted value order. This is byte-for-byte
    equivalent to expanding every visit value, while avoiding memory growth and
    never averaging per-row or per-window percentiles.
    """

    total = sum(count for _, count in weighted_values)
    if total <= 0:
        raise ValueError("p75 requires at least one observation")
    rank = (
        P75_NUMERATOR * total + P75_DENOMINATOR - 1
    ) // P75_DENOMINATOR
    cumulative = 0
    for value, count in sorted(weighted_values, key=lambda item: item[0]):
        cumulative += count
        if cumulative >= rank:
            return value, total
    raise AssertionError("nearest-rank traversal did not reach its target")


def median_v1(weighted_values: Sequence[Tuple[Decimal, int]]) -> Tuple[Decimal, int]:
    """Return the median over pinned lab runs without averaging medians."""

    total = sum(count for _, count in weighted_values)
    if total <= 0:
        raise ValueError("median requires at least one observation")
    lower_rank = (total + 1) // 2
    upper_rank = (total + 2) // 2
    lower_value = None
    upper_value = None
    cumulative = 0
    for value, count in sorted(weighted_values, key=lambda item: item[0]):
        cumulative += count
        if lower_value is None and cumulative >= lower_rank:
            lower_value = value
        if cumulative >= upper_rank:
            upper_value = value
            break
    assert lower_value is not None and upper_value is not None
    return (lower_value + upper_value) / Decimal("2"), total


def fixture_sha256(directory: Path) -> str:
    """Hash the exact required snapshot with filename and payload framing."""

    digest = hashlib.sha256()
    for filename in FIXTURE_FILES:
        name_bytes = filename.encode("utf-8")
        payload = read_bytes(directory / filename)
        digest.update(len(name_bytes).to_bytes(8, "big"))
        digest.update(name_bytes)
        digest.update(len(payload).to_bytes(8, "big"))
        digest.update(payload)
    return digest.hexdigest()


def load_fixture(directory: Path) -> Tuple[Optional[Dict[str, object]], List[str]]:
    errors: List[str] = []
    observations = read_csv(
        directory, "observations.csv", OBSERVATION_FIELDS, errors
    )
    windows = read_csv(directory, "windows.csv", WINDOW_FIELDS, errors)
    budgets = read_csv(directory, "budgets.csv", BUDGET_FIELDS, errors)
    claims = read_csv(directory, "claims.csv", CLAIM_FIELDS, errors)
    if errors:
        return None, sorted(set(errors))
    return {
        "observations": observations,
        "windows": windows,
        "budgets": budgets,
        "claims": claims,
    }, []


def validate_windows(
    rows: Sequence[Dict[str, str]], errors: List[str]
) -> Tuple[Dict[str, Dict[str, object]], Dict[Tuple[str, str], Dict[str, object]]]:
    window_map: Dict[str, Dict[str, object]] = {}
    pair_map: Dict[Tuple[str, str], Dict[str, object]] = {}

    for row_number, row in enumerate(rows, 2):
        window_id = row["window_id"]
        subject = window_id or "windows.csv:{}".format(row_number)
        if any(not row[field].strip() for field in WINDOW_FIELDS):
            errors.append(diagnostic("DATA_REQUIRED_EMPTY", subject))
        if not window_id:
            continue
        if window_id in window_map:
            errors.append(diagnostic("DATA_DUPLICATE_KEY", "windows.csv/{}".format(window_id)))
            continue

        source_class = row["source_class"]
        form_factor = row["form_factor"]
        release_version = row["release_version"]
        if source_class not in SOURCE_CLASSES:
            errors.append(diagnostic("DATA_ENUM_INVALID", "{}/source_class".format(subject)))
        if form_factor != FORM_FACTOR:
            errors.append(diagnostic("DATA_ENUM_INVALID", "{}/form_factor".format(subject)))
        if release_version not in RELEASE_ORDER:
            errors.append(diagnostic("DATA_ENUM_INVALID", "{}/release_version".format(subject)))

        start = parse_timestamp(row["window_start"], "{}/window_start".format(subject), errors)
        end = parse_timestamp(row["window_end"], "{}/window_end".format(subject), errors)
        days = parse_positive_integer(
            row["window_days"], "{}/window_days".format(subject), errors
        )
        minimum = parse_positive_integer(
            row["min_observations"], "{}/min_observations".format(subject), errors
        )
        if start is not None and end is not None:
            if start >= end:
                errors.append(diagnostic("WINDOW_TIME_INVALID", subject))
            if days is not None and end - start != timedelta(days=days):
                errors.append(diagnostic("WINDOW_DURATION_MISMATCH", subject))

        expected = EXPECTED_WINDOWS.get(window_id)
        if expected is None:
            errors.append(diagnostic("WINDOW_CONTRACT_MISMATCH", "unknown/{}".format(window_id)))
        else:
            for field in (
                "source_class",
                "form_factor",
                "release_version",
            ):
                if row[field] != expected[field]:
                    errors.append(
                        diagnostic("WINDOW_CONTRACT_MISMATCH", "{}/{}".format(subject, field))
                    )
            if days is not None and days != expected["window_days"]:
                errors.append(diagnostic("WINDOW_DURATION_MISMATCH", subject))

        if source_class == "field":
            if row["aggregation_method"] != "nearest_rank_v1":
                errors.append(diagnostic("PERCENTILE_METHOD_INVALID", subject))
            if minimum is not None and minimum < 8:
                errors.append(diagnostic("FIELD_SAMPLE_INSUFFICIENT", "{}/minimum".format(subject)))
            if row["decision_use"] != "release_gate_input":
                errors.append(diagnostic("DECISION_FIELD_BOUNDARY_INVALID", subject))
        elif source_class == "lab":
            if row["aggregation_method"] != "median_v1" or minimum != 3:
                errors.append(diagnostic("PERCENTILE_METHOD_INVALID", subject))
            if row["decision_use"] != "diagnostic_only":
                errors.append(diagnostic("DECISION_LAB_BOUNDARY_INVALID", subject))

        normalized: Dict[str, object] = {
            **row,
            "start_value": start,
            "end_value": end,
            "window_days_value": days,
            "min_observations_value": minimum,
        }
        window_map[window_id] = normalized
        pair = (source_class, release_version)
        if pair in pair_map:
            errors.append(
                diagnostic(
                    "WINDOW_CONTRACT_MISMATCH",
                    "duplicate_pair/{}/{}".format(source_class, release_version),
                )
            )
        else:
            pair_map[pair] = normalized

    actual_ids = set(window_map)
    expected_ids = set(EXPECTED_WINDOWS)
    for window_id in sorted(expected_ids - actual_ids):
        errors.append(diagnostic("WINDOW_CONTRACT_MISMATCH", "missing/{}".format(window_id)))

    field_baseline = pair_map.get(("field", "baseline-v1"))
    field_candidate = pair_map.get(("field", "candidate-v2"))
    if field_baseline is not None and field_candidate is not None:
        baseline_end = field_baseline.get("end_value")
        candidate_start = field_candidate.get("start_value")
        if (
            isinstance(baseline_end, datetime)
            and isinstance(candidate_start, datetime)
            and baseline_end > candidate_start
        ):
            errors.append(
                diagnostic(
                    "WINDOW_OVERLAP",
                    "field/baseline-v1/candidate-v2",
                )
            )
    return window_map, pair_map


def validate_budgets(
    rows: Sequence[Dict[str, str]], errors: List[str]
) -> Dict[Tuple[str, str], Dict[str, object]]:
    budget_map: Dict[Tuple[str, str], Dict[str, object]] = {}
    expected_keys = {
        (page_type, metric_name)
        for page_type in PAGE_TYPES
        for metric_name in FIELD_METRIC_ORDER
    }
    for row_number, row in enumerate(rows, 2):
        subject = "{}/{}".format(row["page_type"], row["metric_name"])
        if any(not row[field].strip() for field in BUDGET_FIELDS):
            errors.append(diagnostic("DATA_REQUIRED_EMPTY", "budgets.csv:{}".format(row_number)))
        key = (row["page_type"], row["metric_name"])
        if key in budget_map:
            errors.append(diagnostic("DATA_DUPLICATE_KEY", "budgets.csv/{}".format(subject)))
            continue
        if row["page_type"] not in PAGE_TYPES or row["metric_name"] not in METRIC_CONTRACTS:
            errors.append(diagnostic("BUDGET_SET_MISMATCH", subject))

        good = parse_decimal(
            row["good_threshold"], "{}/good_threshold".format(subject), errors
        )
        poor = parse_decimal(
            row["poor_threshold"], "{}/poor_threshold".format(subject), errors
        )
        max_regression = parse_decimal(
            row["max_p75_regression"],
            "{}/max_p75_regression".format(subject),
            errors,
        )
        contract = METRIC_CONTRACTS.get(row["metric_name"])
        if contract is not None and row["metric_name"] in FIELD_METRIC_ORDER:
            if row["unit"] != contract["unit"]:
                errors.append(diagnostic("DATA_UNIT_MISMATCH", subject))
            if good is not None and good != contract["good"]:
                errors.append(diagnostic("BUDGET_THRESHOLD_MISMATCH", "{}/good".format(subject)))
            if poor is not None and poor != contract["poor"]:
                errors.append(diagnostic("BUDGET_THRESHOLD_MISMATCH", "{}/poor".format(subject)))
            if max_regression is not None and max_regression != contract["max_regression"]:
                errors.append(diagnostic("BUDGET_REGRESSION_LIMIT_MISMATCH", subject))
        if good is not None and poor is not None and poor <= good:
            errors.append(diagnostic("BUDGET_THRESHOLD_MISMATCH", "{}/range".format(subject)))
        if row["policy_version"] != POLICY_VERSION:
            errors.append(diagnostic("BUDGET_POLICY_MISMATCH", subject))
        budget_map[key] = {
            **row,
            "good_value": good,
            "poor_value": poor,
            "max_regression_value": max_regression,
        }

    actual_keys = set(budget_map)
    for page_type, metric_name in sorted(expected_keys - actual_keys):
        errors.append(
            diagnostic("BUDGET_SET_MISMATCH", "missing/{}/{}".format(page_type, metric_name))
        )
    for page_type, metric_name in sorted(actual_keys - expected_keys):
        errors.append(
            diagnostic("BUDGET_SET_MISMATCH", "unknown/{}/{}".format(page_type, metric_name))
        )
    return budget_map


def validate_claims(
    rows: Sequence[Dict[str, str]], errors: List[str]
) -> Dict[Tuple[str, str], Dict[str, object]]:
    claim_map: Dict[Tuple[str, str], Dict[str, object]] = {}
    expected_keys = {
        (page_type, metric_name)
        for page_type in PAGE_TYPES
        for metric_name in FIELD_METRIC_ORDER
    }
    for row_number, row in enumerate(rows, 2):
        subject = "{}/{}".format(row["page_type"], row["metric_name"])
        if any(not row[field].strip() for field in CLAIM_FIELDS):
            errors.append(diagnostic("DATA_REQUIRED_EMPTY", "claims.csv:{}".format(row_number)))
        key = (row["page_type"], row["metric_name"])
        if key in claim_map:
            errors.append(diagnostic("DATA_DUPLICATE_KEY", "claims.csv/{}".format(subject)))
            continue
        if row["page_type"] not in PAGE_TYPES or row["metric_name"] not in METRIC_CONTRACTS:
            errors.append(diagnostic("CLAIM_SET_MISMATCH", subject))

        baseline = parse_decimal(
            row["expected_baseline_p75"],
            "{}/expected_baseline_p75".format(subject),
            errors,
        )
        candidate = parse_decimal(
            row["expected_candidate_p75"],
            "{}/expected_candidate_p75".format(subject),
            errors,
        )
        delta = parse_decimal(
            row["expected_delta"],
            "{}/expected_delta".format(subject),
            errors,
            allow_negative=True,
        )
        if row["expected_candidate_status"] not in {
            "GOOD",
            "NEEDS_IMPROVEMENT",
            "POOR",
        }:
            errors.append(diagnostic("DATA_ENUM_INVALID", "{}/status".format(subject)))
        if row["expected_budget_status"] not in {"PASS", "FAIL"}:
            errors.append(diagnostic("DATA_ENUM_INVALID", "{}/budget_status".format(subject)))
        if row["expected_release_eligible"] not in {"true", "false"}:
            errors.append(diagnostic("DATA_ENUM_INVALID", "{}/release_eligible".format(subject)))
        claim_map[key] = {
            **row,
            "baseline_value": baseline,
            "candidate_value": candidate,
            "delta_value": delta,
        }

    actual_keys = set(claim_map)
    for page_type, metric_name in sorted(expected_keys - actual_keys):
        errors.append(
            diagnostic("CLAIM_SET_MISMATCH", "missing/{}/{}".format(page_type, metric_name))
        )
    for page_type, metric_name in sorted(actual_keys - expected_keys):
        errors.append(
            diagnostic("CLAIM_SET_MISMATCH", "unknown/{}/{}".format(page_type, metric_name))
        )
    return claim_map


def validate_observations(
    rows: Sequence[Dict[str, str]],
    window_map: Dict[str, Dict[str, object]],
    pair_map: Dict[Tuple[str, str], Dict[str, object]],
    errors: List[str],
) -> Dict[Tuple[str, str, str, str, str], Tuple[Decimal, int]]:
    weighted_groups: Dict[
        Tuple[str, str, str, str, str], List[Tuple[Decimal, int]]
    ] = defaultdict(list)
    observation_ids = set()
    form_factors: Dict[Tuple[str, str, str, str], set] = defaultdict(set)
    lab_run_metrics: Dict[Tuple[str, str, str], Dict[str, set]] = defaultdict(
        lambda: defaultdict(set)
    )
    lab_run_owners: Dict[str, Tuple[str, str, str]] = {}
    lab_run_metric_keys = set()

    for row_number, row in enumerate(rows, 2):
        observation_id = row["observation_id"]
        subject = observation_id or "observations.csv:{}".format(row_number)
        if any(not row[field].strip() for field in OBSERVATION_FIELDS):
            errors.append(diagnostic("DATA_REQUIRED_EMPTY", subject))
        if not observation_id or observation_id in observation_ids:
            errors.append(diagnostic("DATA_DUPLICATE_KEY", "observations.csv/{}".format(subject)))
        observation_ids.add(observation_id)

        source_class = row["source_class"]
        page_type = row["page_type"]
        metric_name = row["metric_name"]
        release_version = row["release_version"]
        if source_class not in SOURCE_CLASSES:
            errors.append(diagnostic("DATA_ENUM_INVALID", "{}/source_class".format(subject)))
        if page_type not in PAGE_TYPES:
            errors.append(diagnostic("METRIC_SET_MISMATCH", "{}/page_type".format(subject)))
        contract = METRIC_CONTRACTS.get(metric_name)
        if contract is None:
            errors.append(diagnostic("METRIC_SET_MISMATCH", "{}/metric_name".format(subject)))
        else:
            if row["metric_version"] != contract["version"]:
                errors.append(diagnostic("METRIC_VERSION_MISMATCH", subject))
            if row["unit"] != contract["unit"]:
                errors.append(diagnostic("DATA_UNIT_MISMATCH", subject))
        if release_version not in RELEASE_ORDER:
            errors.append(diagnostic("DATA_ENUM_INVALID", "{}/release_version".format(subject)))
        allowed_metric = False
        if source_class == "field":
            if metric_name == "TBT":
                errors.append(diagnostic("METRIC_FIELD_PROXY_INVALID", subject))
            elif metric_name not in FIELD_METRIC_ORDER:
                errors.append(diagnostic("METRIC_SET_MISMATCH", "{}/field_metric".format(subject)))
            else:
                allowed_metric = True
        elif source_class == "lab":
            if metric_name == "INP":
                errors.append(diagnostic("METRIC_LAB_INP_UNAVAILABLE", subject))
            elif metric_name not in LAB_METRIC_ORDER:
                errors.append(diagnostic("METRIC_SET_MISMATCH", "{}/lab_metric".format(subject)))
            else:
                allowed_metric = True

        value = parse_decimal(row["value"], "{}/value".format(subject), errors)
        count = parse_positive_integer(row["count"], "{}/count".format(subject), errors)
        window = window_map.get(row["window_id"])
        if window is None:
            errors.append(diagnostic("WINDOW_REFERENCE_UNKNOWN", subject))
            continue
        form_factor = str(window["form_factor"])
        if source_class != window["source_class"]:
            errors.append(diagnostic("WINDOW_SOURCE_MISMATCH", subject))
        if release_version != window["release_version"]:
            errors.append(diagnostic("WINDOW_RELEASE_MISMATCH", subject))

        if source_class == "field":
            if row["run_id"] != "NA":
                errors.append(diagnostic("FIELD_RUN_ID_INVALID", subject))
        elif source_class == "lab":
            if row["run_id"] == "NA" or not row["run_id"]:
                errors.append(diagnostic("DECISION_LAB_RUN_ID_INVALID", subject))
            if count is not None and count != 1:
                errors.append(diagnostic("PERCENTILE_METHOD_INVALID", "{}/count".format(subject)))

        valid_group = (
            source_class in SOURCE_CLASSES
            and page_type in PAGE_TYPES
            and contract is not None
            and allowed_metric
            and row["metric_version"] == contract["version"]
            and row["unit"] == contract["unit"]
            and release_version in RELEASE_ORDER
            and source_class == window["source_class"]
            and release_version == window["release_version"]
            and form_factor == FORM_FACTOR
            and value is not None
            and count is not None
        )
        if valid_group:
            key = (source_class, page_type, form_factor, metric_name, release_version)
            weighted_groups[key].append((value, count))
            form_factors[(source_class, page_type, metric_name, release_version)].add(
                form_factor
            )
            if source_class == "lab":
                owner = (page_type, form_factor, release_version)
                run_id = row["run_id"]
                previous_owner = lab_run_owners.get(run_id)
                if previous_owner is not None and previous_owner != owner:
                    errors.append(
                        diagnostic(
                            "DATA_DUPLICATE_KEY",
                            "lab_run_id/{}/mixed_group".format(run_id),
                        )
                    )
                else:
                    lab_run_owners[run_id] = owner
                run_metric_key = owner + (run_id, metric_name)
                if run_metric_key in lab_run_metric_keys:
                    errors.append(
                        diagnostic(
                            "DATA_DUPLICATE_KEY",
                            "lab_run_metric/{}/{}/{}/{}".format(
                                page_type, release_version, run_id, metric_name
                            ),
                        )
                    )
                lab_run_metric_keys.add(run_metric_key)
                lab_run_metrics[owner][run_id].add(metric_name)

    for base_key, factors in form_factors.items():
        if len(factors) > 1:
            errors.append(
                diagnostic(
                    "METRIC_FORM_FACTOR_MIXED",
                    "{}/{}/{}/{}".format(*base_key),
                )
            )

    expected_lab_metrics = set(LAB_METRIC_ORDER)
    for page_type in PAGE_TYPES:
        for release_version in RELEASE_ORDER:
            owner = (page_type, FORM_FACTOR, release_version)
            runs = lab_run_metrics.get(owner, {})
            subject = "lab_runs/{}/{}/{}".format(*owner)
            if len(runs) != 3:
                errors.append(diagnostic("PERCENTILE_METHOD_INVALID", subject))
            for run_id, metrics in sorted(runs.items()):
                if metrics != expected_lab_metrics:
                    errors.append(
                        diagnostic(
                            "METRIC_SET_MISMATCH",
                            "lab_run/{}/{}/{}/{}".format(
                                page_type, release_version, run_id, ",".join(sorted(metrics))
                            ),
                        )
                    )

    statistics: Dict[
        Tuple[str, str, str, str, str], Tuple[Decimal, int]
    ] = {}
    for source_class in SOURCE_CLASSES:
        metric_order = (
            FIELD_METRIC_ORDER if source_class == "field" else LAB_METRIC_ORDER
        )
        for page_type in PAGE_TYPES:
            for metric_name in metric_order:
                for release_version in RELEASE_ORDER:
                    key = (
                        source_class,
                        page_type,
                        FORM_FACTOR,
                        metric_name,
                        release_version,
                    )
                    values = weighted_groups.get(key, [])
                    subject = "{}/{}/{}/{}/{}".format(*key)
                    if not values:
                        errors.append(diagnostic("PERCENTILE_INPUT_MISSING", subject))
                        continue
                    if source_class == "field":
                        statistic, sample_count = nearest_rank_p75(values)
                    else:
                        statistic, sample_count = median_v1(values)
                    statistics[key] = (statistic, sample_count)
                    window = pair_map.get((source_class, release_version))
                    if window is None:
                        continue
                    minimum = window.get("min_observations_value")
                    if isinstance(minimum, int) and sample_count < minimum:
                        if source_class == "field":
                            errors.append(
                                diagnostic("FIELD_SAMPLE_INSUFFICIENT", subject)
                            )
                        else:
                            errors.append(
                                diagnostic("PERCENTILE_INPUT_MISSING", subject)
                            )
                    if source_class == "lab" and sample_count != 3:
                        errors.append(diagnostic("PERCENTILE_METHOD_INVALID", subject))
    return statistics


def compare_claim(
    claim: Dict[str, object],
    field: str,
    actual: object,
    subject: str,
    errors: List[str],
) -> None:
    expected = claim[field]
    if isinstance(actual, Decimal):
        if not isinstance(expected, Decimal) or expected != actual:
            errors.append(diagnostic("CLAIM_VALUE_MISMATCH", "{}/{}".format(subject, field)))
    elif expected != actual:
        errors.append(diagnostic("CLAIM_STATUS_MISMATCH", "{}/{}".format(subject, field)))


def validate_fixture(
    data: Dict[str, object], fixture_directory: Path
) -> Tuple[List[str], str]:
    errors: List[str] = []
    windows = data["windows"]
    budgets = data["budgets"]
    claims = data["claims"]
    observations = data["observations"]
    assert isinstance(windows, list)
    assert isinstance(budgets, list)
    assert isinstance(claims, list)
    assert isinstance(observations, list)

    window_map, pair_map = validate_windows(windows, errors)
    budget_map = validate_budgets(budgets, errors)
    claim_map = validate_claims(claims, errors)
    statistics = validate_observations(
        observations, window_map, pair_map, errors
    )

    field_results: Dict[Tuple[str, str], Dict[str, object]] = {}
    lab_results: Dict[Tuple[str, str], Dict[str, object]] = {}
    for page_type in PAGE_TYPES:
        for metric_name in FIELD_METRIC_ORDER:
            key = (page_type, metric_name)
            subject = "{}/{}".format(page_type, metric_name)
            budget = budget_map.get(key)
            claim = claim_map.get(key)
            field_baseline = statistics.get(
                ("field", page_type, FORM_FACTOR, metric_name, "baseline-v1")
            )
            field_candidate = statistics.get(
                ("field", page_type, FORM_FACTOR, metric_name, "candidate-v2")
            )
            if budget is None or field_baseline is None or field_candidate is None:
                continue
            max_regression = budget.get("max_regression_value")
            if not isinstance(max_regression, Decimal):
                continue
            baseline_p75, baseline_n = field_baseline
            candidate_p75, candidate_n = field_candidate
            candidate_status = status_for(metric_name, candidate_p75)
            delta = candidate_p75 - baseline_p75
            budget_status = "PASS" if delta <= max_regression else "FAIL"
            baseline_window = pair_map.get(("field", "baseline-v1"), {})
            candidate_window = pair_map.get(("field", "candidate-v2"), {})
            baseline_minimum = baseline_window.get("min_observations_value", 8)
            candidate_minimum = candidate_window.get("min_observations_value", 8)
            sample_sufficient = (
                isinstance(baseline_minimum, int)
                and isinstance(candidate_minimum, int)
                and baseline_n >= baseline_minimum
                and candidate_n >= candidate_minimum
            )
            release_eligible = (
                sample_sufficient
                and candidate_status == "GOOD"
                and budget_status == "PASS"
            )
            if candidate_status != "GOOD":
                errors.append(diagnostic("FIELD_CANDIDATE_NOT_GOOD", subject))
            if budget_status != "PASS":
                errors.append(diagnostic("BUDGET_REGRESSION_EXCEEDED", subject))

            field_results[key] = {
                "baseline_p75": baseline_p75,
                "baseline_n": baseline_n,
                "candidate_p75": candidate_p75,
                "candidate_n": candidate_n,
                "candidate_status": candidate_status,
                "delta": delta,
                "budget_limit": max_regression,
                "budget_status": budget_status,
                "release_eligible": release_eligible,
            }
            if claim is not None:
                compare_claim(
                    claim,
                    "baseline_value",
                    baseline_p75,
                    subject,
                    errors,
                )
                compare_claim(
                    claim,
                    "candidate_value",
                    candidate_p75,
                    subject,
                    errors,
                )
                compare_claim(claim, "delta_value", delta, subject, errors)
                compare_claim(
                    claim,
                    "expected_candidate_status",
                    candidate_status,
                    subject,
                    errors,
                )
                compare_claim(
                    claim,
                    "expected_budget_status",
                    budget_status,
                    subject,
                    errors,
                )
                compare_claim(
                    claim,
                    "expected_release_eligible",
                    "true" if release_eligible else "false",
                    subject,
                    errors,
                )

    for page_type in PAGE_TYPES:
        for metric_name in LAB_METRIC_ORDER:
            key = (page_type, metric_name)
            lab_baseline = statistics.get(
                ("lab", page_type, FORM_FACTOR, metric_name, "baseline-v1")
            )
            lab_candidate = statistics.get(
                ("lab", page_type, FORM_FACTOR, metric_name, "candidate-v2")
            )
            if lab_baseline is not None and lab_candidate is not None:
                lab_results[key] = {
                    "baseline_median": lab_baseline[0],
                    "baseline_n": lab_baseline[1],
                    "candidate_median": lab_candidate[0],
                    "candidate_n": lab_candidate[1],
                }

    expected_result_count = len(PAGE_TYPES) * len(FIELD_METRIC_ORDER)
    synthetic_gate = (
        len(field_results) == expected_result_count
        and all(
            bool(result["release_eligible"])
            for result in field_results.values()
        )
    )
    if not synthetic_gate:
        errors.append(diagnostic("DECISION_RELEASE_GATE_FAILED", "computed_synthetic_release_gate"))

    report_lines = [
        "schema_version={}".format(SCHEMA_VERSION),
        "fixture_contract=last_known_good",
        "evidence_mode=synthetic_fixture",
        "fixture_sha256={}".format(fixture_sha256(fixture_directory)),
        "metric_contract={}".format(METRIC_CONTRACT),
        "threshold_source={}".format(THRESHOLD_SOURCE),
        "threshold_source_checked_at={}".format(THRESHOLD_SOURCE_CHECKED_AT),
        "field_metric_set={}".format(",".join(FIELD_METRIC_ORDER)),
        "lab_metric_set={}".format(",".join(LAB_METRIC_ORDER)),
        "lab_inp=NOT_AVAILABLE",
        "percentile_method=nearest_rank_v1",
        "lab_aggregation=median_v1",
        "field_window_days=28",
        "form_factor={}".format(FORM_FACTOR),
        "page_type_count={}".format(len(PAGE_TYPES)),
    ]
    for page_type in PAGE_TYPES:
        for metric_name in FIELD_METRIC_ORDER:
            result = field_results.get((page_type, metric_name))
            if result is None:
                continue
            report_lines.append(
                "field={}|form_factor={}|metric={}|version={}|unit={}"
                "|baseline_p75={}|baseline_n={}|candidate_p75={}|candidate_n={}"
                "|candidate_status={}|delta={}|budget_limit={}|budget_status={}"
                "|release_eligible={}".format(
                    page_type,
                    FORM_FACTOR,
                    metric_name,
                    METRIC_CONTRACTS[metric_name]["version"],
                    METRIC_CONTRACTS[metric_name]["unit"],
                    format_value(metric_name, result["baseline_p75"]),
                    result["baseline_n"],
                    format_value(metric_name, result["candidate_p75"]),
                    result["candidate_n"],
                    result["candidate_status"],
                    format_value(metric_name, result["delta"]),
                    format_value(metric_name, result["budget_limit"]),
                    result["budget_status"],
                    "true" if result["release_eligible"] else "false",
                )
            )
    for page_type in PAGE_TYPES:
        for metric_name in LAB_METRIC_ORDER:
            result = lab_results.get((page_type, metric_name))
            if result is None:
                continue
            role = (
                "diagnostic_proxy_only"
                if metric_name == "TBT"
                else "diagnostic_only"
            )
            report_lines.append(
                "lab={}|form_factor={}|metric={}|version={}|unit={}"
                "|baseline_median={}|baseline_n={}|candidate_median={}|candidate_n={}"
                "|role={}|decision_use=diagnostic_only".format(
                    page_type,
                    FORM_FACTOR,
                    metric_name,
                    METRIC_CONTRACTS[metric_name]["version"],
                    METRIC_CONTRACTS[metric_name]["unit"],
                    format_value(metric_name, result["baseline_median"]),
                    result["baseline_n"],
                    format_value(metric_name, result["candidate_median"]),
                    result["candidate_n"],
                    role,
                )
            )
    report_lines.append(
        "computed_synthetic_release_gate={}".format(
            "PASS" if synthetic_gate else "FAIL"
        )
    )
    report_lines.append("production_field_evidence=NOT_AVAILABLE")
    report_lines.append("desktop_evidence=NOT_AVAILABLE")
    report_lines.append("production_decision=HOLD")
    return sorted(set(errors)), "\n".join(report_lines) + "\n"


def verify_one(fixture_name: str) -> Tuple[bytes, int]:
    data, load_errors = load_fixture(FIXTURE_ROOT / fixture_name)
    diagnostics = list(load_errors)
    report = ""
    if data is not None:
        validation_errors, report = validate_fixture(
            data, FIXTURE_ROOT / fixture_name
        )
        diagnostics.extend(validation_errors)
    if fixture_name == "broken":
        if not diagnostics:
            diagnostics = [
                diagnostic("BROKEN_EXPECTED_FAILURE_MISSING", fixture_name)
            ]
        return render_diagnostics(diagnostics), 1
    if diagnostics:
        return render_diagnostics(diagnostics), 1

    actual_report = report.encode("utf-8")
    if actual_report != read_bytes(FIXED_GOLDEN_PATH):
        return render_diagnostics(
            [diagnostic("REPORT_GOLDEN_MISMATCH", fixture_name)]
        ), 1
    if fixture_name == "rollback":
        fixed = FIXTURE_ROOT / "fixed"
        rollback = FIXTURE_ROOT / "rollback"
        if any(
            read_bytes(fixed / filename) != read_bytes(rollback / filename)
            for filename in FIXTURE_FILES
        ):
            return render_diagnostics(
                [diagnostic("ROLLBACK_SNAPSHOT_MISMATCH", fixture_name)]
            ), 1
    return actual_report, 0


def verify_math_boundaries() -> bool:
    """Exercise the exact rank, median, threshold, and budget boundaries."""

    p75_three, n_three = nearest_rank_p75(
        (
            (Decimal("1"), 1),
            (Decimal("2"), 1),
            (Decimal("3"), 1),
        )
    )
    p75_four, n_four = nearest_rank_p75(
        (
            (Decimal("1"), 1),
            (Decimal("2"), 1),
            (Decimal("3"), 1),
            (Decimal("4"), 1),
        )
    )
    median, median_n = median_v1(
        (
            (Decimal("1"), 1),
            (Decimal("2"), 1),
            (Decimal("3"), 1),
        )
    )
    return (
        (p75_three, n_three) == (Decimal("3"), 3)
        and (p75_four, n_four) == (Decimal("3"), 4)
        and (median, median_n) == (Decimal("2"), 3)
        and status_for("LCP", Decimal("2500")) == "GOOD"
        and status_for("INP", Decimal("200")) == "GOOD"
        and status_for("CLS", Decimal("0.100")) == "GOOD"
        and status_for("LCP", Decimal("4000")) == "NEEDS_IMPROVEMENT"
        and status_for("INP", Decimal("500")) == "NEEDS_IMPROVEMENT"
        and status_for("CLS", Decimal("0.250")) == "NEEDS_IMPROVEMENT"
        and Decimal("0.020") <= Decimal("0.020")
    )


def run_suite() -> int:
    broken_output, broken_exit = verify_one("broken")
    fixed_output, fixed_exit = verify_one("fixed")
    rollback_output, rollback_exit = verify_one("rollback")
    expected_broken = read_bytes(BROKEN_GOLDEN_PATH)
    expected_fixed = read_bytes(FIXED_GOLDEN_PATH)
    fixed = FIXTURE_ROOT / "fixed"
    rollback = FIXTURE_ROOT / "rollback"
    parity = all(
        read_bytes(fixed / filename) == read_bytes(rollback / filename)
        for filename in FIXTURE_FILES
    )
    broken_ok = broken_exit == 1 and broken_output == expected_broken
    fixed_ok = fixed_exit == 0 and fixed_output == expected_fixed
    rollback_ok = rollback_exit == 0 and rollback_output == expected_fixed
    math_ok = verify_math_boundaries()
    print("broken diagnostics: {}".format("PASS" if broken_ok else "FAIL"))
    print("fixed report: {}".format("PASS" if fixed_ok else "FAIL"))
    print("rollback report: {}".format("PASS" if rollback_ok else "FAIL"))
    print("rollback byte equivalence: {}".format("PASS" if parity else "FAIL"))
    print("percentile math boundaries: {}".format("PASS" if math_ok else "FAIL"))
    passed = broken_ok and fixed_ok and rollback_ok and parity and math_ok
    print("verification: {}".format("PASS" if passed else "FAIL"))
    return 0 if passed else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixture", choices=("broken", "fixed", "rollback"))
    args = parser.parse_args()
    if args.fixture:
        output, exit_code = verify_one(args.fixture)
        sys.stdout.buffer.write(output)
        return exit_code
    return run_suite()


if __name__ == "__main__":
    raise SystemExit(main())
