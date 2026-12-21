#!/usr/bin/env python3
"""Verify deterministic site-migration evidence fixtures and bundles."""

from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import io
import ipaddress
import os
import re
import shutil
import sys
import tempfile
from collections import defaultdict
from datetime import date, datetime, time, timedelta
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from typing import Dict, List, Mapping, Optional, Sequence, Tuple
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
LAB_ROOT = ROOT / "labs" / "site-migration"
FIXTURE_ROOT = Path(
    os.environ.get(
        "SEO_SITE_MIGRATION_FIXTURE_ROOT", str(LAB_ROOT / "fixtures")
    )
)
BROKEN_GOLDEN_PATH = LAB_ROOT / "expected" / "broken-diagnostics.txt"
FIXED_GOLDEN_PATH = LAB_ROOT / "expected" / "fixed-report.txt"
BLANK_BUNDLE_GOLDEN_PATH = (
    LAB_ROOT / "expected" / "blank-bundle-diagnostics.txt"
)
BUNDLE_TEMPLATE_PATH = LAB_ROOT / "templates" / "evidence-bundle.md"
BUNDLE_EXAMPLE_PATH = (
    LAB_ROOT / "templates" / "evidence-bundle-example.md"
)

STAGE_FIELDS = (
    "migration_id",
    "scenario_id",
    "stage_id",
    "stage_type",
    "stage_order",
    "scope_cutoff",
    "move_strategy",
    "source_release",
    "target_release",
    "window_start",
    "window_end",
    "activated_at",
    "evaluated_at",
    "max_redirect_hops",
    "max_redirect_hops_authority",
    "max_verified_5xx_rate",
    "min_endpoint_revisit_coverage",
    "max_revisit_completion_hours",
    "threshold_basis",
    "redirect_retention",
    "old_domain_control",
    "change_of_address_applicability",
    "change_of_address_effect_window",
    "change_of_address_state",
    "rollback_mode",
    "rollback_source_stage",
    "rollback_triggered_at",
    "rollback_completed_at",
    "rollback_rto_minutes",
    "contract_version",
)
URL_MAP_FIELDS = (
    "inventory_id",
    "migration_id",
    "map_id",
    "target_id",
    "old_url",
    "new_url",
    "mapping_state",
    "mapping_action",
    "consolidation_group_id",
    "page_type",
    "criticality",
    "activation_stage",
    "inventory_source_set",
    "registered_at",
    "approved_at",
    "exclusion_reason",
    "equivalence_status",
    "equivalence_evidence_ref",
    "equivalence_evidence_sha256",
    "owner",
    "map_version",
)
HTTP_FIELDS = (
    "observation_id",
    "scenario_id",
    "stage_id",
    "probe_id",
    "subject_kind",
    "subject_id",
    "entry_kind",
    "hop_index",
    "response_url",
    "http_status",
    "location_url",
    "collection_status",
    "fetched_at",
    "deployment_version",
    "index_state",
    "declared_canonical",
    "evidence_ref",
    "evidence_sha256",
)
LINK_FIELDS = (
    "record_type",
    "scenario_id",
    "stage_id",
    "scan_id",
    "source_id",
    "source_url",
    "collection_status",
    "registered_at",
    "observed_at",
    "deployment_version",
    "edge_set_sha256",
    "edge_id",
    "dom_locator",
    "target_map_id",
    "planned_action",
    "observed_href",
)
SITEMAP_FIELDS = (
    "record_type",
    "scenario_id",
    "stage_id",
    "sitemap_id",
    "sitemap_role",
    "sitemap_url",
    "collection_status",
    "http_status",
    "retrieved_at",
    "artifact_ref",
    "artifact_sha256",
    "entry_id",
    "loc",
    "lastmod",
)
CRAWL_FIELDS = (
    "record_type",
    "scenario_id",
    "stage_id",
    "window_id",
    "window_start",
    "window_end",
    "coverage_status",
    "expected_shards",
    "observed_shards",
    "artifact_ref",
    "artifact_sha256",
    "crawler_name",
    "ua_token",
    "reverse_dns_suffix",
    "ip_range_id",
    "robots_behavior",
    "event_id",
    "timestamp",
    "hostname",
    "path",
    "query",
    "http_status",
    "user_agent",
    "source_ip",
    "reverse_dns",
    "forward_dns_ip",
    "ip_range_match",
    "crawler_category",
    "identity_status",
    "deployment_version",
)
CLAIM_FIELDS = (
    "claim_id",
    "scenario_id",
    "stage_id",
    "metric_id",
    "expected_numerator",
    "expected_denominator",
    "expected_lower_bound",
    "expected_upper_bound",
    "expected_status",
    "expected_gate",
    "decision_eligible",
    "limitation",
)

FIXTURE_FILES = (
    "claims.csv",
    "crawl-events.csv",
    "http-observations.csv",
    "internal-links.csv",
    "sitemap-entries.csv",
    "stages.csv",
    "url-map.csv",
)
SCHEMA_VERSION = "site_migration_fixture_v1"
CONTRACT_VERSION = "site_migration_contract_v1"
SOURCE_CHECKED_AT = "2026-07-24"
GOOGLEBOT_VERIFICATION_SOURCE = (
    "https://developers.google.com/crawling/docs/"
    "crawlers-fetchers/verify-google-requests"
)
NOT_AVAILABLE = "NOT_AVAILABLE"
NOT_APPLICABLE = "NOT_APPLICABLE"
STAGE_TYPES = (
    "PRECHECK",
    "CANARY",
    "RAMP",
    "FULL",
    "POSTCHECK",
    "ROLLBACK",
)
STAGE_IDS = {
    "PRECHECK": "ST-PRECHECK",
    "CANARY": "ST-CANARY",
    "RAMP": "ST-RAMP",
    "FULL": "ST-FULL",
    "POSTCHECK": "ST-POSTCHECK",
    "ROLLBACK": "ST-ROLLBACK",
}
COHORT_RANK = {"CANARY": 1, "RAMP": 2, "FULL": 3}
INVENTORY_IDS = {"I{:02d}".format(index) for index in range(1, 11)}
APPROVED_MAP_IDS = {"M{:02d}".format(index) for index in range(1, 9)}
GOOGLEBOT_TEST_RANGE = ipaddress.ip_network("66.249.66.0/24")
RATE_QUANTUM = Decimal("0.000001")

