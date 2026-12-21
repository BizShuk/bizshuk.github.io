#!/usr/bin/env python3
"""Verify deterministic JavaScript SEO rendering evidence fixtures."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import os
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LAB_ROOT = ROOT / "labs" / "javascript-seo"
FIXTURE_ROOT = Path(
    os.environ.get(
        "SEO_JAVASCRIPT_SEO_FIXTURE_ROOT",
        str(LAB_ROOT / "fixtures"),
    )
)
BROKEN_GOLDEN_PATH = LAB_ROOT / "expected" / "broken-diagnostics.txt"
FIXED_GOLDEN_PATH = LAB_ROOT / "expected" / "fixed-report.txt"

ROUTE_FIELDS = (
    "route_id",
    "path",
    "kind",
    "direct_load",
    "raw",
    "rendered",
    "lazy",
    "hydration",
    "asset_urls",
)
HEAD_FIELDS = ("title", "canonical", "description", "robots")
BODY_FIELDS = ("route", "h1", "content_hash")
DOCUMENT_FIELDS = ("status", "head", "body")
LAZY_FIELDS = ("enabled", "in_viewport", "raw_src", "rendered_src")
HYDRATION_FIELDS = ("raw_route", "rendered_route", "state_version")
CLAIM_FIELDS = (
    "route_id",
    "expected_direct_status",
    "expected_http_status",
    "expected_render_status",
    "expected_head_status",
    "expected_lazy_status",
    "expected_hydration_status",
    "expected_asset_status",
    "expected_decision",
)
ASSET_FIELDS = (
    "route_id",
    "asset_url",
    "content",
    "content_sha256",
    "filename_fingerprint",
    "cache_policy",
)
BOUNDARY_FIELDS = (
    "evidence_type",
    "automation_status",
    "manual_required",
    "production_source",
)
EXPECTED_BOUNDARY = (
    {
        "evidence_type": "direct_load",
        "automation_status": "VERIFIED",
        "manual_required": "false",
        "production_source": "synthetic fixture",
    },
    {
        "evidence_type": "true_404",
        "automation_status": "VERIFIED",
        "manual_required": "false",
        "production_source": "synthetic fixture",
    },
    {
        "evidence_type": "raw_rendered_head",
        "automation_status": "VERIFIED",
        "manual_required": "false",
        "production_source": "synthetic fixture",
    },
    {
        "evidence_type": "lazy_loading",
        "automation_status": "VERIFIED",
        "manual_required": "false",
        "production_source": "synthetic fixture",
    },
    {
        "evidence_type": "hydration_drift",
        "automation_status": "VERIFIED",
        "manual_required": "false",
        "production_source": "synthetic fixture",
    },
    {
        "evidence_type": "asset_fingerprint",
        "automation_status": "VERIFIED",
        "manual_required": "false",
        "production_source": "synthetic fixture",
    },
    {
        "evidence_type": "search_renderer_observation",
        "automation_status": "NOT_AVAILABLE",
        "manual_required": "true",
        "production_source": "URL Inspection or Rich Results Test",
    },
    {
        "evidence_type": "content_quality_and_template_review",
        "automation_status": "NOT_AVAILABLE",
        "manual_required": "true",
        "production_source": "owner review",
    },
)
STATUSES = {"PASS", "FAIL", "NOT_APPLICABLE"}


def diagnostic(code: str, subject: str) -> str:
    clean_subject = subject.replace("\n", " ").replace("\r", " ").replace("|", "/")
    return f"{code}|{clean_subject}"


def render_diagnostics(diagnostics: list[str]) -> bytes:
    lines = sorted(set(diagnostics))
    return ("\n".join(lines) + "\n").encode("utf-8") if lines else b""


def read_bytes(path: Path) -> bytes:
    try:
        return path.read_bytes()
    except OSError:
        return b""


def read_csv(
    directory: Path,
    filename: str,
    expected_fields: tuple[str, ...],
    errors: list[str],
) -> list[dict[str, str]]:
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
    if not rows or any(
        None in row or any(value is None for value in row.values()) for row in rows
    ):
        errors.append(diagnostic("DATA_SCHEMA_INVALID", filename))
        return []
    return rows


def valid_path(value: object) -> bool:
    return isinstance(value, str) and value.startswith("/") and "#" not in value


def valid_https_test_url(value: object) -> bool:
    if not isinstance(value, str):
        return False
    return value.startswith("https://") and ".test/" in value and "#" not in value


def is_nonempty_string(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def has_exact_keys(value: object, fields: tuple[str, ...]) -> bool:
    return isinstance(value, dict) and set(value) == set(fields)


def load_fixture(directory: Path) -> tuple[dict[str, object] | None, list[str]]:
    errors: list[str] = []
    routes_path = directory / "routes.json"
    if not routes_path.is_file():
        errors.append(diagnostic("DATA_FILE_MISSING", "routes.json"))
        return None, errors
    try:
        payload = json.loads(routes_path.read_bytes().decode("utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        errors.append(diagnostic("DATA_JSON_INVALID", "routes.json"))
        return None, errors
    if not has_exact_keys(payload, ("schema_version", "routes")):
        errors.append(diagnostic("DATA_SCHEMA_INVALID", "routes.json"))
        return None, errors
    if payload["schema_version"] != "javascript_seo_fixture_v1":
        errors.append(diagnostic("DATA_VERSION_INVALID", "routes.json"))
    raw_routes = payload["routes"]
    if not isinstance(raw_routes, list) or not raw_routes:
        errors.append(diagnostic("DATA_REQUIRED_EMPTY", "routes.json/routes"))
        raw_routes = []

    routes: list[dict[str, object]] = []
    route_ids: set[str] = set()
    for raw_route in raw_routes:
        if not has_exact_keys(raw_route, ROUTE_FIELDS):
            errors.append(diagnostic("DATA_SCHEMA_INVALID", "routes.json/route"))
            continue
        route_id = raw_route.get("route_id")
        subject = str(route_id) if route_id else "<empty>"
        if not is_nonempty_string(route_id):
            errors.append(diagnostic("DATA_REQUIRED_EMPTY", "routes.json/route_id"))
        elif route_id in route_ids:
            errors.append(diagnostic("DATA_DUPLICATE_KEY", f"routes.json/{route_id}"))
        route_ids.add(str(route_id))
        if not valid_path(raw_route.get("path")):
            errors.append(diagnostic("ROUTE_PATH_INVALID", subject))
        if raw_route.get("kind") not in {"indexable", "not_found"}:
            errors.append(diagnostic("ROUTE_KIND_INVALID", subject))
        for document_name in ("raw", "rendered"):
            document = raw_route.get(document_name)
            if not has_exact_keys(document, DOCUMENT_FIELDS):
                errors.append(diagnostic("DATA_SCHEMA_INVALID", f"{subject}/{document_name}"))
                continue
            if not isinstance(document["head"], dict) or set(document["head"]) != set(HEAD_FIELDS):
                errors.append(diagnostic("DATA_SCHEMA_INVALID", f"{subject}/{document_name}/head"))
            if not isinstance(document["body"], dict) or set(document["body"]) != set(BODY_FIELDS):
                errors.append(diagnostic("DATA_SCHEMA_INVALID", f"{subject}/{document_name}/body"))
        lazy = raw_route.get("lazy")
        if not has_exact_keys(lazy, LAZY_FIELDS):
            errors.append(diagnostic("DATA_SCHEMA_INVALID", f"{subject}/lazy"))
        hydration = raw_route.get("hydration")
        if not has_exact_keys(hydration, HYDRATION_FIELDS):
            errors.append(diagnostic("DATA_SCHEMA_INVALID", f"{subject}/hydration"))
        asset_urls = raw_route.get("asset_urls")
        if not isinstance(asset_urls, list) or any(not valid_path(item) for item in asset_urls):
            errors.append(diagnostic("DATA_SCHEMA_INVALID", f"{subject}/asset_urls"))
        routes.append(raw_route)

    claims = read_csv(directory, "claims.csv", CLAIM_FIELDS, errors)
    assets = read_csv(directory, "assets.csv", ASSET_FIELDS, errors)
    boundary = read_csv(directory, "boundary.csv", BOUNDARY_FIELDS, errors)

    claim_map: dict[str, dict[str, str]] = {}
    for row in claims:
        route_id = row["route_id"]
        if not route_id or route_id in claim_map:
            errors.append(diagnostic("DATA_DUPLICATE_KEY", f"claims.csv/{route_id}"))
        claim_map[route_id] = row
        if row["expected_http_status"] not in {"200", "404", "410"}:
            errors.append(diagnostic("DATA_ENUM_INVALID", f"claims.csv/{route_id}/expected_http_status"))
        if row["expected_render_status"] not in {"RENDERED", "SKIPPED"}:
            errors.append(diagnostic("DATA_ENUM_INVALID", f"claims.csv/{route_id}/expected_render_status"))
        for field in (
            "expected_direct_status",
            "expected_head_status",
            "expected_lazy_status",
            "expected_hydration_status",
            "expected_asset_status",
        ):
            if row[field] not in {"PASS", "NOT_APPLICABLE"}:
                errors.append(diagnostic("DATA_ENUM_INVALID", f"claims.csv/{route_id}/{field}"))
        if row["expected_decision"] != "HOLD":
            errors.append(diagnostic("DECISION_BOUNDARY_INVALID", route_id))
    if set(claim_map) != route_ids:
        for route_id in sorted(route_ids - set(claim_map)):
            errors.append(diagnostic("CLAIM_MISSING", route_id))
        for route_id in sorted(set(claim_map) - route_ids):
            errors.append(diagnostic("CLAIM_UNKNOWN_ROUTE", route_id))

    asset_map: dict[tuple[str, str], dict[str, str]] = {}
    for row in assets:
        key = (row["route_id"], row["asset_url"])
        if key in asset_map:
            errors.append(diagnostic("DATA_DUPLICATE_KEY", f"assets.csv/{key[0]}{key[1]}"))
        asset_map[key] = row
        if not valid_path(row["asset_url"]):
            errors.append(diagnostic("ASSET_URL_INVALID", f"{row['route_id']}{row['asset_url']}"))
        if re.fullmatch(r"[0-9a-f]{64}", row["content_sha256"]) is None:
            errors.append(diagnostic("ASSET_HASH_INVALID", f"{row['route_id']}{row['asset_url']}"))
        elif hashlib.sha256(row["content"].encode("utf-8")).hexdigest() != row["content_sha256"]:
            errors.append(diagnostic("ASSET_CONTENT_HASH_MISMATCH", f"{row['route_id']}{row['asset_url']}"))
        if re.fullmatch(r"[0-9a-f]{8,64}", row["filename_fingerprint"]) is None:
            errors.append(diagnostic("ASSET_FINGERPRINT_INVALID", f"{row['route_id']}{row['asset_url']}"))
        if row["cache_policy"] != "long-lived-fingerprint":
            errors.append(diagnostic("ASSET_CACHE_POLICY_INVALID", f"{row['route_id']}{row['asset_url']}"))

    if tuple(boundary) != EXPECTED_BOUNDARY:
        errors.append(diagnostic("MANUAL_BOUNDARY_MISMATCH", "boundary.csv"))
    if errors:
        return None, sorted(set(errors))
    return {"routes": routes, "claims": claim_map, "assets": asset_map}, []


def route_results(
    route: dict[str, object],
    claims: dict[str, dict[str, str]],
    assets: dict[tuple[str, str], dict[str, str]],
) -> tuple[list[str], dict[str, str]]:
    route_id = str(route["route_id"])
    path = str(route["path"])
    kind = str(route["kind"])
    raw = route["raw"]
    rendered = route["rendered"]
    assert isinstance(raw, dict) and isinstance(rendered, dict)
    raw_head = raw["head"]
    rendered_head = rendered["head"]
    raw_body = raw["body"]
    rendered_body = rendered["body"]
    lazy = route["lazy"]
    hydration = route["hydration"]
    assert isinstance(raw_head, dict) and isinstance(rendered_head, dict)
    assert isinstance(raw_body, dict) and isinstance(rendered_body, dict)
    assert isinstance(lazy, dict) and isinstance(hydration, dict)

    errors: list[str] = []
    direct_status = "PASS" if route["direct_load"] is True else "FAIL"
    if direct_status != "PASS":
        errors.append(diagnostic("DIRECT_LOAD_MISMATCH", route_id))

    http_status = raw["status"]
    if not isinstance(http_status, int) or isinstance(http_status, bool):
        errors.append(diagnostic("HTTP_STATUS_INVALID", route_id))
        http_status = -1
    if kind == "indexable" and http_status != 200:
        errors.append(diagnostic("HTTP_STATUS_MISMATCH", route_id))
    if kind == "not_found" and http_status not in {404, 410}:
        errors.append(diagnostic("TRUE_404_MISMATCH", route_id))

    if kind == "indexable":
        render_status = "RENDERED" if http_status == 200 and rendered["status"] == 200 else "FAIL"
        if render_status != "RENDERED":
            errors.append(diagnostic("RENDERED_STATUS_MISMATCH", route_id))
        head_status = "PASS" if raw_head == rendered_head else "FAIL"
        if head_status != "PASS":
            errors.append(diagnostic("HEAD_PARITY_MISMATCH", route_id))
        lazy_status = (
            "PASS"
            if lazy["enabled"] is True
            and lazy["in_viewport"] is True
            and is_nonempty_string(lazy["raw_src"])
            and valid_path(lazy["rendered_src"])
            else "FAIL"
        )
        if lazy_status != "PASS":
            errors.append(diagnostic("LAZY_LOAD_MISMATCH", route_id))
        hydration_status = (
            "PASS"
            if hydration["raw_route"] == path
            and hydration["rendered_route"] == path
            and is_nonempty_string(hydration["state_version"])
            else "FAIL"
        )
        if hydration_status != "PASS":
            errors.append(diagnostic("HYDRATION_DRIFT", route_id))
    else:
        render_status = "SKIPPED" if rendered["status"] == "SKIPPED" else "FAIL"
        if render_status != "SKIPPED":
            errors.append(diagnostic("RENDERED_STATUS_MISMATCH", route_id))
        head_status = "NOT_APPLICABLE"
        lazy_status = "NOT_APPLICABLE"
        hydration_status = "NOT_APPLICABLE"

    asset_urls = route["asset_urls"]
    assert isinstance(asset_urls, list)
    if not asset_urls:
        asset_status = "NOT_APPLICABLE"
    else:
        asset_status = "PASS"
        for asset_url in asset_urls:
            manifest = assets.get((route_id, str(asset_url)))
            match = re.search(r"\.([0-9a-f]{8,64})\.[^./]+$", str(asset_url))
            if (
                manifest is None
                or match is None
                or manifest["filename_fingerprint"] != match.group(1)
                or manifest["filename_fingerprint"] != manifest["content_sha256"][: len(manifest["filename_fingerprint"])]
            ):
                asset_status = "FAIL"
                errors.append(diagnostic("ASSET_FINGERPRINT_MISMATCH", f"{route_id}{asset_url}"))
    claim = claims[route_id]
    expected = {
        "expected_direct_status": direct_status,
        "expected_http_status": str(http_status),
        "expected_render_status": render_status,
        "expected_head_status": head_status,
        "expected_lazy_status": lazy_status,
        "expected_hydration_status": hydration_status,
        "expected_asset_status": asset_status,
        "expected_decision": "HOLD",
    }
    for field, actual in expected.items():
        if claim[field] != actual:
            errors.append(diagnostic("CLAIM_STATUS_MISMATCH", f"{route_id}/{field}"))
    return sorted(set(errors)), {
        "direct": direct_status,
        "http": str(http_status),
        "rendered": render_status,
        "head": head_status,
        "lazy": lazy_status,
        "hydration": hydration_status,
        "asset": asset_status,
        "decision": "HOLD",
    }


def validate_fixture(data: dict[str, object]) -> tuple[list[str], str]:
    routes = data["routes"]
    claims = data["claims"]
    assets = data["assets"]
    assert isinstance(routes, list) and isinstance(claims, dict) and isinstance(assets, dict)
    errors: list[str] = []
    results: dict[str, dict[str, str]] = {}
    for route in sorted(routes, key=lambda item: str(item["route_id"])):
        route_errors, result = route_results(route, claims, assets)
        errors.extend(route_errors)
        results[str(route["route_id"])] = result
    report_lines = [
        "schema_version=javascript_seo_fixture_v1",
        "fixture_contract=last_known_good",
        f"route_count={len(routes)}",
    ]
    for route_id in sorted(results):
        result = results[route_id]
        report_lines.append(
            f"route={route_id}|direct={result['direct']}|http={result['http']}|rendered={result['rendered']}|head={result['head']}|lazy={result['lazy']}|hydration={result['hydration']}|asset={result['asset']}|decision={result['decision']}"
        )
    report_lines.append("renderer_boundary=synthetic_automation_plus_manual_live")
    return sorted(set(errors)), "\n".join(report_lines) + "\n"


def verify_one(fixture_name: str) -> tuple[bytes, int]:
    data, load_errors = load_fixture(FIXTURE_ROOT / fixture_name)
    diagnostics = load_errors
    report = ""
    if data is not None:
        diagnostics, report = validate_fixture(data)
    if fixture_name == "broken":
        if not diagnostics:
            diagnostics = [diagnostic("BROKEN_EXPECTED_FAILURE_MISSING", fixture_name)]
        return render_diagnostics(diagnostics), 1
    if diagnostics:
        return render_diagnostics(diagnostics), 1
    actual_report = report.encode("utf-8")
    if actual_report != read_bytes(FIXED_GOLDEN_PATH):
        return render_diagnostics([diagnostic("REPORT_GOLDEN_MISMATCH", fixture_name)]), 1
    if fixture_name == "rollback":
        filenames = ("routes.json", "claims.csv", "assets.csv", "boundary.csv")
        fixed = FIXTURE_ROOT / "fixed"
        rollback = FIXTURE_ROOT / "rollback"
        if any(read_bytes(fixed / name) != read_bytes(rollback / name) for name in filenames):
            return render_diagnostics([diagnostic("ROLLBACK_SNAPSHOT_MISMATCH", fixture_name)]), 1
    return actual_report, 0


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
        for filename in ("routes.json", "claims.csv", "assets.csv", "boundary.csv")
    )
    broken_ok = broken_exit == 1 and broken_output == expected_broken
    fixed_ok = fixed_exit == 0 and fixed_output == expected_fixed
    rollback_ok = rollback_exit == 0 and rollback_output == expected_fixed
    print(f"broken diagnostics: {'PASS' if broken_ok else 'FAIL'}")
    print(f"fixed report: {'PASS' if fixed_ok else 'FAIL'}")
    print(f"rollback report: {'PASS' if rollback_ok else 'FAIL'}")
    print(f"rollback byte equivalence: {'PASS' if parity else 'FAIL'}")
    passed = broken_ok and fixed_ok and rollback_ok and parity
    print(f"verification: {'PASS' if passed else 'FAIL'}")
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