BUNDLE_SECTIONS = {
    "Decision identity": (
        "Schema version",
        "Fixture SHA-256",
        "Contract version",
        "Source checked at",
    ),
    "Frozen URL inventory": ("Evidence",),
    "HTTP cutover": ("Evidence",),
    "Internal links": ("Evidence",),
    "Sitemaps": ("Evidence",),
    "Crawler revisit": ("Evidence",),
    "Search recovery": ("Evidence",),
    "Rollback": ("Evidence",),
    "Decision": (
        "Postcheck gate",
        "Search recovery claim",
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
    "Frozen URL inventory": (
        "labs/site-migration/fixtures/fixed/url-map.csv",
        "file",
    ),
    "HTTP cutover": (
        "labs/site-migration/fixtures/fixed/http-observations.csv",
        "file",
    ),
    "Internal links": (
        "labs/site-migration/fixtures/fixed/internal-links.csv",
        "file",
    ),
    "Sitemaps": (
        "labs/site-migration/fixtures/fixed/sitemap-entries.csv",
        "file",
    ),
    "Crawler revisit": (
        "labs/site-migration/fixtures/fixed/crawl-events.csv",
        "file",
    ),
    "Rollback": (
        "labs/site-migration/fixtures/rollback",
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


def valid_sha256(value: str) -> bool:
    return re.fullmatch(r"[0-9a-f]{64}", value) is not None


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def framed_digest(items: Sequence[Tuple[str, bytes]]) -> str:
    digest = hashlib.sha256()
    for name_text, payload in items:
        name = name_text.encode("utf-8")
        digest.update(len(name).to_bytes(8, "big"))
        digest.update(name)
        digest.update(len(payload).to_bytes(8, "big"))
        digest.update(payload)
    return digest.hexdigest()


def fixture_sha256(directory: Path) -> str:
    return framed_digest(
        [
            (filename, read_bytes(directory / filename))
            for filename in sorted(FIXTURE_FILES)
        ]
    )


def row_set_sha256(
    rows: Sequence[Mapping[str, str]],
    key_field: str,
    fields: Sequence[str],
) -> str:
    items: List[Tuple[str, bytes]] = []
    for row in sorted(rows, key=lambda value: value[key_field]):
        payload = io.StringIO()
        writer = csv.writer(payload, lineterminator="\n")
        writer.writerow([row[field] for field in fields])
        items.append((row[key_field], payload.getvalue().encode("utf-8")))
    return framed_digest(items)


def value_set_sha256(values: Sequence[str]) -> str:
    return framed_digest(
        [(str(index), value.encode("utf-8")) for index, value in enumerate(sorted(values))]
    )


def directory_snapshot(directory: Path) -> Optional[Dict[str, bytes]]:
    if not directory.is_dir() or directory.is_symlink():
        return None
    snapshot: Dict[str, bytes] = {}
    try:
        paths = sorted(directory.rglob("*"))
    except OSError:
        return None
    for path in paths:
        if path.is_symlink():
            return None
        if path.is_dir():
            continue
        if not path.is_file():
            return None
        snapshot[path.relative_to(directory).as_posix()] = read_bytes(path)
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


def parse_timestamp(
    value: str,
    subject: str,
    errors: List[str],
    code: str = "MIGRATION_STAGE_TIME_INVALID",
    allow_not_applicable: bool = False,
) -> Optional[datetime]:
    if allow_not_applicable and value == NOT_APPLICABLE:
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        errors.append(diagnostic(code, subject))
        return None
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        errors.append(diagnostic(code, subject))
        return None
    return parsed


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


def rate(numerator: int, denominator: int) -> str:
    if denominator == 0:
        return NOT_APPLICABLE
    return str(
        (Decimal(numerator) / Decimal(denominator)).quantize(
            RATE_QUANTUM, rounding=ROUND_HALF_UP
        )
    )


def read_csv(
    directory: Path,
    filename: str,
    fields: Tuple[str, ...],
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
        reader = csv.DictReader(io.StringIO(payload.decode("utf-8"), newline=""))
        if tuple(reader.fieldnames or ()) != fields:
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


def load_fixture(
    directory: Path,
) -> Tuple[Optional[Dict[str, List[Dict[str, str]]]], List[str]]:
    errors: List[str] = []
    if not directory.is_dir():
        return None, [diagnostic("DATA_FILE_MISSING", directory.name)]
    if exact_fixture_snapshot(directory) is None:
        errors.append(diagnostic("DATA_FILE_SET_MISMATCH", directory.name))
    data = {
        "stages": read_csv(directory, "stages.csv", STAGE_FIELDS, errors),
        "url_map": read_csv(directory, "url-map.csv", URL_MAP_FIELDS, errors),
        "http": read_csv(
            directory, "http-observations.csv", HTTP_FIELDS, errors
        ),
        "links": read_csv(
            directory, "internal-links.csv", LINK_FIELDS, errors
        ),
        "sitemaps": read_csv(
            directory, "sitemap-entries.csv", SITEMAP_FIELDS, errors
        ),
        "crawl": read_csv(
            directory, "crawl-events.csv", CRAWL_FIELDS, errors
        ),
        "claims": read_csv(directory, "claims.csv", CLAIM_FIELDS, errors),
    }
    if errors:
        return None, sorted(set(errors))
    return data, []


def validate_stages(
    rows: Sequence[Dict[str, str]],
    errors: List[str],
    holds: Dict[str, set[str]],
) -> Dict[str, Dict[str, object]]:
    stages: Dict[str, Dict[str, object]] = {}
    seen_types: set[str] = set()
    for row in rows:
        stage_id = row["stage_id"]
        if stage_id in stages:
            errors.append(diagnostic("MIGRATION_STAGE_KEY_DUPLICATE", stage_id))
            continue
        stage_type = row["stage_type"]
        if stage_type in seen_types or stage_type not in STAGE_TYPES:
            errors.append(diagnostic("MIGRATION_STAGE_TYPE_INVALID", stage_id))
        seen_types.add(stage_type)
        try:
            stage_order = int(row["stage_order"])
            max_hops = int(row["max_redirect_hops"])
            rollback_rto = int(row["rollback_rto_minutes"])
        except ValueError:
            errors.append(diagnostic("MIGRATION_STAGE_VALUE_INVALID", stage_id))
            stage_order, max_hops, rollback_rto = 0, 0, 0
        start = parse_timestamp(row["window_start"], stage_id + "/window_start", errors)
        end = parse_timestamp(row["window_end"], stage_id + "/window_end", errors)
        evaluated = parse_timestamp(
            row["evaluated_at"], stage_id + "/evaluated_at", errors
        )
        activated = parse_timestamp(
            row["activated_at"],
            stage_id + "/activated_at",
            errors,
            allow_not_applicable=True,
        )
        if (
            start is not None
            and end is not None
            and evaluated is not None
            and not (start <= evaluated <= end)
        ):
            errors.append(diagnostic("MIGRATION_STAGE_TIME_INVALID", stage_id))
        if (
            activated is not None
            and start is not None
            and end is not None
            and not (start <= activated <= end)
        ):
            errors.append(diagnostic("MIGRATION_STAGE_TIME_INVALID", stage_id))
        expected_order = STAGE_TYPES.index(stage_type) + 1 if stage_type in STAGE_TYPES else 0
        if stage_order != expected_order:
            errors.append(diagnostic("MIGRATION_STAGE_ORDER_INVALID", stage_id))
        expected_cutoff = {
            "PRECHECK": "FULL",
            "CANARY": "CANARY",
            "RAMP": "RAMP",
            "FULL": "FULL",
            "POSTCHECK": "FULL",
            "ROLLBACK": "RAMP",
        }.get(stage_type)
        expected_scenario = (
            "S-ROLLBACK" if stage_type == "ROLLBACK" else "S-MAIN"
        )
        if (
            STAGE_IDS.get(stage_type) != stage_id
            or row["scope_cutoff"] != expected_cutoff
            or row["scenario_id"] != expected_scenario
        ):
            errors.append(diagnostic("MIGRATION_STAGE_IDENTITY_INVALID", stage_id))
        if row["migration_id"] != "MIG-001":
            errors.append(diagnostic("MIGRATION_STAGE_MIGRATION_INVALID", stage_id))
        if row["move_strategy"] != "SECTIONED_LARGE_SITE":
            errors.append(diagnostic("MIGRATION_STAGE_STRATEGY_INVALID", stage_id))
        if row["contract_version"] != CONTRACT_VERSION:
            errors.append(diagnostic("MIGRATION_STAGE_CONTRACT_INVALID", stage_id))
        if max_hops != 1 or row["max_redirect_hops_authority"] != "LOCAL_POLICY":
            errors.append(diagnostic("MIGRATION_STAGE_REDIRECT_POLICY_INVALID", stage_id))
            holds[stage_id].add("POLICY")
        if (
            row["redirect_retention"] != "MIN_1_YEAR"
            or row["old_domain_control"] != "MIN_1_YEAR"
        ):
            errors.append(diagnostic("MIGRATION_STAGE_RETENTION_POLICY_INVALID", stage_id))
            holds[stage_id].add("POLICY")
        if (
            row["change_of_address_applicability"] != "ELIGIBLE"
            or row["change_of_address_effect_window"] != "180d"
            or row["change_of_address_state"] != NOT_AVAILABLE
        ):
            errors.append(
                diagnostic("MIGRATION_STAGE_CHANGE_OF_ADDRESS_INVALID", stage_id)
            )
            holds[stage_id].add("POLICY")
        if row["threshold_basis"] != "LOCAL_POLICY_NOT_GOOGLE_SLA":
            errors.append(diagnostic("MIGRATION_STAGE_THRESHOLD_BASIS_INVALID", stage_id))
        if row["rollback_mode"] != "APP_RELEASE_ONLY_FORWARD_URLS":
            errors.append(
                diagnostic("MIGRATION_ROLLBACK_READINESS_MISSING", stage_id)
            )
            holds[stage_id].add("ROLLBACK")
        if row["max_verified_5xx_rate"] != "0.000000":
            errors.append(diagnostic("MIGRATION_STAGE_THRESHOLD_INVALID", stage_id))
        if row["min_endpoint_revisit_coverage"] != "1.000000":
            errors.append(diagnostic("MIGRATION_STAGE_THRESHOLD_INVALID", stage_id))
        if row["max_revisit_completion_hours"] != "72":
            errors.append(diagnostic("MIGRATION_STAGE_THRESHOLD_INVALID", stage_id))
        if stage_type == "PRECHECK" and activated is not None:
            errors.append(diagnostic("MIGRATION_STAGE_TIME_INVALID", stage_id))
        if (
            evaluated is not None
            and evaluated > datetime.now(evaluated.tzinfo)
        ) or (
            end is not None and end > datetime.now(end.tzinfo)
        ):
            errors.append(diagnostic("MIGRATION_STAGE_FUTURE_EVIDENCE", stage_id))
            holds[stage_id].add("TIME")
        if stage_type == "ROLLBACK":
            triggered = parse_timestamp(
                row["rollback_triggered_at"],
                stage_id + "/rollback_triggered_at",
                errors,
            )
            completed = parse_timestamp(
                row["rollback_completed_at"],
                stage_id + "/rollback_completed_at",
                errors,
            )
            if (
                triggered is not None
                and completed is not None
                and (
                    completed < triggered
                    or (
                        start is not None
                        and triggered < start
                    )
                    or (
                        activated is not None
                        and triggered < activated
                    )
                    or (
                        evaluated is not None
                        and completed > evaluated
                    )
                    or triggered > datetime.now(triggered.tzinfo)
                    or completed > datetime.now(completed.tzinfo)
                    or Decimal(
                        str((completed - triggered).total_seconds() / 60)
                    )
                    > Decimal(rollback_rto)
                )
            ):
                errors.append(
                    diagnostic("MIGRATION_ROLLBACK_RTO_EXCEEDED", stage_id)
                )
                holds[stage_id].add("ROLLBACK")
            if row["rollback_source_stage"] != "RAMP":
                errors.append(
                    diagnostic("MIGRATION_ROLLBACK_SOURCE_INVALID", stage_id)
                )
        else:
            for field in (
                "rollback_source_stage",
                "rollback_triggered_at",
                "rollback_completed_at",
            ):
                if row[field] != NOT_APPLICABLE:
                    errors.append(diagnostic("MIGRATION_STAGE_VALUE_INVALID", stage_id))
        stages[stage_id] = {
            **row,
            "stage_order_int": stage_order,
            "window_start_dt": start,
            "window_end_dt": end,
            "activated_at_dt": activated,
            "evaluated_at_dt": evaluated,
            "max_hops_int": max_hops,
        }
    if set(seen_types) != set(STAGE_TYPES):
        for stage_type in sorted(set(STAGE_TYPES) - seen_types):
            errors.append(diagnostic("MIGRATION_STAGE_MISSING", stage_type))
    return stages


def validate_maps(
    rows: Sequence[Dict[str, str]],
    stages: Mapping[str, Dict[str, object]],
    errors: List[str],
    holds: Dict[str, set[str]],
) -> Tuple[Dict[str, Dict[str, str]], Dict[str, str]]:
    inventory: Dict[str, Dict[str, str]] = {}
    maps: Dict[str, Dict[str, str]] = {}
    old_urls: Dict[str, str] = {}
    target_to_maps: Dict[str, List[Dict[str, str]]] = defaultdict(list)
    target_id_to_url: Dict[str, str] = {}
    precheck = stages.get(STAGE_IDS["PRECHECK"], {})
    precheck_eval = precheck.get("evaluated_at_dt")
    for row in rows:
        inventory_id = row["inventory_id"]
        if inventory_id in inventory:
            errors.append(diagnostic("MIGRATION_MAP_INVENTORY_DUPLICATE", inventory_id))
            continue
        inventory[inventory_id] = row
        if row["migration_id"] != "MIG-001" or not valid_test_url(row["old_url"]):
            errors.append(diagnostic("MIGRATION_MAP_VALUE_INVALID", inventory_id))
        if urlsplit(row["old_url"]).hostname != "www.old.test":
            errors.append(diagnostic("MIGRATION_MAP_HOST_INVALID", inventory_id))
        if row["old_url"] in old_urls:
            errors.append(
                diagnostic("MIGRATION_MAP_DUPLICATE_OLD_URL", row["old_url"])
            )
        old_urls[row["old_url"]] = inventory_id
        registered = parse_timestamp(
            row["registered_at"],
            inventory_id + "/registered_at",
            errors,
            code="MIGRATION_MAP_TIME_INVALID",
        )
        if (
            registered is not None
            and isinstance(precheck_eval, datetime)
            and registered >= precheck_eval
        ):
            errors.append(diagnostic("MIGRATION_MAP_COHORT_DRIFT", inventory_id))
        if row["mapping_state"] == "APPROVED":
            map_id = row["map_id"]
            if map_id in maps:
                errors.append(diagnostic("MIGRATION_MAP_KEY_DUPLICATE", map_id))
                continue
            maps[map_id] = row
            action = row["mapping_action"]
            remove_valid = (
                action == "REMOVE"
                and row["target_id"] == NOT_APPLICABLE
                and row["new_url"] == NOT_APPLICABLE
                and row["consolidation_group_id"] == NOT_APPLICABLE
                and row["equivalence_status"] == NOT_APPLICABLE
                and row["equivalence_evidence_ref"] == NOT_APPLICABLE
                and row["equivalence_evidence_sha256"] == NOT_APPLICABLE
                and row["exclusion_reason"] == "no_equivalent_successor"
            )
            destination_valid = (
                action in {"MOVE", "CONSOLIDATE"}
                and row["target_id"] != NOT_APPLICABLE
                and valid_test_url(row["new_url"])
                and urlsplit(row["new_url"]).hostname == "www.new.test"
                and row["new_url"] != row["old_url"]
            )
            if (
                map_id == NOT_APPLICABLE
                or row["activation_stage"] not in COHORT_RANK
                or not (remove_valid or destination_valid)
            ):
                errors.append(diagnostic("MIGRATION_MAP_VALUE_INVALID", inventory_id))
            approved = parse_timestamp(
                row["approved_at"],
                inventory_id + "/approved_at",
                errors,
                code="MIGRATION_MAP_TIME_INVALID",
            )
            if (
                registered is not None
                and approved is not None
                and approved < registered
            ):
                errors.append(
                    diagnostic("MIGRATION_MAP_TIME_INVALID", inventory_id)
                )
            if (
                approved is not None
                and isinstance(precheck_eval, datetime)
                and approved > precheck_eval
            ):
                errors.append(
                    diagnostic("MIGRATION_MAP_COHORT_DRIFT", map_id)
                )
            activation_stage = stages.get(
                STAGE_IDS.get(row["activation_stage"], ""), {}
            )
            activated = activation_stage.get("activated_at_dt")
            if (
                approved is not None
                and isinstance(activated, datetime)
                and approved >= activated
            ):
                errors.append(diagnostic("MIGRATION_MAP_COHORT_DRIFT", map_id))
            if action != "REMOVE":
                target_to_maps[row["new_url"]].append(row)
                prior_target_url = target_id_to_url.get(row["target_id"])
                if (
                    prior_target_url is not None
                    and prior_target_url != row["new_url"]
                ):
                    errors.append(
                        diagnostic(
                            "MIGRATION_MAP_TARGET_ID_COLLISION",
                            row["target_id"],
                        )
                    )
                    holds[STAGE_IDS["PRECHECK"]].add("MAP")
                target_id_to_url[row["target_id"]] = row["new_url"]
            if not row["owner"].strip() or not row["map_version"].strip():
                errors.append(
                    diagnostic("MIGRATION_MAP_VALUE_INVALID", inventory_id)
                )
            if action == "MOVE" and any(
                row[field] != NOT_APPLICABLE
                for field in (
                    "consolidation_group_id",
                    "exclusion_reason",
                    "equivalence_status",
                    "equivalence_evidence_ref",
                    "equivalence_evidence_sha256",
                )
            ):
                errors.append(
                    diagnostic("MIGRATION_MAP_ACTION_INVALID", map_id)
                )
            if (
                action == "CONSOLIDATE"
                and row["exclusion_reason"] != NOT_APPLICABLE
            ):
                errors.append(
                    diagnostic("MIGRATION_MAP_ACTION_INVALID", map_id)
                )
        elif row["mapping_state"] == "EXCLUDED":
            if any(
                row[field] != NOT_APPLICABLE
                for field in (
                    "map_id",
                    "target_id",
                    "new_url",
                    "consolidation_group_id",
                    "approved_at",
                    "equivalence_status",
                    "equivalence_evidence_ref",
                    "equivalence_evidence_sha256",
                )
            ) or (
                row["mapping_action"] != "EXCLUDE"
                or row["activation_stage"] != "EXCLUDED"
                or row["exclusion_reason"] == NOT_APPLICABLE
                or not row["owner"].strip()
                or not row["map_version"].strip()
            ):
                errors.append(diagnostic("MIGRATION_MAP_VALUE_INVALID", inventory_id))
        else:
            errors.append(diagnostic("MIGRATION_MAP_UNRESOLVED", inventory_id))
    for inventory_id in sorted(INVENTORY_IDS - set(inventory)):
        errors.append(diagnostic("MIGRATION_MAP_UNRESOLVED", inventory_id))
    if len(inventory) != 10:
        errors.append(diagnostic("MIGRATION_MAP_INVENTORY_COUNT_INVALID", str(len(inventory))))
    if set(maps) != APPROVED_MAP_IDS:
        for map_id in sorted(APPROVED_MAP_IDS - set(maps)):
            errors.append(diagnostic("MIGRATION_MAP_UNRESOLVED", map_id))
    if len(maps) != 8:
        errors.append(diagnostic("MIGRATION_MAP_APPROVED_COUNT_INVALID", str(len(maps))))
    remove_count = sum(
        row["mapping_action"] == "REMOVE" for row in maps.values()
    )
    expected_target_count = 7 - remove_count
    if len(target_to_maps) != expected_target_count:
        errors.append(
            diagnostic("MIGRATION_MAP_TARGET_COUNT_INVALID", str(len(target_to_maps)))
        )
    for target_url, grouped in target_to_maps.items():
        if len(grouped) == 1:
            if grouped[0]["mapping_action"] != "MOVE":
                errors.append(diagnostic("MIGRATION_MAP_ACTION_INVALID", grouped[0]["map_id"]))
            continue
        groups = {row["consolidation_group_id"] for row in grouped}
        target_ids = {row["target_id"] for row in grouped}
        activation_stages = {row["activation_stage"] for row in grouped}
        if (
            len(grouped) != 2
            or {row["mapping_action"] for row in grouped} != {"CONSOLIDATE"}
            or len(groups) != 1
            or len(target_ids) != 1
            or len(activation_stages) != 1
            or NOT_APPLICABLE in groups
        ):
            errors.append(diagnostic("MIGRATION_MAP_TARGET_COLLISION", target_url))
            for stage_id in stages:
                holds[stage_id].add("MAP")
            continue
        for row in grouped:
            if (
                row["equivalence_status"] != "APPROVED"
                or row["equivalence_evidence_ref"] == NOT_APPLICABLE
                or not valid_sha256(row["equivalence_evidence_sha256"])
                or row["equivalence_evidence_sha256"]
                != sha256_text(row["equivalence_evidence_ref"])
            ):
                errors.append(
                    diagnostic(
                        "MIGRATION_MAP_CONSOLIDATION_EVIDENCE_MISSING",
                        row["map_id"],
                    )
                )
                holds[STAGE_IDS["PRECHECK"]].add("MAP")
    return maps, {row["target_id"]: row["new_url"] for row in maps.values()}


def active_maps(
    stage: Mapping[str, object], maps: Mapping[str, Dict[str, str]]
) -> Dict[str, Dict[str, str]]:
    stage_type = str(stage["stage_type"])
    if stage_type == "PRECHECK":
        return {}
    cutoff = str(stage["scope_cutoff"])
    cutoff_rank = COHORT_RANK.get(cutoff, 0)
    return {
        map_id: row
        for map_id, row in maps.items()
        if COHORT_RANK.get(row["activation_stage"], 99) <= cutoff_rank
    }


def expected_http_endpoints(
    stage: Mapping[str, object], maps: Mapping[str, Dict[str, str]]
) -> Tuple[Dict[str, Tuple[str, str]], Dict[str, str]]:
    if stage["stage_type"] == "PRECHECK":
        sources = {
            row["old_url"]: ("OLD_BASELINE", map_id)
            for map_id, row in maps.items()
        }
        targets: Dict[str, str] = {}
        for row in maps.values():
            if row["mapping_action"] != "REMOVE":
                targets.setdefault(row["new_url"], row["target_id"])
        return sources, targets
    active = active_maps(stage, maps)
    sources = {
        row["old_url"]: (
            "OLD_REMOVE" if row["mapping_action"] == "REMOVE" else "OLD_REDIRECT",
            map_id,
        )
        for map_id, row in active.items()
    }
    targets = {}
    for row in active.values():
        if row["mapping_action"] != "REMOVE":
            targets.setdefault(row["new_url"], row["target_id"])
    return sources, targets


def validate_http(
    rows: Sequence[Dict[str, str]],
    stages: Mapping[str, Dict[str, object]],
    maps: Mapping[str, Dict[str, str]],
    errors: List[str],
    holds: Dict[str, set[str]],
    critical: Dict[str, set[str]],
) -> Dict[str, Tuple[int, int]]:
    by_stage: Dict[str, List[Dict[str, str]]] = defaultdict(list)
    seen_ids: set[str] = set()
    for row in rows:
        observation_id = row["observation_id"]
        if observation_id in seen_ids:
            errors.append(diagnostic("MIGRATION_HTTP_KEY_DUPLICATE", observation_id))
            continue
        seen_ids.add(observation_id)
        stage_id = row["stage_id"]
        stage = stages.get(stage_id)
        if stage is None or row["scenario_id"] != stage["scenario_id"]:
            errors.append(diagnostic("MIGRATION_HTTP_STAGE_INVALID", observation_id))
            continue
        by_stage[stage_id].append(row)
        fetched = parse_timestamp(
            row["fetched_at"],
            observation_id + "/fetched_at",
            errors,
            code="MIGRATION_STAGE_FUTURE_EVIDENCE",
        )
        start = stage.get("window_start_dt")
        evaluated = stage.get("evaluated_at_dt")
        activated = stage.get("activated_at_dt")
        if (
            fetched is not None
            and isinstance(start, datetime)
            and isinstance(evaluated, datetime)
            and not (start <= fetched <= evaluated)
        ):
            errors.append(
                diagnostic("MIGRATION_STAGE_FUTURE_EVIDENCE", observation_id)
            )
            holds[stage_id].add("HTTP")
        if fetched is not None and fetched > datetime.now(fetched.tzinfo):
            errors.append(
                diagnostic("MIGRATION_STAGE_FUTURE_EVIDENCE", observation_id)
            )
            holds[stage_id].add("HTTP")
        if (
            fetched is not None
            and isinstance(activated, datetime)
            and fetched < activated
        ):
            errors.append(diagnostic("MIGRATION_HTTP_PROBE_BEFORE_ACTIVATION", observation_id))
            holds[stage_id].add("HTTP")
        if (
            row["collection_status"] != "OBSERVED"
            or not valid_sha256(row["evidence_sha256"])
            or row["evidence_sha256"] != sha256_text(row["evidence_ref"])
        ):
            errors.append(diagnostic("MIGRATION_HTTP_EVIDENCE_INVALID", observation_id))
            holds[stage_id].add("HTTP")
        if row["deployment_version"] != stage["target_release"]:
            errors.append(diagnostic("MIGRATION_HTTP_RELEASE_INVALID", observation_id))
        try:
            hop_index = int(row["hop_index"])
        except ValueError:
            hop_index = -1
        if hop_index < 0:
            errors.append(
                diagnostic("MIGRATION_HTTP_HOP_SEQUENCE_INVALID", observation_id)
            )
            holds[stage_id].add("HTTP")

    stats: Dict[str, Tuple[int, int]] = {}
    all_old = {row["old_url"] for row in maps.values()}
    all_new = {
        row["new_url"]
        for row in maps.values()
        if row["mapping_action"] != "REMOVE"
    }
    for stage_id, stage in stages.items():
        stage_rows = by_stage.get(stage_id, [])
        sources, targets = expected_http_endpoints(stage, maps)
        expected_urls = set(sources) | set(targets)
        passing: set[str] = set()
        probes: Dict[str, List[Dict[str, str]]] = defaultdict(list)
        for row in stage_rows:
            probes[row["probe_id"]].append(row)

        ordered_probes: Dict[str, List[Dict[str, str]]] = {}
        roots: Dict[str, List[str]] = defaultdict(list)
        for probe_id, probe_rows in probes.items():
            try:
                ordered = sorted(probe_rows, key=lambda row: int(row["hop_index"]))
                indexes = [int(row["hop_index"]) for row in ordered]
            except ValueError:
                ordered = list(probe_rows)
                indexes = []
            ordered_probes[probe_id] = ordered
            if indexes != list(range(len(ordered))):
                errors.append(
                    diagnostic(
                        "MIGRATION_HTTP_HOP_SEQUENCE_INVALID",
                        stage_id + "/" + probe_id,
                    )
                )
                holds[stage_id].add("HTTP")
            if ordered:
                roots[ordered[0]["response_url"]].append(probe_id)
            seen_urls: set[str] = set()
            redirect_hops = 0
            for index, row in enumerate(ordered):
                response_url = row["response_url"]
                if response_url in seen_urls:
                    errors.append(
                        diagnostic(
                            "MIGRATION_HTTP_REDIRECT_LOOP",
                            stage_id + "/" + probe_id,
                        )
                    )
                    critical[stage_id].add("HTTP_LOOP")
                seen_urls.add(response_url)
                status = row["http_status"]
                if (
                    0 < index < len(ordered) - 1
                    and (
                        row["subject_kind"] != "INTERMEDIATE"
                        or row["entry_kind"] != "REDIRECT_HOP"
                        or row["subject_id"] != NOT_APPLICABLE
                    )
                ):
                    errors.append(
                        diagnostic(
                            "MIGRATION_HTTP_SUBJECT_INVALID",
                            row["observation_id"],
                        )
                    )
                    critical[stage_id].add("HTTP_SUBJECT")
                if status in {"301", "308", "302", "303", "307"}:
                    redirect_hops += 1
                    if status not in {"301", "308"}:
                        errors.append(
                            diagnostic(
                                "MIGRATION_HTTP_REDIRECT_TEMPORARY",
                                row["observation_id"],
                            )
                        )
                        critical[stage_id].add("HTTP_TEMPORARY")
                    if (
                        index + 1 >= len(ordered)
                        or row["location_url"]
                        != ordered[index + 1]["response_url"]
                    ):
                        errors.append(
                            diagnostic(
                                "MIGRATION_HTTP_HOP_SEQUENCE_INVALID",
                                stage_id + "/" + probe_id,
                            )
                        )
                        critical[stage_id].add("HTTP_SEQUENCE")
                    if row["location_url"] in seen_urls:
                        errors.append(
                            diagnostic(
                                "MIGRATION_HTTP_REDIRECT_LOOP",
                                stage_id + "/" + probe_id,
                            )
                        )
                        critical[stage_id].add("HTTP_LOOP")
                elif index + 1 < len(ordered):
                    errors.append(
                        diagnostic(
                            "MIGRATION_HTTP_HOP_SEQUENCE_INVALID",
                            stage_id + "/" + probe_id,
                        )
                    )
                    critical[stage_id].add("HTTP_SEQUENCE")
            if redirect_hops > int(stage["max_hops_int"]):
                errors.append(
                    diagnostic(
                        "MIGRATION_HTTP_REDIRECT_CHAIN_EXCEEDED",
                        stage_id + "/" + probe_id,
                    )
                )
                critical[stage_id].add("HTTP_CHAIN")

        allowed_roots = set(sources)
        if stage["stage_type"] == "PRECHECK":
            allowed_roots |= set(targets)
        for root_url in sorted(set(roots) - allowed_roots):
            errors.append(
                diagnostic(
                    "MIGRATION_STAGE_FUTURE_EVIDENCE",
                    stage_id + "/" + root_url,
                )
            )
            holds[stage_id].add("HTTP_PHASE")

        for url in sorted(expected_urls):
            if url not in {
                row["response_url"] for row in stage_rows
            }:
                errors.append(
                    diagnostic("MIGRATION_HTTP_PROBE_MISSING", stage_id + "/" + url)
                )
                holds[stage_id].add("HTTP")

        for source_url, (kind, map_id) in sources.items():
            source_probes = roots.get(source_url, [])
            if len(source_probes) != 1:
                if source_probes:
                    errors.append(
                        diagnostic(
                            "MIGRATION_HTTP_PROBE_DUPLICATE",
                            stage_id + "/" + source_url,
                        )
                    )
                holds[stage_id].add("HTTP")
                continue
            trace = ordered_probes[source_probes[0]]
            row = trace[0]
            if (
                row["subject_kind"] != "MAP"
                or row["entry_kind"] != kind
                or row["subject_id"] != map_id
            ):
                errors.append(diagnostic("MIGRATION_HTTP_SUBJECT_INVALID", row["observation_id"]))
                holds[stage_id].add("HTTP")
            if kind == "OLD_BASELINE":
                if (
                    len(trace) == 1
                    and
                    row["http_status"] == "200"
                    and row["location_url"] == NOT_APPLICABLE
                    and row["index_state"] == "INDEXABLE"
                    and row["declared_canonical"] == source_url
                ):
                    passing.add(source_url)
                else:
                    errors.append(diagnostic("MIGRATION_HTTP_BASELINE_INVALID", map_id))
                    holds[stage_id].add("HTTP")
                continue
            if kind == "OLD_REMOVE":
                if (
                    len(trace) == 1
                    and
                    row["entry_kind"] == "OLD_REMOVE"
                    and row["http_status"] in {"404", "410"}
                    and row["location_url"] == NOT_APPLICABLE
                    and row["index_state"] == NOT_APPLICABLE
                    and row["declared_canonical"] == NOT_APPLICABLE
                ):
                    passing.add(source_url)
                else:
                    errors.append(
                        diagnostic("MIGRATION_HTTP_REMOVE_STATUS_INVALID", map_id)
                    )
                    critical[stage_id].add("HTTP_REMOVE")
                continue
            terminal = trace[-1]
            if (
                terminal["subject_kind"] != "TARGET"
                or terminal["subject_id"] != maps[map_id]["target_id"]
                or terminal["entry_kind"] != "NEW_DIRECT"
            ):
                errors.append(
                    diagnostic(
                        "MIGRATION_HTTP_SUBJECT_INVALID",
                        terminal["observation_id"],
                    )
                )
                critical[stage_id].add("HTTP_SUBJECT")
            redirect_hops = sum(
                item["http_status"] in {"301", "308", "302", "303", "307"}
                for item in trace
            )
            if terminal["response_url"] != maps[map_id]["new_url"]:
                errors.append(
                    diagnostic("MIGRATION_HTTP_FINAL_TARGET_MISMATCH", stage_id + "/" + map_id)
                )
                critical[stage_id].add("HTTP_TARGET")
            if terminal["http_status"] != "200":
                errors.append(
                    diagnostic("MIGRATION_HTTP_TERMINAL_STATUS_INVALID", terminal["observation_id"])
                )
                critical[stage_id].add("HTTP_STATUS")
            elif terminal["location_url"] != NOT_APPLICABLE:
                errors.append(
                    diagnostic(
                        "MIGRATION_HTTP_TERMINAL_LOCATION_INVALID",
                        terminal["observation_id"],
                    )
                )
                critical[stage_id].add("HTTP_TERMINAL")
            elif (
                terminal["index_state"] != "INDEXABLE"
                or terminal["declared_canonical"] != terminal["response_url"]
            ):
                code = (
                    "MIGRATION_HTTP_INDEXABILITY_INVALID"
                    if terminal["index_state"] != "INDEXABLE"
                    else "MIGRATION_HTTP_CANONICAL_MISMATCH"
                )
                errors.append(diagnostic(code, terminal["observation_id"]))
                critical[stage_id].add("HTTP_SIGNAL")
            elif (
                redirect_hops == 1
                and terminal["response_url"] == maps[map_id]["new_url"]
            ):
                passing.add(source_url)
                passing.add(terminal["response_url"])

        for target_url, target_id in targets.items():
            target_rows = [
                row
                for row in stage_rows
                if row["response_url"] == target_url
            ]
            expected_candidate_count = 1
            if stage["stage_type"] != "PRECHECK":
                expected_candidate_count = sum(
                    map_row["new_url"] == target_url
                    for map_row in active_maps(stage, maps).values()
                    if map_row["mapping_action"] != "REMOVE"
                )
            if len(target_rows) != expected_candidate_count:
                errors.append(
                    diagnostic(
                        "MIGRATION_HTTP_PROBE_DUPLICATE",
                        stage_id + "/" + target_url,
                    )
                )
                holds[stage_id].add("HTTP")
            if not target_rows:
                continue
            valid_candidates = [
                row
                for row in target_rows
                if row["subject_kind"] == "TARGET"
                and row["subject_id"] == target_id
                and
                row["http_status"] == "200"
                and row["index_state"] == "INDEXABLE"
                and row["declared_canonical"] == target_url
                and row["location_url"] == NOT_APPLICABLE
                and row["entry_kind"]
                == (
                    "NEW_CANDIDATE"
                    if stage["stage_type"] == "PRECHECK"
                    else "NEW_DIRECT"
                )
            ]
            if len(valid_candidates) != expected_candidate_count:
                errors.append(
                    diagnostic(
                        "MIGRATION_HTTP_TERMINAL_STATUS_INVALID",
                        stage_id + "/" + target_id,
                    )
                )
                critical[stage_id].add("HTTP_STATUS")
            elif len(target_rows) == expected_candidate_count:
                passing.add(target_url)
        if stage["stage_type"] == "ROLLBACK":
            for row in stage_rows:
                if (
                    row["response_url"] in all_new
                    and row["location_url"] in all_old
                    and row["http_status"] in {"301", "308", "302", "307"}
                ):
                    errors.append(
                        diagnostic("MIGRATION_ROLLBACK_REVERSE_REDIRECT", row["observation_id"])
                    )
                    holds[stage_id].add("ROLLBACK")
        stats[stage_id] = (len(passing & expected_urls), len(expected_urls))
    return stats


def validate_links(
    rows: Sequence[Dict[str, str]],
    stages: Mapping[str, Dict[str, object]],
    maps: Mapping[str, Dict[str, str]],
    errors: List[str],
    holds: Dict[str, set[str]],
    critical: Dict[str, set[str]],
) -> Dict[str, Tuple[int, int]]:
    by_stage: Dict[str, List[Dict[str, str]]] = defaultdict(list)
    seen_edges: set[str] = set()
    for row in rows:
        if row["record_type"] not in {"SCAN", "EDGE"}:
            errors.append(
                diagnostic(
                    "MIGRATION_LINK_RECORD_TYPE_INVALID",
                    row["scan_id"],
                )
            )
            if row["stage_id"]:
                holds[row["stage_id"]].add("LINK")
        stage_id = row["stage_id"]
        stage = stages.get(stage_id)
        if stage is None or row["scenario_id"] != stage["scenario_id"]:
            errors.append(diagnostic("MIGRATION_LINK_STAGE_INVALID", row["scan_id"]))
            continue
        by_stage[stage_id].append(row)
        if row["record_type"] == "EDGE":
            if row["edge_id"] in seen_edges:
                errors.append(diagnostic("MIGRATION_LINK_EDGE_DUPLICATE", row["edge_id"]))
            seen_edges.add(row["edge_id"])
        observed = parse_timestamp(
            row["observed_at"],
            row["scan_id"] + "/observed_at",
            errors,
            code="MIGRATION_STAGE_FUTURE_EVIDENCE",
        )
        evaluated = stage.get("evaluated_at_dt")
        start = stage.get("window_start_dt")
        activated = stage.get("activated_at_dt")
        lower_bound = activated if isinstance(activated, datetime) else start
        if (
            observed is not None
            and isinstance(evaluated, datetime)
            and (
                observed > evaluated
                or (
                    isinstance(lower_bound, datetime)
                    and observed < lower_bound
                )
            )
        ):
            errors.append(diagnostic("MIGRATION_STAGE_FUTURE_EVIDENCE", row["scan_id"]))
            holds[stage_id].add("LINK")
        registered = parse_timestamp(
            row["registered_at"],
            row["scan_id"] + "/registered_at",
            errors,
            code="MIGRATION_LINK_TIME_INVALID",
        )
        if (
            observed is not None
            and registered is not None
            and registered > observed
        ):
            errors.append(
                diagnostic("MIGRATION_LINK_TIME_INVALID", row["scan_id"])
            )
            holds[stage_id].add("LINK")
        if row["deployment_version"] != stage["target_release"]:
            errors.append(diagnostic("MIGRATION_LINK_RELEASE_INVALID", row["scan_id"]))
        if row["collection_status"] != "OBSERVED":
            errors.append(
                diagnostic(
                    "MIGRATION_LINK_SCAN_MISSING",
                    row["edge_id"]
                    if row["record_type"] == "EDGE"
                    else row["scan_id"],
                )
            )
            holds[stage_id].add("LINK")

    stats: Dict[str, Tuple[int, int]] = {}
    for stage_id, stage in stages.items():
        grouped = by_stage.get(stage_id, [])
        scans = [row for row in grouped if row["record_type"] == "SCAN"]
        edges = [row for row in grouped if row["record_type"] == "EDGE"]
        if len(scans) != 1 or scans[0]["collection_status"] != "OBSERVED":
            errors.append(diagnostic("MIGRATION_LINK_SCAN_MISSING", stage_id))
            holds[stage_id].add("LINK")
        else:
            if any(
                edge["scan_id"] != scans[0]["scan_id"] for edge in edges
            ):
                errors.append(
                    diagnostic("MIGRATION_LINK_SCAN_FK_INVALID", stage_id)
                )
                holds[stage_id].add("LINK")
            expected_digest = row_set_sha256(
                edges,
                "edge_id",
                ("source_id", "source_url", "dom_locator", "target_map_id", "observed_href"),
            )
            if scans[0]["edge_set_sha256"] != expected_digest:
                errors.append(diagnostic("MIGRATION_LINK_EDGE_SET_HASH_MISMATCH", stage_id))
                holds[stage_id].add("LINK")
        edge_by_map = {row["target_map_id"]: row for row in edges}
        source_counts: Dict[str, int] = defaultdict(int)
        natural_keys: set[Tuple[str, str]] = set()
        for edge in edges:
            source_counts[edge["source_id"]] += 1
            natural_key = (edge["source_id"], edge["dom_locator"])
            if natural_key in natural_keys:
                errors.append(
                    diagnostic(
                        "MIGRATION_LINK_NATURAL_KEY_DUPLICATE",
                        "{}/{}".format(*natural_key),
                    )
                )
                holds[stage_id].add("LINK")
            natural_keys.add(natural_key)
            expected_source_url = (
                "https://www.new.test/navigation/source-{}"
            ).format(edge["source_id"].removeprefix("LP"))
            if edge["source_url"] != expected_source_url:
                errors.append(
                    diagnostic(
                        "MIGRATION_LINK_SOURCE_IDENTITY_INVALID",
                        edge["edge_id"],
                    )
                )
                holds[stage_id].add("LINK")
        if source_counts != {"LP1": 2, "LP2": 2, "LP3": 2, "LP4": 2}:
            errors.append(
                diagnostic("MIGRATION_LINK_SOURCE_COVERAGE_INVALID", stage_id)
            )
            holds[stage_id].add("LINK")
        active = active_maps(stage, maps)
        passing = 0
        for map_id, map_row in maps.items():
            edge = edge_by_map.get(map_id)
            if edge is None:
                errors.append(diagnostic("MIGRATION_LINK_SCAN_MISSING", stage_id + "/" + map_id))
                holds[stage_id].add("LINK")
                continue
            expected_href = map_row["old_url"]
            if map_id in active:
                expected_href = (
                    NOT_APPLICABLE
                    if map_row["mapping_action"] == "REMOVE"
                    else map_row["new_url"]
                )
            if edge["observed_href"] != expected_href:
                code = (
                    "MIGRATION_LINK_OLD_TARGET_REMAINS"
                    if map_id in active and edge["observed_href"] == map_row["old_url"]
                    else "MIGRATION_LINK_TARGET_MISMATCH"
                )
                errors.append(diagnostic(code, stage_id + "/" + map_id))
                critical[stage_id].add("LINK")
            elif edge["planned_action"] != map_row["mapping_action"]:
                errors.append(diagnostic("MIGRATION_LINK_ACTION_INVALID", edge["edge_id"]))
                holds[stage_id].add("LINK")
            else:
                passing += 1
        if set(edge_by_map) - set(maps):
            errors.append(diagnostic("MIGRATION_LINK_EDGE_UNEXPECTED", stage_id))
            holds[stage_id].add("LINK")
        stats[stage_id] = (passing, len(maps))
    return stats


def validate_sitemaps(
    rows: Sequence[Dict[str, str]],
    stages: Mapping[str, Dict[str, object]],
    maps: Mapping[str, Dict[str, str]],
    errors: List[str],
    holds: Dict[str, set[str]],
) -> Dict[str, Tuple[int, int]]:
    by_stage: Dict[str, List[Dict[str, str]]] = defaultdict(list)
    seen_entries: set[str] = set()
    for row in rows:
        if row["record_type"] not in {"MANIFEST", "ENTRY"}:
            errors.append(
                diagnostic(
                    "MIGRATION_SITEMAP_RECORD_TYPE_INVALID",
                    row["sitemap_id"],
                )
            )
            if row["stage_id"]:
                holds[row["stage_id"]].add("SITEMAP")
        stage_id = row["stage_id"]
        stage = stages.get(stage_id)
        if stage is None or row["scenario_id"] != stage["scenario_id"]:
            errors.append(diagnostic("MIGRATION_SITEMAP_STAGE_INVALID", row["sitemap_id"]))
            continue
        by_stage[stage_id].append(row)
        if row["record_type"] == "ENTRY":
            if row["entry_id"] in seen_entries:
                errors.append(diagnostic("MIGRATION_SITEMAP_ENTRY_DUPLICATE", row["entry_id"]))
            seen_entries.add(row["entry_id"])
        retrieved = parse_timestamp(
            row["retrieved_at"],
            row["sitemap_id"] + "/retrieved_at",
            errors,
            code="MIGRATION_STAGE_FUTURE_EVIDENCE",
        )
        evaluated = stage.get("evaluated_at_dt")
        start = stage.get("window_start_dt")
        activated = stage.get("activated_at_dt")
        lower_bound = activated if isinstance(activated, datetime) else start
        if (
            retrieved is not None
            and isinstance(evaluated, datetime)
            and (
                retrieved > evaluated
                or (
                    isinstance(lower_bound, datetime)
                    and retrieved < lower_bound
                )
            )
        ):
            errors.append(diagnostic("MIGRATION_STAGE_FUTURE_EVIDENCE", row["sitemap_id"]))
            holds[stage_id].add("SITEMAP")

    stats: Dict[str, Tuple[int, int]] = {}
    for stage_id, stage in stages.items():
        grouped = by_stage.get(stage_id, [])
        manifests = [row for row in grouped if row["record_type"] == "MANIFEST"]
        entries = [row for row in grouped if row["record_type"] == "ENTRY"]
        manifest_by_role = {row["sitemap_role"]: row for row in manifests}
        if (
            len(manifests) != 2
            or set(manifest_by_role)
            != {"CANONICAL_CURRENT", "OLD_MIGRATION_MONITOR"}
        ):
            errors.append(diagnostic("MIGRATION_SITEMAP_MANIFEST_MISSING", stage_id))
            holds[stage_id].add("SITEMAP")
        manifest_ids = {row["sitemap_id"] for row in manifests}
        for entry in entries:
            if entry["sitemap_id"] not in manifest_ids:
                errors.append(
                    diagnostic(
                        "MIGRATION_SITEMAP_ROLE_INVALID", entry["entry_id"]
                    )
                )
                holds[stage_id].add("SITEMAP")
        active = active_maps(stage, maps)
        current_expected = {
            (
                row["new_url"]
                if map_id in active and row["mapping_action"] != "REMOVE"
                else row["old_url"]
            )
            for map_id, row in maps.items()
            if not (
                map_id in active and row["mapping_action"] == "REMOVE"
            )
        }
        old_expected = {
            row["old_url"]
            for row in active.values()
            if row["mapping_action"] != "REMOVE"
        }
        passing = 0
        for role, expected in (
            ("CANONICAL_CURRENT", current_expected),
            ("OLD_MIGRATION_MONITOR", old_expected),
        ):
            manifest = manifest_by_role.get(role)
            if manifest is None:
                continue
            expected_sitemap_url = (
                "https://www.new.test/sitemaps/current-{}.xml"
                if role == "CANONICAL_CURRENT"
                else "https://www.old.test/sitemaps/"
                "migration-monitor-{}.xml"
            ).format(str(stage["stage_type"]).lower())
            if manifest["sitemap_url"] != expected_sitemap_url:
                errors.append(
                    diagnostic(
                        "MIGRATION_SITEMAP_URL_INVALID",
                        stage_id + "/" + role,
                    )
                )
                holds[stage_id].add("SITEMAP")
            if (
                manifest["collection_status"] != "OBSERVED"
                or manifest["http_status"] != "200"
                or manifest["loc"] != NOT_APPLICABLE
            ):
                errors.append(diagnostic("MIGRATION_SITEMAP_ROLE_INVALID", stage_id + "/" + role))
                holds[stage_id].add("SITEMAP")
            role_entries = [
                row for row in entries if row["sitemap_id"] == manifest["sitemap_id"]
            ]
            observed = {row["loc"] for row in role_entries}
            if len(observed) != len(role_entries):
                errors.append(
                    diagnostic(
                        "MIGRATION_SITEMAP_ENTRY_DUPLICATE",
                        stage_id + "/" + role,
                    )
                )
                holds[stage_id].add("SITEMAP")
            if observed != expected:
                code = (
                    "MIGRATION_SITEMAP_CURRENT_SET_MISMATCH"
                    if role == "CANONICAL_CURRENT"
                    else "MIGRATION_SITEMAP_MONITOR_SET_MISMATCH"
                )
                errors.append(diagnostic(code, stage_id))
                holds[stage_id].add("SITEMAP")
            else:
                if role == "CANONICAL_CURRENT":
                    passing = len(observed)
            if manifest["artifact_sha256"] != value_set_sha256(list(observed)):
                errors.append(diagnostic("MIGRATION_SITEMAP_ARTIFACT_HASH_MISMATCH", stage_id + "/" + role))
                holds[stage_id].add("SITEMAP")
            for entry in role_entries:
                if (
                    entry["sitemap_role"] != role
                    or entry["collection_status"] != "OBSERVED"
                    or not valid_test_url(entry["loc"])
                    or entry["artifact_ref"] != manifest["artifact_ref"]
                    or entry["artifact_sha256"]
                    != manifest["artifact_sha256"]
                    or entry["sitemap_url"] != manifest["sitemap_url"]
                ):
                    errors.append(diagnostic("MIGRATION_SITEMAP_ROLE_INVALID", entry["entry_id"]))
                    holds[stage_id].add("SITEMAP")
        stats[stage_id] = (passing, len(current_expected))
    return stats


def crawl_endpoint(row: Mapping[str, str]) -> str:
    query = "" if row["query"] == NOT_APPLICABLE else "?" + row["query"]
    return "https://{}{}{}".format(row["hostname"], row["path"], query)


def raw_googlebot_verified(
    row: Mapping[str, str], registry: Mapping[str, str]
) -> bool:
    try:
        source_ip = ipaddress.ip_address(row["source_ip"])
    except ValueError:
        return False
    reverse_expected = "crawl-{}.googlebot.com".format(
        row["source_ip"].replace(".", "-")
    )
    return (
        all(
            row[field] == registry[field]
            for field in (
                "crawler_name",
                "ua_token",
                "reverse_dns_suffix",
                "ip_range_id",
                "robots_behavior",
            )
        )
        and
        row["crawler_name"] == "Googlebot"
        and row["ua_token"] == "Googlebot"
        and "Googlebot" in row["user_agent"]
        and row["reverse_dns_suffix"] == ".googlebot.com"
        and row["reverse_dns"] == reverse_expected
        and row["reverse_dns"].endswith(row["reverse_dns_suffix"])
        and row["forward_dns_ip"] == row["source_ip"]
        and source_ip in GOOGLEBOT_TEST_RANGE
        and row["ip_range_id"] == "FIXTURE_GOOGLEBOT_V4_66_249_66_0_24"
        and row["ip_range_match"] == "true"
        and row["robots_behavior"] == "FOLLOWED"
        and row["crawler_category"] == "SEARCH"
    )


def validate_crawl(
    rows: Sequence[Dict[str, str]],
    stages: Mapping[str, Dict[str, object]],
    maps: Mapping[str, Dict[str, str]],
    errors: List[str],
    holds: Dict[str, set[str]],
) -> Dict[str, object]:
    post_id = STAGE_IDS["POSTCHECK"]
    post = stages.get(post_id, {})
    relevant = [row for row in rows if row["stage_id"] == post_id]
    registries = [row for row in relevant if row["record_type"] == "REGISTRY"]
    windows = [row for row in relevant if row["record_type"] == "COVERAGE"]
    events = [row for row in relevant if row["record_type"] == "EVENT"]
    for row in rows:
        if row["stage_id"] != post_id or row["record_type"] not in {
            "REGISTRY",
            "COVERAGE",
            "EVENT",
        }:
            errors.append(diagnostic("MIGRATION_CRAWL_STAGE_INVALID", row["window_id"]))
    if len(registries) != 1:
        errors.append(diagnostic("MIGRATION_CRAWL_REGISTRY_MISSING", post_id))
        holds[post_id].add("CRAWL")
        registry: Dict[str, str] = {}
    else:
        registry = registries[0]
        if (
            registry["scenario_id"] != post.get("scenario_id")
            or
            registry["crawler_name"] != "Googlebot"
            or registry["ua_token"] != "Googlebot"
            or registry["reverse_dns_suffix"] != ".googlebot.com"
            or registry["ip_range_id"]
            != "FIXTURE_GOOGLEBOT_V4_66_249_66_0_24"
            or registry["robots_behavior"] != "FOLLOWED"
            or registry["identity_status"] != "REGISTERED"
            or registry["deployment_version"] != post.get("target_release")
            or registry["artifact_ref"] != GOOGLEBOT_VERIFICATION_SOURCE
            or not valid_sha256(registry["artifact_sha256"])
            or registry["artifact_sha256"]
            != sha256_text(registry["artifact_ref"])
        ):
            errors.append(diagnostic("MIGRATION_CRAWL_REGISTRY_INVALID", post_id))
            holds[post_id].add("CRAWL")
    if len(windows) != 1:
        errors.append(diagnostic("MIGRATION_CRAWL_WINDOW_MISSING", post_id))
        holds[post_id].add("CRAWL")
        return {
            "observed": 0,
            "denominator": 15,
            "right_censored": 15,
            "completion_hours": NOT_AVAILABLE,
            "observation_status": "MISSING",
        }
    window = windows[0]
    window_start = parse_timestamp(
        window["window_start"],
        window["window_id"] + "/window_start",
        errors,
        code="MIGRATION_CRAWL_EVENT_TIME_INVALID",
    )
    window_end = parse_timestamp(
        window["window_end"],
        window["window_id"] + "/window_end",
        errors,
        code="MIGRATION_CRAWL_EVENT_TIME_INVALID",
    )
    evaluated = post.get("evaluated_at_dt")
    if (
        window["scenario_id"] != post.get("scenario_id")
        or window["deployment_version"] != post.get("target_release")
        or (
            window_start is not None
            and isinstance(post.get("activated_at_dt"), datetime)
            and window_start < post["activated_at_dt"]
        )
        or (
            window_end is not None
            and isinstance(evaluated, datetime)
            and window_end > evaluated
        )
    ):
        errors.append(diagnostic("MIGRATION_CRAWL_COVERAGE_INCOMPLETE", post_id))
        holds[post_id].add("CRAWL")
    if (
        window["coverage_status"] != "COMPLETE"
        or window["expected_shards"] != "2"
        or window["observed_shards"] != "2"
        or not valid_sha256(window["artifact_sha256"])
        or window["artifact_sha256"] != sha256_text(window["artifact_ref"])
    ):
        errors.append(diagnostic("MIGRATION_CRAWL_COVERAGE_INCOMPLETE", post_id))
        holds[post_id].add("CRAWL")
    log_complete = (
        window["coverage_status"] == "COMPLETE"
        and window["expected_shards"] == "2"
        and window["observed_shards"] == "2"
    )
    active = active_maps(post, maps)
    expected = {row["old_url"] for row in active.values()} | {
        row["new_url"]
        for row in active.values()
        if row["mapping_action"] != "REMOVE"
    }
    expected_status: Dict[str, set[str]] = {}
    for map_row in active.values():
        expected_status[map_row["old_url"]] = (
            {"404", "410"}
            if map_row["mapping_action"] == "REMOVE"
            else {"301", "308"}
        )
        if map_row["mapping_action"] != "REMOVE":
            expected_status[map_row["new_url"]] = {"200"}
    first_visit: Dict[str, datetime] = {}
    activation_by_endpoint: Dict[str, datetime] = {}
    for map_row in active.values():
        activation_stage = stages.get(
            STAGE_IDS.get(map_row["activation_stage"], ""), {}
        )
        endpoint_activation = activation_stage.get("activated_at_dt")
        if not isinstance(endpoint_activation, datetime):
            continue
        activation_by_endpoint[map_row["old_url"]] = endpoint_activation
        if map_row["mapping_action"] != "REMOVE":
            existing = activation_by_endpoint.get(map_row["new_url"])
            if existing is None or endpoint_activation > existing:
                activation_by_endpoint[map_row["new_url"]] = endpoint_activation
    seen_event_ids: set[str] = set()
    for row in events:
        event_id = row["event_id"]
        if event_id in seen_event_ids:
            errors.append(diagnostic("MIGRATION_CRAWL_EVENT_DUPLICATE", event_id))
            continue
        seen_event_ids.add(event_id)
        timestamp = parse_timestamp(
            row["timestamp"],
            event_id + "/timestamp",
            errors,
            code="MIGRATION_CRAWL_EVENT_TIME_INVALID",
        )
        if (
            timestamp is None
            or window_start is None
            or window_end is None
            or not (window_start <= timestamp <= window_end)
            or (
                isinstance(evaluated, datetime)
                and timestamp > evaluated
            )
            or timestamp > datetime.now(timestamp.tzinfo)
        ):
            errors.append(diagnostic("MIGRATION_CRAWL_EVENT_TIME_INVALID", event_id))
            holds[post_id].add("CRAWL")
            continue
        endpoint = crawl_endpoint(row)
        endpoint_activation = activation_by_endpoint.get(endpoint)
        if (
            endpoint_activation is not None
            and timestamp < endpoint_activation
        ):
            errors.append(diagnostic("MIGRATION_CRAWL_EVENT_TIME_INVALID", event_id))
            holds[post_id].add("CRAWL")
            continue
        if (
            not registry
            or not raw_googlebot_verified(row, registry)
            or row["identity_status"] != "VERIFIED"
        ):
            errors.append(diagnostic("MIGRATION_CRAWL_IDENTITY_INVALID", event_id))
            holds[post_id].add("CRAWL")
            continue
        if (
            row["scenario_id"] != post.get("scenario_id")
            or row["deployment_version"] != post.get("target_release")
            or row["window_id"] != window["window_id"]
            or row["window_start"] != window["window_start"]
            or row["window_end"] != window["window_end"]
            or row["coverage_status"] != window["coverage_status"]
            or row["expected_shards"] != window["expected_shards"]
            or row["observed_shards"] != window["observed_shards"]
            or row["artifact_ref"] != window["artifact_ref"]
            or row["artifact_sha256"] != window["artifact_sha256"]
        ):
            errors.append(diagnostic("MIGRATION_CRAWL_EVENT_CONTRACT_INVALID", event_id))
            holds[post_id].add("CRAWL")
            continue
        if endpoint not in expected:
            errors.append(diagnostic("MIGRATION_CRAWL_ENDPOINT_UNEXPECTED", event_id))
            holds[post_id].add("CRAWL")
            continue
        if row["http_status"] not in expected_status[endpoint]:
            errors.append(
                diagnostic("MIGRATION_CRAWL_HTTP_STATUS_INVALID", event_id)
            )
            holds[post_id].add("CRAWL")
            continue
        previous = first_visit.get(endpoint)
        if previous is None or timestamp < previous:
            first_visit[endpoint] = timestamp
    observed = len(first_visit)
    denominator = len(expected)
    right_censored = denominator - observed
    threshold_exceeded = False
    if not log_complete:
        holds[post_id].add("CRAWL_MISSING")
        completion_hours = NOT_AVAILABLE
        observation_status = "MISSING"
    elif right_censored:
        holds[post_id].add("CRAWL_RIGHT_CENSORED")
        completion_hours = "NOT_REACHED"
        observation_status = "RIGHT_CENSORED"
    elif activation_by_endpoint:
        latest_latency = max(
            (
                first_visit[endpoint] - activation_by_endpoint[endpoint]
            ).total_seconds()
            / 3600
            for endpoint in expected
        )
        completion_hours = "{:.6f}".format(
            latest_latency
        )
        observation_status = "PASS"
        try:
            threshold_hours = float(
                str(post["max_revisit_completion_hours"])
            )
        except (KeyError, ValueError):
            threshold_hours = -1.0
        if latest_latency > threshold_hours:
            threshold_exceeded = True
            errors.append(
                diagnostic(
                    "MIGRATION_CRAWL_REVISIT_THRESHOLD_EXCEEDED",
                    "{:.6f}>{:.6f}".format(
                        latest_latency, threshold_hours
                    ),
                )
            )
            holds[post_id].add("CRAWL_LATENCY_THRESHOLD")
    else:
        completion_hours = NOT_AVAILABLE
        observation_status = "MISSING"
    return {
        "observed": observed,
        "denominator": denominator,
        "right_censored": right_censored,
        "completion_hours": completion_hours,
        "observation_status": observation_status,
        "threshold_exceeded": threshold_exceeded,
    }


def make_metric(
    numerator: str,
    denominator: str,
    lower: str,
    upper: str,
    status: str,
    gate: str,
    limitation: str,
) -> Dict[str, str]:
    return {
        "expected_numerator": numerator,
        "expected_denominator": denominator,
        "expected_lower_bound": lower,
        "expected_upper_bound": upper,
        "expected_status": status,
        "expected_gate": gate,
        "decision_eligible": "false",
        "limitation": limitation,
    }


def observed_metric(
    numerator: int, denominator: int, status: str = "PASS", gate: str = "GO"
) -> Dict[str, str]:
    value = rate(numerator, denominator)
    return make_metric(
        str(numerator),
        str(denominator),
        value,
        value,
        status,
        gate,
        "synthetic_fixture_not_production_authority",
    )


def compute_gates(
    stages: Mapping[str, Dict[str, object]],
    holds: Mapping[str, set[str]],
    critical: Mapping[str, set[str]],
    errors: List[str],
) -> Dict[str, str]:
    gates: Dict[str, str] = {}
    for stage_id, stage in sorted(
        stages.items(), key=lambda item: int(item[1]["stage_order_int"])
    ):
        stage_type = str(stage["stage_type"])
        if critical.get(stage_id):
            if stage_type in {"CANARY", "RAMP", "FULL", "POSTCHECK"}:
                gates[stage_id] = "ROLLBACK"
            else:
                gates[stage_id] = "HOLD"
        elif holds.get(stage_id):
            gates[stage_id] = "HOLD"
        else:
            gates[stage_id] = "GO"
    predecessor: Optional[str] = None
    for stage_type in ("PRECHECK", "CANARY", "RAMP", "FULL", "POSTCHECK"):
        stage_id = STAGE_IDS[stage_type]
        if stage_id not in gates:
            continue
        if (
            predecessor is not None
            and gates.get(predecessor) != "GO"
            and gates[stage_id] == "GO"
        ):
            errors.append(
                diagnostic(
                    "MIGRATION_GATE_PREDECESSOR_NOT_GO",
                    predecessor + "->" + stage_id,
                )
            )
            gates[stage_id] = "HOLD"
        predecessor = stage_id
    return gates


def compute_claims(
    stages: Mapping[str, Dict[str, object]],
    maps: Mapping[str, Dict[str, str]],
    http_stats: Mapping[str, Tuple[int, int]],
    link_stats: Mapping[str, Tuple[int, int]],
    sitemap_stats: Mapping[str, Tuple[int, int]],
    crawl_stats: Mapping[str, object],
    gates: Mapping[str, str],
) -> Dict[Tuple[str, str], Dict[str, str]]:
    actual: Dict[Tuple[str, str], Dict[str, str]] = {}
    for stage_id, stage in stages.items():
        http_n, http_d = http_stats.get(stage_id, (0, 0))
        link_n, link_d = link_stats.get(stage_id, (0, 0))
        sitemap_n, sitemap_d = sitemap_stats.get(stage_id, (0, 0))
        actual[(stage_id, "HTTP_ENDPOINT_COVERAGE")] = observed_metric(http_n, http_d)
        actual[(stage_id, "INTERNAL_LINK_RECONCILIATION")] = observed_metric(
            link_n, link_d
        )
        actual[(stage_id, "SITEMAP_CURRENT_RECONCILIATION")] = observed_metric(
            sitemap_n, sitemap_d
        )
        gate = gates.get(stage_id, "HOLD")
        actual[(stage_id, "STAGE_GATE")] = make_metric(
            NOT_APPLICABLE,
            NOT_APPLICABLE,
            NOT_APPLICABLE,
            NOT_APPLICABLE,
            gate,
            gate,
            "worst_severity_rollback_then_hold_then_go",
        )
        if stage["stage_type"] == "PRECHECK":
            actual[(stage_id, "INVENTORY_RESOLUTION")] = observed_metric(10, 10)
            targets = len(
                {
                    row["new_url"]
                    for row in maps.values()
                    if row["mapping_action"] != "REMOVE"
                }
            )
            actual[(stage_id, "TARGET_READINESS")] = observed_metric(
                targets, targets
            )
        if stage["stage_type"] == "ROLLBACK":
            active = active_maps(stage, maps)
            actual[(stage_id, "ROLLBACK_FORWARD_URLS")] = observed_metric(
                len(active), 4
            )
    observed = int(crawl_stats["observed"])
    denominator = int(crawl_stats["denominator"])
    censored = int(crawl_stats["right_censored"])
    if crawl_stats["observation_status"] == "MISSING":
        crawl_metric = make_metric(
            NOT_AVAILABLE,
            str(denominator),
            NOT_AVAILABLE,
            NOT_AVAILABLE,
            "MISSING",
            "HOLD",
            "partial_log_is_missing_not_zero_or_right_censored",
        )
    elif crawl_stats.get("threshold_exceeded"):
        crawl_metric = make_metric(
            str(observed),
            str(denominator),
            rate(observed, denominator),
            rate(observed, denominator),
            "THRESHOLD_EXCEEDED",
            "HOLD",
            "local_revisit_threshold_not_google_sla",
        )
    else:
        crawl_metric = make_metric(
            str(observed),
            str(denominator),
            rate(observed, denominator),
            rate(observed + censored, denominator),
            "RIGHT_CENSORED" if censored else "PASS",
            "HOLD" if censored else "GO",
            "distinct_verified_endpoints_no_fixed_google_sla",
        )
    actual[(STAGE_IDS["POSTCHECK"], "CRAWL_ENDPOINT_REVISIT")] = crawl_metric
    actual[("GLOBAL", "SEARCH_RECOVERY")] = make_metric(
        NOT_AVAILABLE,
        NOT_AVAILABLE,
        NOT_AVAILABLE,
        NOT_AVAILABLE,
        NOT_AVAILABLE,
        "HOLD",
        "crawl_revisit_does_not_prove_index_traffic_or_ranking_recovery",
    )
    actual[("GLOBAL", "PRODUCTION_DECISION")] = make_metric(
        NOT_AVAILABLE,
        NOT_AVAILABLE,
        NOT_AVAILABLE,
        NOT_AVAILABLE,
        "HOLD",
        "HOLD",
        "synthetic_fixture_has_no_live_production_authority",
    )
    return actual


def validate_claims(
    rows: Sequence[Dict[str, str]],
    actual: Mapping[Tuple[str, str], Dict[str, str]],
    errors: List[str],
) -> None:
    observed: Dict[Tuple[str, str], Dict[str, str]] = {}
    claim_ids: set[str] = set()
    for row in rows:
        key = (row["stage_id"], row["metric_id"])
        if row["claim_id"] in claim_ids:
            errors.append(
                diagnostic(
                    "MIGRATION_GATE_CLAIM_DUPLICATE", row["claim_id"]
                )
            )
        claim_ids.add(row["claim_id"])
        if key in observed:
            errors.append(diagnostic("MIGRATION_GATE_CLAIM_DUPLICATE", "/".join(key)))
            continue
        observed[key] = row
        expected_scenario = (
            "S-ROLLBACK"
            if row["stage_id"] == STAGE_IDS["ROLLBACK"]
            else "S-MAIN"
        )
        if row["scenario_id"] != expected_scenario:
            errors.append(
                diagnostic(
                    "MIGRATION_GATE_CLAIM_SCENARIO_INVALID",
                    row["claim_id"],
                )
            )
        if row["decision_eligible"] != "false":
            errors.append(diagnostic("MIGRATION_GATE_PRODUCTION_PROMOTION", row["claim_id"]))
    for key in sorted(set(actual) | set(observed)):
        if key not in actual or key not in observed:
            errors.append(diagnostic("MIGRATION_GATE_CLAIM_SET_MISMATCH", "/".join(key)))
            continue
        expected = actual[key]
        row = observed[key]
        for field, value in expected.items():
            if row[field] != value:
                errors.append(
                    diagnostic(
                        "MIGRATION_GATE_CLAIM_MISMATCH",
                        "{}/{}/{}".format(key[0], key[1], field),
                    )
                )
                if key == (
                    STAGE_IDS["POSTCHECK"],
                    "CRAWL_ENDPOINT_REVISIT",
                ):
                    errors.append(
                        diagnostic(
                            "MIGRATION_CRAWL_CENSORING_CLAIM_INVALID",
                            field,
                        )
                    )
    production = observed.get(("GLOBAL", "PRODUCTION_DECISION"))
    if production is None or (
        production["expected_status"] != "HOLD"
        or production["expected_gate"] != "HOLD"
    ):
        errors.append(diagnostic("MIGRATION_GATE_PRODUCTION_PROMOTION", "GLOBAL"))


def validate_fixture(
    data: Mapping[str, List[Dict[str, str]]], fixture_directory: Path
) -> Tuple[List[str], str]:
    errors: List[str] = []
    holds: Dict[str, set[str]] = defaultdict(set)
    critical: Dict[str, set[str]] = defaultdict(set)
    stages = validate_stages(data["stages"], errors, holds)
    maps, _ = validate_maps(data["url_map"], stages, errors, holds)
    http_stats = validate_http(
        data["http"], stages, maps, errors, holds, critical
    )
    link_stats = validate_links(
        data["links"], stages, maps, errors, holds, critical
    )
    sitemap_stats = validate_sitemaps(
        data["sitemaps"], stages, maps, errors, holds
    )
    crawl_stats = validate_crawl(
        data["crawl"], stages, maps, errors, holds
    )
    gates = compute_gates(stages, holds, critical, errors)
    actual_claims = compute_claims(
        stages,
        maps,
        http_stats,
        link_stats,
        sitemap_stats,
        crawl_stats,
        gates,
    )
    validate_claims(data["claims"], actual_claims, errors)

    report = [
        "schema_version={}".format(SCHEMA_VERSION),
        "fixture_contract=last_known_good",
        "evidence_mode=synthetic_fixture",
        "fixture_sha256={}".format(fixture_sha256(fixture_directory)),
        "source_contract_checked_at={}".format(SOURCE_CHECKED_AT),
        "inventory_count=10",
        "approved_map_count=8",
        "excluded_inventory_count=2",
        "distinct_target_count=7",
        "approved_consolidation_maps=2",
        "max_redirect_hops=1",
        "max_redirect_hops_authority=LOCAL_POLICY",
        "threshold_basis=LOCAL_POLICY_NOT_GOOGLE_SLA",
        "redirect_retention=MIN_1_YEAR",
        "old_domain_control=MIN_1_YEAR",
        "change_of_address_applicability=ELIGIBLE",
        "change_of_address_effect_window=180d",
        "change_of_address_state=NOT_AVAILABLE",
        "change_of_address_window_scope=TOOL_NOTIFICATION_SEPARATE_FROM_REDIRECT_RETENTION",
        "google_recovery_sla=NOT_AVAILABLE",
        "googlebot_verification_source={}".format(
            GOOGLEBOT_VERIFICATION_SOURCE
        ),
    ]
    for stage_id, stage in sorted(
        stages.items(), key=lambda item: int(item[1]["stage_order_int"])
    ):
        active = active_maps(stage, maps)
        targets = {
            row["new_url"]
            for row in active.values()
            if row["mapping_action"] != "REMOVE"
        }
        http_n, http_d = http_stats.get(stage_id, (0, 0))
        link_n, link_d = link_stats.get(stage_id, (0, 0))
        sitemap_n, sitemap_d = sitemap_stats.get(stage_id, (0, 0))
        extra = ""
        if stage["stage_type"] == "POSTCHECK":
            extra = (
                "|crawl_revisited={}/{}|right_censored={}"
                "|revisit_completion_hours={}"
            ).format(
                crawl_stats["observed"],
                crawl_stats["denominator"],
                crawl_stats["right_censored"],
                crawl_stats["completion_hours"],
            )
        if stage["stage_type"] == "ROLLBACK":
            extra += "|rollback_scope=APP_RELEASE_ONLY_FORWARD_URLS|reverse_redirect=PROHIBITED"
        report.append(
            "stage={}|type={}|active_maps={}|active_targets={}"
            "|http={}/{}|links={}/{}|sitemap={}/{}{}|gate={}".format(
                stage_id,
                stage["stage_type"],
                len(active),
                len(targets),
                http_n,
                http_d,
                link_n,
                link_d,
                sitemap_n,
                sitemap_d,
                extra,
                gates.get(stage_id, "HOLD"),
            )
        )
    report.extend(
        (
            "crawl_identity_contract=UA_RDNS_FDNS_IP_RANGE_REVALIDATED",
            "crawl_endpoint_denominator=OLD_MAPS_PLUS_UNIQUE_NEW_TARGETS",
            "crawl_duplicate_requests_increase_coverage=false",
            "right_censoring_retained=true",
            "claims_as_computation_input=PROHIBITED",
            "index_recovery=NOT_AVAILABLE",
            "traffic_recovery=NOT_AVAILABLE",
            "ranking_recovery=NOT_AVAILABLE",
            "production_decision=HOLD",
        )
    )
    return sorted(set(errors)), "\n".join(report) + "\n"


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
            diagnostics.append(diagnostic("BROKEN_EXPECTED_FAILURE_MISSING", fixture_name))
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
        rollback_snapshot = exact_fixture_snapshot(FIXTURE_ROOT / "rollback")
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

    def mutated() -> Dict[str, List[Dict[str, str]]]:
        return copy.deepcopy(data)

    tests: List[Tuple[Dict[str, List[Dict[str, str]]], str]] = []
    case = mutated()
    case["url_map"][1]["old_url"] = case["url_map"][0]["old_url"]
    tests.append((case, "MIGRATION_MAP_DUPLICATE_OLD_URL"))

    case = mutated()
    case["url_map"][5]["new_url"] = case["url_map"][4]["new_url"]
    tests.append((case, "MIGRATION_MAP_TARGET_COLLISION"))

    case = mutated()
    next(
        row for row in case["url_map"] if row["map_id"] == "M06"
    )["target_id"] = "T05"
    tests.append((case, "MIGRATION_MAP_TARGET_ID_COLLISION"))

    case = mutated()
    case["url_map"][6]["equivalence_evidence_sha256"] = NOT_APPLICABLE
    tests.append((case, "MIGRATION_MAP_CONSOLIDATION_EVIDENCE_MISSING"))

    case = mutated()
    case["stages"][1]["max_redirect_hops"] = "2"
    tests.append((case, "MIGRATION_STAGE_REDIRECT_POLICY_INVALID"))

    case = mutated()
    duplicate_target = copy.deepcopy(
        next(
            row
            for row in case["http"]
            if row["stage_id"] == STAGE_IDS["PRECHECK"]
            and row["subject_kind"] == "TARGET"
        )
    )
    duplicate_target.update(
        {
            "observation_id": "H-DUPLICATE-TARGET",
            "probe_id": "P-DUPLICATE-TARGET",
            "http_status": "500",
            "index_state": "NOINDEX",
            "declared_canonical": maps_old(data["url_map"], "M01"),
        }
    )
    case["http"].append(duplicate_target)
    tests.append((case, "MIGRATION_HTTP_PROBE_DUPLICATE"))

    case = mutated()
    future_trace = [
        copy.deepcopy(row)
        for row in case["http"]
        if row["stage_id"] == STAGE_IDS["FULL"]
        and row["probe_id"] == "TRACE-FULL-M05"
    ]
    for index, row in enumerate(future_trace):
        row["observation_id"] = "H-PHASE-LEAK-{}".format(index)
        row["scenario_id"] = "S-MAIN"
        row["stage_id"] = STAGE_IDS["CANARY"]
        row["probe_id"] = "TRACE-CANARY-M05-LEAK"
        row["fetched_at"] = "2026-07-20T11:30:00+08:00"
    case["http"].extend(future_trace)
    tests.append((case, "MIGRATION_STAGE_FUTURE_EVIDENCE"))

    case = mutated()
    next(
        row
        for row in case["http"]
        if row["stage_id"] == STAGE_IDS["CANARY"]
        and row["subject_id"] == "M01"
    )["http_status"] = "302"
    tests.append((case, "MIGRATION_HTTP_REDIRECT_TEMPORARY"))

    case = mutated()
    wrong_source = next(
        row
        for row in case["http"]
        if row["stage_id"] == STAGE_IDS["CANARY"]
        and row["subject_id"] == "M01"
    )
    wrong_probe = wrong_source["probe_id"]
    wrong_target = maps_target(data["url_map"], "M02")
    wrong_source["location_url"] = wrong_target
    wrong_terminal = next(
        row
        for row in case["http"]
        if row["stage_id"] == STAGE_IDS["CANARY"]
        and row["probe_id"] == wrong_probe
        and row["hop_index"] == "1"
    )
    wrong_terminal["response_url"] = wrong_target
    wrong_terminal["subject_id"] = "M02"
    wrong_terminal["declared_canonical"] = wrong_target
    tests.append((case, "MIGRATION_HTTP_FINAL_TARGET_MISMATCH"))

    case = mutated()
    next(
        row
        for row in case["http"]
        if row["stage_id"] == STAGE_IDS["FULL"]
        and row["subject_kind"] == "TARGET"
    )["http_status"] = "500"
    tests.append((case, "MIGRATION_HTTP_TERMINAL_STATUS_INVALID"))

    case = mutated()
    target = next(
        row
        for row in case["http"]
        if row["stage_id"] == STAGE_IDS["RAMP"]
        and row["subject_kind"] == "TARGET"
    )
    target["declared_canonical"] = maps_old(data["url_map"], "M01")
    tests.append((case, "MIGRATION_HTTP_CANONICAL_MISMATCH"))

    case = mutated()
    next(
        row
        for row in case["http"]
        if row["stage_id"] == STAGE_IDS["FULL"]
        and row["subject_kind"] == "TARGET"
    )["index_state"] = "NOINDEX"
    tests.append((case, "MIGRATION_HTTP_INDEXABILITY_INVALID"))

    case = mutated()
    next(
        row
        for row in case["http"]
        if row["stage_id"] == STAGE_IDS["CANARY"]
        and row["subject_kind"] == "TARGET"
    )["location_url"] = "https://www.new.test/unexpected-location"
    tests.append((case, "MIGRATION_HTTP_TERMINAL_LOCATION_INVALID"))

    case = mutated()
    next(
        row
        for row in case["http"]
        if row["stage_id"] == STAGE_IDS["PRECHECK"]
        and row["subject_kind"] == "TARGET"
    )["entry_kind"] = "WRONG"
    tests.append((case, "MIGRATION_HTTP_TERMINAL_STATUS_INVALID"))

    case = mutated()
    next(
        row
        for row in case["http"]
        if row["stage_id"] == STAGE_IDS["CANARY"]
        and row["entry_kind"] == "OLD_REDIRECT"
    )["subject_kind"] = "TARGET"
    tests.append((case, "MIGRATION_HTTP_SUBJECT_INVALID"))

    case = mutated()
    chain_source = next(
        row
        for row in case["http"]
        if row["stage_id"] == STAGE_IDS["CANARY"]
        and row["subject_id"] == "M01"
    )
    chain_terminal = next(
        row
        for row in case["http"]
        if row["stage_id"] == STAGE_IDS["CANARY"]
        and row["probe_id"] == chain_source["probe_id"]
        and row["hop_index"] == "1"
    )
    chain_terminal["hop_index"] = "2"
    chain_source["location_url"] = "https://www.new.test/intermediate-hop"
    intermediate = copy.deepcopy(chain_terminal)
    intermediate.update(
        {
            "observation_id": "H-CHAIN-MUTATION",
            "subject_kind": "INTERMEDIATE",
            "subject_id": NOT_APPLICABLE,
            "entry_kind": "REDIRECT_HOP",
            "hop_index": "1",
            "response_url": "https://www.new.test/intermediate-hop",
            "http_status": "301",
            "location_url": chain_terminal["response_url"],
            "index_state": NOT_APPLICABLE,
            "declared_canonical": NOT_APPLICABLE,
        }
    )
    case["http"].append(intermediate)
    tests.append((case, "MIGRATION_HTTP_REDIRECT_CHAIN_EXCEEDED"))

    case = mutated()
    loop_source = next(
        row
        for row in case["http"]
        if row["stage_id"] == STAGE_IDS["CANARY"]
        and row["subject_id"] == "M01"
    )
    loop_terminal = next(
        row
        for row in case["http"]
        if row["stage_id"] == STAGE_IDS["CANARY"]
        and row["probe_id"] == loop_source["probe_id"]
        and row["hop_index"] == "1"
    )
    loop_terminal["http_status"] = "301"
    loop_terminal["location_url"] = loop_source["response_url"]
    loop_terminal["index_state"] = NOT_APPLICABLE
    loop_terminal["declared_canonical"] = NOT_APPLICABLE
    tests.append((case, "MIGRATION_HTTP_REDIRECT_LOOP"))

    case = mutated()
    edge = next(
        row
        for row in case["links"]
        if row["record_type"] == "EDGE"
        and row["stage_id"] == STAGE_IDS["CANARY"]
        and row["target_map_id"] == "M01"
    )
    edge["observed_href"] = maps_old(data["url_map"], "M01")
    tests.append((case, "MIGRATION_LINK_OLD_TARGET_REMAINS"))

    case = mutated()
    next(
        row
        for row in case["links"]
        if row["record_type"] == "SCAN"
        and row["stage_id"] == STAGE_IDS["FULL"]
    )["edge_set_sha256"] = "0" * 64
    tests.append((case, "MIGRATION_LINK_EDGE_SET_HASH_MISMATCH"))

    case = mutated()
    source_edge = next(
        row
        for row in case["links"]
        if row["record_type"] == "EDGE"
        and row["stage_id"] == STAGE_IDS["CANARY"]
    )
    source_edge["source_url"] = "https://attacker.test/navigation/source-1"
    source_edges = [
        row
        for row in case["links"]
        if row["record_type"] == "EDGE"
        and row["stage_id"] == STAGE_IDS["CANARY"]
    ]
    next(
        row
        for row in case["links"]
        if row["record_type"] == "SCAN"
        and row["stage_id"] == STAGE_IDS["CANARY"]
    )["edge_set_sha256"] = row_set_sha256(
        source_edges,
        "edge_id",
        (
            "source_id",
            "source_url",
            "dom_locator",
            "target_map_id",
            "observed_href",
        ),
    )
    tests.append((case, "MIGRATION_LINK_SOURCE_IDENTITY_INVALID"))

    case = mutated()
    canary_edges = [
        row
        for row in case["links"]
        if row["record_type"] == "EDGE"
        and row["stage_id"] == STAGE_IDS["CANARY"]
    ]
    canary_edges[4]["dom_locator"] = canary_edges[0]["dom_locator"]
    next(
        row
        for row in case["links"]
        if row["record_type"] == "SCAN"
        and row["stage_id"] == STAGE_IDS["CANARY"]
    )["edge_set_sha256"] = row_set_sha256(
        canary_edges,
        "edge_id",
        (
            "source_id",
            "source_url",
            "dom_locator",
            "target_map_id",
            "observed_href",
        ),
    )
    tests.append((case, "MIGRATION_LINK_NATURAL_KEY_DUPLICATE"))

    case = mutated()
    scan = next(
        row
        for row in case["links"]
        if row["record_type"] == "SCAN"
        and row["stage_id"] == STAGE_IDS["CANARY"]
    )
    scan["scan_id"] = "LS-WRONG-STAGE"
    tests.append((case, "MIGRATION_LINK_SCAN_FK_INVALID"))

    case = mutated()
    junk_link = copy.deepcopy(case["links"][0])
    junk_link["record_type"] = "JUNK"
    junk_link["scan_id"] = "LS-JUNK"
    case["links"].append(junk_link)
    tests.append((case, "MIGRATION_LINK_RECORD_TYPE_INVALID"))

    case = mutated()
    next(
        row
        for row in case["links"]
        if row["stage_id"] == STAGE_IDS["FULL"]
    )["observed_at"] = "2026-07-20T09:00:00+08:00"
    tests.append((case, "MIGRATION_STAGE_FUTURE_EVIDENCE"))

    case = mutated()
    entry = next(
        row
        for row in case["sitemaps"]
        if row["record_type"] == "ENTRY"
        and row["stage_id"] == STAGE_IDS["FULL"]
        and row["sitemap_role"] == "CANONICAL_CURRENT"
    )
    entry["loc"] = maps_old(data["url_map"], "M01")
    tests.append((case, "MIGRATION_SITEMAP_CURRENT_SET_MISMATCH"))

    case = mutated()
    next(
        row
        for row in case["sitemaps"]
        if row["record_type"] == "MANIFEST"
        and row["stage_id"] == STAGE_IDS["CANARY"]
    )["sitemap_url"] = "https://attacker.test/sitemap.xml"
    tests.append((case, "MIGRATION_SITEMAP_URL_INVALID"))

    case = mutated()
    junk_sitemap = copy.deepcopy(case["sitemaps"][0])
    junk_sitemap["record_type"] = "JUNK"
    junk_sitemap["sitemap_id"] = "SM-JUNK"
    case["sitemaps"].append(junk_sitemap)
    tests.append((case, "MIGRATION_SITEMAP_RECORD_TYPE_INVALID"))

    case = mutated()
    next(
        row
        for row in case["sitemaps"]
        if row["stage_id"] == STAGE_IDS["FULL"]
    )["retrieved_at"] = "2026-07-20T09:00:00+08:00"
    tests.append((case, "MIGRATION_STAGE_FUTURE_EVIDENCE"))

    case = mutated()
    event = next(row for row in case["crawl"] if row["record_type"] == "EVENT")
    event["forward_dns_ip"] = "203.0.113.9"
    tests.append((case, "MIGRATION_CRAWL_IDENTITY_INVALID"))

    case = mutated()
    event = next(row for row in case["crawl"] if row["record_type"] == "EVENT")
    event["timestamp"] = "2026-07-21T00:00:00+08:00"
    tests.append((case, "MIGRATION_CRAWL_EVENT_TIME_INVALID"))

    case = mutated()
    coverage = next(
        row for row in case["crawl"] if row["record_type"] == "COVERAGE"
    )
    coverage["coverage_status"] = "PARTIAL"
    coverage["observed_shards"] = "1"
    tests.append((case, "MIGRATION_CRAWL_COVERAGE_INCOMPLETE"))

    case = mutated()
    event = next(row for row in case["crawl"] if row["record_type"] == "EVENT")
    event["deployment_version"] = "release-stale"
    tests.append((case, "MIGRATION_CRAWL_EVENT_CONTRACT_INVALID"))

    case = mutated()
    event = next(row for row in case["crawl"] if row["record_type"] == "EVENT")
    event["window_id"] = "CW-UNREGISTERED"
    tests.append((case, "MIGRATION_CRAWL_EVENT_CONTRACT_INVALID"))

    case = mutated()
    alpha_event = next(
        row
        for row in case["crawl"]
        if row["record_type"] == "EVENT"
        and crawl_endpoint(row) == "https://www.old.test/alpha"
    )
    alpha_event["timestamp"] = "2026-07-23T13:00:00+08:00"
    zeta_event = copy.deepcopy(alpha_event)
    zeta_event.update(
        {
            "event_id": "CE-ZETA-RECOVERY",
            "timestamp": "2026-07-23T10:30:00+08:00",
            "hostname": "www.old.test",
            "path": "/zeta",
            "query": NOT_APPLICABLE,
            "http_status": "301",
        }
    )
    case["crawl"].append(zeta_event)
    tests.append((case, "MIGRATION_CRAWL_REVISIT_THRESHOLD_EXCEEDED"))

    case = mutated()
    case["stages"][4]["window_end"] = "2099-01-01T01:00:00+08:00"
    case["stages"][4]["evaluated_at"] = "2099-01-01T00:00:00+08:00"
    tests.append((case, "MIGRATION_STAGE_FUTURE_EVIDENCE"))

    case = mutated()
    rollback_stage = next(
        row
        for row in case["stages"]
        if row["stage_id"] == STAGE_IDS["ROLLBACK"]
    )
    rollback_stage["rollback_triggered_at"] = "2099-01-01T00:00:00+08:00"
    rollback_stage["rollback_completed_at"] = "2099-01-01T00:30:00+08:00"
    tests.append((case, "MIGRATION_ROLLBACK_RTO_EXCEEDED"))

    case = mutated()
    reverse = next(
        row
        for row in case["http"]
        if row["stage_id"] == STAGE_IDS["ROLLBACK"]
        and row["subject_kind"] == "TARGET"
    )
    reverse["http_status"] = "301"
    reverse["location_url"] = maps_old(data["url_map"], "M01")
    reverse["index_state"] = NOT_APPLICABLE
    reverse["declared_canonical"] = NOT_APPLICABLE
    tests.append((case, "MIGRATION_ROLLBACK_REVERSE_REDIRECT"))

    case = mutated()
    next(
        row
        for row in case["claims"]
        if row["stage_id"] == "GLOBAL"
        and row["metric_id"] == "PRODUCTION_DECISION"
    )["expected_gate"] = "GO"
    tests.append((case, "MIGRATION_GATE_PRODUCTION_PROMOTION"))

    case = mutated()
    case["claims"][1]["claim_id"] = case["claims"][0]["claim_id"]
    tests.append((case, "MIGRATION_GATE_CLAIM_DUPLICATE"))

    case = mutated()
    case["claims"][0]["scenario_id"] = "S-WRONG"
    tests.append((case, "MIGRATION_GATE_CLAIM_SCENARIO_INVALID"))

    case = mutated()
    excluded = next(
        row
        for row in case["url_map"]
        if row["mapping_state"] == "EXCLUDED"
    )
    excluded["exclusion_reason"] = NOT_APPLICABLE
    excluded["activation_stage"] = "CANARY"
    excluded["owner"] = ""
    excluded["map_version"] = ""
    tests.append((case, "MIGRATION_MAP_VALUE_INVALID"))

    case = mutated()
    approved = next(
        row
        for row in case["url_map"]
        if row["mapping_state"] == "APPROVED"
    )
    approved["approved_at"] = "2026-07-18T00:00:00+08:00"
    tests.append((case, "MIGRATION_MAP_TIME_INVALID"))

    case = mutated()
    next(
        row for row in case["url_map"] if row["map_id"] == "M02"
    )["approved_at"] = "2026-07-20T10:00:00+08:00"
    tests.append((case, "MIGRATION_MAP_COHORT_DRIFT"))

    case = mutated()
    moved = next(
        row
        for row in case["url_map"]
        if row["mapping_action"] == "MOVE"
    )
    moved["consolidation_group_id"] = "CG-BOGUS"
    moved["equivalence_status"] = "APPROVED"
    moved["equivalence_evidence_ref"] = "synthetic://bogus"
    moved["equivalence_evidence_sha256"] = sha256_text(
        moved["equivalence_evidence_ref"]
    )
    moved["exclusion_reason"] = "bogus"
    tests.append((case, "MIGRATION_MAP_ACTION_INVALID"))

    for case, expected_code in tests:
        case_errors, _ = validate_fixture(case, FIXTURE_ROOT / "fixed")
        if expected_code not in diagnostic_codes(case_errors):
            return False

    remove_case = mutated()
    remove_map = next(
        row for row in remove_case["url_map"] if row["map_id"] == "M06"
    )
    remove_map.update(
        {
            "target_id": NOT_APPLICABLE,
            "new_url": NOT_APPLICABLE,
            "mapping_action": "REMOVE",
            "consolidation_group_id": NOT_APPLICABLE,
            "exclusion_reason": "no_equivalent_successor",
            "equivalence_status": NOT_APPLICABLE,
            "equivalence_evidence_ref": NOT_APPLICABLE,
            "equivalence_evidence_sha256": NOT_APPLICABLE,
        }
    )
    for stage_id in (STAGE_IDS["FULL"], STAGE_IDS["POSTCHECK"]):
        source = next(
            row
            for row in remove_case["http"]
            if row["stage_id"] == stage_id and row["subject_id"] == "M06"
        )
        source.update(
            {
                "entry_kind": "OLD_REMOVE",
                "http_status": "410",
                "location_url": NOT_APPLICABLE,
                "index_state": NOT_APPLICABLE,
                "declared_canonical": NOT_APPLICABLE,
            }
        )
        remove_case["http"] = [
            row
            for row in remove_case["http"]
            if not (
                row["stage_id"] == stage_id
                and row["probe_id"] == source["probe_id"]
                and row["hop_index"] == "1"
            )
        ]
    remove_errors, _ = validate_fixture(
        remove_case, FIXTURE_ROOT / "fixed"
    )
    remove_codes = diagnostic_codes(remove_errors)
    if (
        "MIGRATION_MAP_VALUE_INVALID" in remove_codes
        or "MIGRATION_HTTP_REMOVE_STATUS_INVALID" in remove_codes
    ):
        return False

    bad_remove = mutated()
    bad_remove_map = next(
        row for row in bad_remove["url_map"] if row["map_id"] == "M06"
    )
    bad_remove_map.update(
        {
            "target_id": NOT_APPLICABLE,
            "new_url": NOT_APPLICABLE,
            "mapping_action": "REMOVE",
            "consolidation_group_id": NOT_APPLICABLE,
            "exclusion_reason": "no_equivalent_successor",
            "equivalence_status": NOT_APPLICABLE,
            "equivalence_evidence_ref": NOT_APPLICABLE,
            "equivalence_evidence_sha256": NOT_APPLICABLE,
        }
    )
    bad_remove_errors, _ = validate_fixture(
        bad_remove, FIXTURE_ROOT / "fixed"
    )
    bad_remove_codes = diagnostic_codes(bad_remove_errors)
    if not {
        "MIGRATION_HTTP_REMOVE_STATUS_INVALID",
        "MIGRATION_LINK_TARGET_MISMATCH",
        "MIGRATION_SITEMAP_CURRENT_SET_MISMATCH",
        "MIGRATION_CRAWL_ENDPOINT_UNEXPECTED",
    }.issubset(bad_remove_codes):
        return False

    duplicate_crawl = mutated()
    event = copy.deepcopy(
        next(row for row in duplicate_crawl["crawl"] if row["record_type"] == "EVENT")
    )
    event["event_id"] = "CE-DUPLICATE-REQUEST"
    event["timestamp"] = "2026-07-23T11:59:00+08:00"
    duplicate_crawl["crawl"].append(event)
    duplicate_errors, duplicate_report = validate_fixture(
        duplicate_crawl, FIXTURE_ROOT / "fixed"
    )
    if duplicate_errors or "crawl_revisited=14/15" not in duplicate_report:
        return False

    baseline_payloads = {
        filename: read_bytes(FIXTURE_ROOT / "fixed" / filename)
        for filename in FIXTURE_FILES
    }
    baseline_hash = framed_digest(
        [(name, baseline_payloads[name]) for name in sorted(FIXTURE_FILES)]
    )
    for filename in FIXTURE_FILES:
        changed = dict(baseline_payloads)
        changed[filename] += b" "
        changed_hash = framed_digest(
            [(name, changed[name]) for name in sorted(FIXTURE_FILES)]
        )
        if changed_hash == baseline_hash:
            return False

    with tempfile.TemporaryDirectory(prefix="site-migration-fixture-") as temporary:
        copied = Path(temporary) / "fixed"
        shutil.copytree(FIXTURE_ROOT / "fixed", copied)
        nested = copied / "nested"
        nested.mkdir()
        (nested / "extra.txt").write_text("unexpected", encoding="utf-8")
        copied_data, copied_errors = load_fixture(copied)
        if (
            copied_data is not None
            or "DATA_FILE_SET_MISMATCH" not in diagnostic_codes(copied_errors)
            or exact_fixture_snapshot(copied) is not None
        ):
            return False
    return True


def maps_target(rows: Sequence[Mapping[str, str]], map_id: str) -> str:
    return next(row["new_url"] for row in rows if row["map_id"] == map_id)


def maps_old(rows: Sequence[Mapping[str, str]], map_id: str) -> str:
    return next(row["old_url"] for row in rows if row["map_id"] == map_id)


def parse_bundle_text(
    text: str, subject: str
) -> Tuple[Optional[Dict[str, Dict[str, str]]], List[str]]:
    errors: List[str] = []
    lines = text.splitlines()
    if not lines or lines[0] != "# Site Migration Evidence Bundle":
        errors.append(diagnostic("EVIDENCE_BUNDLE_H1_INVALID", subject))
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
                        "{}:{}".format(subject, line_number),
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
                    "{}:{}".format(subject, line_number),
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
            errors.append(diagnostic("EVIDENCE_BUNDLE_SECTION_MISSING", section))
            continue
        actual_fields = set(parsed[section])
        expected_fields = set(fields)
        for field in sorted(expected_fields - actual_fields):
            errors.append(
                diagnostic("EVIDENCE_BUNDLE_FIELD_MISSING", section + "/" + field)
            )
        for field in sorted(actual_fields - expected_fields):
            errors.append(
                diagnostic("EVIDENCE_BUNDLE_FIELD_INVALID", section + "/" + field)
            )
    return parsed, sorted(set(errors))


def parse_bundle(
    path: Path,
) -> Tuple[Optional[Dict[str, Dict[str, str]]], List[str]]:
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return None, [diagnostic("EVIDENCE_BUNDLE_FILE_MISSING", str(path))]
    return parse_bundle_text(text, path.name)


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
                    diagnostic("EVIDENCE_BUNDLE_PLACEHOLDER", section + "/" + field)
                )
    if errors:
        return sorted(set(errors))
    identity = parsed["Decision identity"]
    if identity["Schema version"] != "1":
        errors.append(diagnostic("EVIDENCE_BUNDLE_SCHEMA_INVALID", "Schema version"))
    if identity["Fixture SHA-256"] != fixture_sha256(FIXTURE_ROOT / "fixed"):
        errors.append(diagnostic("EVIDENCE_BUNDLE_ARTIFACT_HASH_MISMATCH", "fixed"))
    if identity["Contract version"] != CONTRACT_VERSION:
        errors.append(diagnostic("EVIDENCE_BUNDLE_SCHEMA_INVALID", "Contract version"))
    if identity["Source checked at"] != SOURCE_CHECKED_AT:
        errors.append(diagnostic("EVIDENCE_BUNDLE_SOURCE_DATE_INVALID", "Source checked at"))

    expected_status = {
        "Frozen URL inventory": "PASS",
        "HTTP cutover": "PASS",
        "Internal links": "PASS",
        "Sitemaps": "PASS",
        "Crawler revisit": "HOLD",
        "Search recovery": NOT_AVAILABLE,
        "Rollback": "PASS",
    }
    for section, status in expected_status.items():
        value = parsed[section]["Evidence"]
        match = PROVENANCE_RE.fullmatch(value)
        if match is None:
            errors.append(diagnostic("EVIDENCE_BUNDLE_PROVENANCE_INVALID", section))
            continue
        fields = match.groupdict()
        if fields["status"] != status:
            errors.append(diagnostic("EVIDENCE_BUNDLE_STATUS_INVALID", section))
        if not fields["owner"].strip() or not fields["reason"].strip():
            errors.append(
                diagnostic("EVIDENCE_BUNDLE_PROVENANCE_INVALID", section)
            )
        if status == NOT_AVAILABLE:
            if (
                fields["source"] != "none"
                or fields["evidence"] != NOT_AVAILABLE
                or fields["sha256"] != NOT_AVAILABLE
                or fields["at"] != NOT_AVAILABLE
                or fields["exit"] != NOT_AVAILABLE
            ):
                errors.append(diagnostic("EVIDENCE_BUNDLE_PROVENANCE_INVALID", section))
            continue
        if (
            fields["source"] != "automated_fixture"
            or not valid_sha256(fields["sha256"])
            or fields["exit"] != "0"
        ):
            errors.append(diagnostic("EVIDENCE_BUNDLE_PROVENANCE_INVALID", section))
        timestamp_errors: List[str] = []
        timestamp = parse_timestamp(
            fields["at"],
            section + "/at",
            timestamp_errors,
            code="EVIDENCE_BUNDLE_TIMESTAMP_INVALID",
        )
        errors.extend(timestamp_errors)
        if (
            timestamp is not None
            and (
                timestamp.date() < date.fromisoformat(SOURCE_CHECKED_AT)
                or timestamp > datetime.now(timestamp.tzinfo)
            )
        ):
            errors.append(diagnostic("EVIDENCE_BUNDLE_TIMESTAMP_INVALID", section))
        expected_digest, artifact_error = bundle_artifact_digest(
            section, fields["evidence"]
        )
        if artifact_error:
            errors.append(diagnostic(artifact_error, section))
        elif fields["sha256"] != expected_digest:
            errors.append(diagnostic("EVIDENCE_BUNDLE_ARTIFACT_HASH_MISMATCH", section))
    decision = parsed["Decision"]
    if decision["Postcheck gate"] != "HOLD":
        errors.append(diagnostic("EVIDENCE_BUNDLE_GATE_INVALID", "Postcheck gate"))
    if decision["Search recovery claim"] != NOT_AVAILABLE:
        errors.append(diagnostic("EVIDENCE_BUNDLE_SEARCH_RECOVERY_PROMOTION", "Search recovery claim"))
    if decision["Production decision"] != "HOLD":
        errors.append(diagnostic("EVIDENCE_BUNDLE_PRODUCTION_DECISION_INVALID", "Production decision"))
    return sorted(set(errors))


def verify_bundle(path: Path) -> Tuple[bytes, int]:
    parsed, parse_errors = parse_bundle(path)
    diagnostics = list(parse_errors)
    if parsed is not None:
        diagnostics.extend(validate_bundle_values(parsed))
    if diagnostics:
        return render_diagnostics(diagnostics), 1
    return (
        b"evidence bundle: PASS\npostcheck gate: HOLD\nproduction decision: HOLD\n",
        0,
    )


def bundle_regressions() -> bool:
    progress_sample = (("verification", True),)
    if (
        suite_progress_text(progress_sample, quiet=True) != ""
        or suite_progress_text(progress_sample, quiet=False)
        != "verification: PASS\n"
    ):
        return False
    blank_output, blank_exit = verify_bundle(BUNDLE_TEMPLATE_PATH)
    example_output, example_exit = verify_bundle(BUNDLE_EXAMPLE_PATH)
    if not (
        blank_exit == 1
        and blank_output == read_bytes(BLANK_BUNDLE_GOLDEN_PATH)
        and example_exit == 0
        and example_output
        == b"evidence bundle: PASS\npostcheck gate: HOLD\nproduction decision: HOLD\n"
    ):
        return False
    try:
        text = BUNDLE_EXAMPLE_PATH.read_text(encoding="utf-8")
    except OSError:
        return False
    example_timezone = datetime.fromisoformat(
        "2026-07-24T00:00:00+08:00"
    ).tzinfo
    now_local = datetime.now(example_timezone)
    future_local = datetime.combine(
        now_local.date(), time(23, 59, 59), tzinfo=example_timezone
    )
    if future_local <= now_local:
        future_local = now_local + timedelta(seconds=1)
    mutations = (
        (
            text.replace("- Production decision: HOLD", "- Production decision: GO"),
            "EVIDENCE_BUNDLE_PRODUCTION_DECISION_INVALID",
        ),
        (
            re.sub(
                r"(?m)^- Fixture SHA-256: [0-9a-f]{64}$",
                "- Fixture SHA-256: " + "0" * 64,
                text,
            ),
            "EVIDENCE_BUNDLE_ARTIFACT_HASH_MISMATCH",
        ),
        (
            re.sub(
                r"(## Frozen URL inventory\n\n- Evidence: [^\n]*evidence=)[^;]+",
                r"\1../../etc/passwd",
                text,
            ),
            "EVIDENCE_BUNDLE_EVIDENCE_INVALID",
        ),
        (
            re.sub(
                r"(## HTTP cutover\n\n- Evidence: [^\n]*sha256=)[0-9a-f]{64}",
                r"\g<1>" + "0" * 64,
                text,
            ),
            "EVIDENCE_BUNDLE_ARTIFACT_HASH_MISMATCH",
        ),
        (
            re.sub(
                r"(## HTTP cutover\n\n- Evidence: [^\n]*at=)[^;]+",
                r"\g<1>2099-01-01T00:00:00+00:00",
                text,
            ),
            "EVIDENCE_BUNDLE_TIMESTAMP_INVALID",
        ),
        (
            re.sub(
                r"(## HTTP cutover\n\n- Evidence: [^\n]*at=)[^;]+",
                r"\g<1>" + future_local.isoformat(),
                text,
            ),
            "EVIDENCE_BUNDLE_TIMESTAMP_INVALID",
        ),
        (
            re.sub(
                r"(## Search recovery\n\n- Evidence: [^\n]*owner=)[^;]+",
                r"\g<1> ",
                text,
            ),
            "EVIDENCE_BUNDLE_PROVENANCE_INVALID",
        ),
    )
    for mutated_text, expected_code in mutations:
        parsed, parse_errors = parse_bundle_text(mutated_text, "mutation")
        diagnostics = list(parse_errors)
        if parsed is not None:
            diagnostics.extend(validate_bundle_values(parsed))
        if expected_code not in diagnostic_codes(diagnostics):
            return False
    return True


def suite_progress_text(
    results: Sequence[Tuple[str, bool]], quiet: bool
) -> str:
    if quiet:
        return ""
    return "".join(
        "{}: {}\n".format(label, "PASS" if passed else "FAIL")
        for label, passed in results
    )


def run_suite(quiet: bool = False) -> int:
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
    results = (
        ("broken diagnostics", broken_ok),
        ("fixed report", fixed_ok),
        ("rollback report", rollback_ok),
        ("rollback byte equivalence", parity),
        ("mutation regressions", mutation_ok),
        ("evidence bundle regressions", bundle_ok),
    )
    passed = (
        broken_ok
        and fixed_ok
        and rollback_ok
        and parity
        and mutation_ok
        and bundle_ok
    )
    progress = suite_progress_text(
        results + (("verification", passed),), quiet
    )
    if progress:
        sys.stdout.write(progress)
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
        suite_exit = run_suite(quiet=True)
        if suite_exit:
            return suite_exit
        output, exit_code = verify_bundle(args.evidence_bundle)
        sys.stdout.flush()
        sys.stdout.buffer.write(output)
        return exit_code
    return run_suite()


if __name__ == "__main__":
    raise SystemExit(main())
