#!/usr/bin/env python3
"""Verify deterministic crawler identity and crawl-log evidence fixtures."""

from __future__ import annotations

import argparse
import csv
import io
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LAB_ROOT = ROOT / "labs" / "crawl-log"
FIXTURE_ROOT = LAB_ROOT / "fixtures"
BROKEN_GOLDEN_PATH = LAB_ROOT / "expected" / "broken-diagnostics.txt"
FIXED_GOLDEN_PATH = LAB_ROOT / "expected" / "fixed-report.txt"

REGISTRY_FIELDS = (
    "crawler_name",
    "ua_token",
    "crawler_category",
    "reverse_dns_suffix",
    "ip_range_id",
    "robots_behavior",
)
REQUEST_FIELDS = (
    "request_id",
    "timestamp",
    "hostname",
    "method",
    "path",
    "query",
    "status",
    "response_bytes",
    "response_time_ms",
    "ttfb_ms",
    "user_agent",
    "source_ip",
    "reverse_dns",
    "forward_dns_ip",
    "ip_range_match",
    "crawler_category",
    "identity_status",
    "url_class",
    "cache_status",
    "origin_status",
)
BASELINE_FIELDS = (
    "window_id",
    "window_start",
    "window_end",
    "hostname",
    "url_class",
    "min_verified_requests",
    "max_verified_requests",
    "max_5xx_rate",
    "min_cache_hit_rate",
)
REQUIRED_FILES = ("crawler-registry.csv", "requests.csv", "baseline.csv")
GOOGLE_CATEGORIES = {
    "common_crawler",
    "special_case_crawler",
    "user_triggered_fetcher",
}
CATEGORIES = GOOGLE_CATEGORIES | {"non_google", "unknown"}
IDENTITIES = {"verified", "spoofed", "unknown"}
URL_CLASSES = {"canonical", "duplicate", "soft_404", "resource", "redirect_chain"}
CACHE_STATUSES = {"hit", "miss", "bypass", "unknown"}


def diagnostic(code: str, subject: str) -> str:
    clean_subject = subject.replace("\n", " ").replace("\r", " ").replace("|", "/")
    return f"{code}|{clean_subject}"


def render_diagnostics(diagnostics: list[str]) -> bytes:
    lines = sorted(set(diagnostics))
    return ("\n".join(lines) + "\n").encode("utf-8") if lines else b""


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


def parse_timestamp(value: str) -> datetime | None:
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    return parsed if parsed.tzinfo is not None else None


def parse_number(value: str, field: str, subject: str, errors: list[str]) -> float | None:
    try:
        number = float(value)
    except ValueError:
        errors.append(diagnostic("DATA_NUMBER_INVALID", f"{subject}/{field}"))
        return None
    if number < 0:
        errors.append(diagnostic("DATA_NUMBER_INVALID", f"{subject}/{field}"))
        return None
    return number


def parse_bool(value: str, field: str, subject: str, errors: list[str]) -> bool | None:
    if value == "true":
        return True
    if value == "false":
        return False
    errors.append(diagnostic("DATA_ENUM_INVALID", f"{subject}/{field}"))
    return None


def load_fixture(directory: Path) -> tuple[dict[str, object] | None, list[str]]:
    errors: list[str] = []
    registry_rows = read_csv(directory, "crawler-registry.csv", REGISTRY_FIELDS, errors)
    request_rows = read_csv(directory, "requests.csv", REQUEST_FIELDS, errors)
    baseline_rows = read_csv(directory, "baseline.csv", BASELINE_FIELDS, errors)
    if errors:
        return None, sorted(set(errors))

    registry: list[dict[str, str]] = []
    registry_tokens: set[str] = set()
    for row in registry_rows:
        subject = row["crawler_name"] or "<empty>"
        required = (row["crawler_name"], row["ua_token"], row["reverse_dns_suffix"], row["ip_range_id"])
        if any(not value for value in required):
            errors.append(diagnostic("DATA_REQUIRED_EMPTY", subject))
        if row["crawler_category"] not in GOOGLE_CATEGORIES:
            errors.append(diagnostic("DATA_ENUM_INVALID", f"{subject}/crawler_category"))
        token = row["ua_token"].lower()
        if token in registry_tokens:
            errors.append(diagnostic("DATA_DUPLICATE_KEY", f"crawler-registry.csv/{token}"))
        registry_tokens.add(token)
        registry.append(row)

    baseline: list[dict[str, object]] = []
    baseline_keys: set[tuple[str, str, str]] = set()
    for row in baseline_rows:
        subject = f"{row['window_id']}/{row['url_class']}"
        start = parse_timestamp(row["window_start"])
        end = parse_timestamp(row["window_end"])
        if start is None or end is None or start >= end:
            errors.append(diagnostic("DATA_TIME_INVALID", subject))
        if row["url_class"] not in URL_CLASSES:
            errors.append(diagnostic("DATA_ENUM_INVALID", f"{subject}/url_class"))
        key = (row["window_id"], row["hostname"], row["url_class"])
        if key in baseline_keys:
            errors.append(diagnostic("DATA_DUPLICATE_KEY", f"baseline.csv/{subject}"))
        baseline_keys.add(key)
        values: dict[str, float] = {}
        for field in ("min_verified_requests", "max_verified_requests", "max_5xx_rate", "min_cache_hit_rate"):
            number = parse_number(row[field], field, subject, errors)
            if number is not None:
                values[field] = number
        if values.get("min_verified_requests", 0) > values.get("max_verified_requests", 0):
            errors.append(diagnostic("BASELINE_RANGE_INVALID", subject))
        if values.get("max_5xx_rate", 0) > 1 or values.get("min_cache_hit_rate", 0) > 1:
            errors.append(diagnostic("BASELINE_RATE_INVALID", subject))
        baseline.append({**row, "start": start, "end": end, **values})

    requests: list[dict[str, object]] = []
    request_ids: set[str] = set()
    for row in request_rows:
        subject = row["request_id"] or "<empty>"
        if not subject or subject in request_ids:
            errors.append(diagnostic("DATA_DUPLICATE_KEY", f"requests.csv/{subject}"))
        request_ids.add(subject)
        timestamp = parse_timestamp(row["timestamp"])
        if timestamp is None:
            errors.append(diagnostic("DATA_TIME_INVALID", subject))
        if row["method"] not in {"GET", "HEAD"}:
            errors.append(diagnostic("DATA_ENUM_INVALID", f"{subject}/method"))
        try:
            status = int(row["status"])
            origin_status = int(row["origin_status"])
        except ValueError:
            errors.append(diagnostic("DATA_NUMBER_INVALID", f"{subject}/status"))
            status = origin_status = -1
        if not 100 <= status <= 599 or not 100 <= origin_status <= 599:
            errors.append(diagnostic("DATA_NUMBER_INVALID", f"{subject}/status"))
        for field in ("response_bytes", "response_time_ms", "ttfb_ms"):
            parse_number(row[field], field, subject, errors)
        ip_match = parse_bool(row["ip_range_match"], "ip_range_match", subject, errors)
        if row["crawler_category"] not in CATEGORIES:
            errors.append(diagnostic("DATA_ENUM_INVALID", f"{subject}/crawler_category"))
        if row["identity_status"] not in IDENTITIES:
            errors.append(diagnostic("DATA_ENUM_INVALID", f"{subject}/identity_status"))
        if row["url_class"] not in URL_CLASSES:
            errors.append(diagnostic("DATA_ENUM_INVALID", f"{subject}/url_class"))
        if row["cache_status"] not in CACHE_STATUSES:
            errors.append(diagnostic("DATA_ENUM_INVALID", f"{subject}/cache_status"))
        if not row["path"].startswith("/"):
            errors.append(diagnostic("DATA_PATH_INVALID", subject))
        requests.append({**row, "timestamp_value": timestamp, "status_value": status, "origin_status_value": origin_status, "ip_match_value": ip_match})

    if errors:
        return None, sorted(set(errors))
    return {"registry": registry, "requests": requests, "baseline": baseline}, []


def matched_registry(user_agent: str, registry: list[dict[str, str]]) -> dict[str, str] | None:
    lowered = user_agent.lower()
    matches = [row for row in registry if row["ua_token"].lower() in lowered]
    return max(matches, key=lambda row: len(row["ua_token"])) if matches else None


def classify_identity(row: dict[str, object], registry: list[dict[str, str]]) -> tuple[str, str]:
    entry = matched_registry(str(row["user_agent"]), registry)
    if entry is None:
        user_agent = str(row["user_agent"]).strip().lower()
        return ("unknown" if not user_agent or "mysterybot" in user_agent else "non_google", "unknown")
    verified = (
        row["ip_match_value"] is True
        and str(row["reverse_dns"]).lower().endswith(entry["reverse_dns_suffix"].lower())
        and str(row["forward_dns_ip"]) == str(row["source_ip"])
    )
    return entry["crawler_category"], ("verified" if verified else "spoofed")


def expected_url_class(row: dict[str, object]) -> str | None:
    path = str(row["path"])
    query = str(row["query"])
    status = int(row["status_value"])
    if status in {301, 302, 307, 308}:
        return "redirect_chain"
    if path.startswith("/deleted/") and status == 200:
        return "soft_404"
    if path.endswith((".js", ".css", ".json")):
        return "resource"
    if query != "NA" and any(token in query.lower() for token in ("sort=", "filter=", "page=")):
        return "duplicate"
    if path.startswith("/products/") and query == "NA" and status in {200, 304}:
        return "canonical"
    if path == "/search" and query != "NA":
        return "duplicate"
    return None


def find_baseline(row: dict[str, object], baseline: list[dict[str, object]]) -> dict[str, object] | None:
    timestamp = row["timestamp_value"]
    if not isinstance(timestamp, datetime):
        return None
    matches = [
        item
        for item in baseline
        if item["hostname"] == row["hostname"]
        and item["url_class"] == row["url_class"]
        and isinstance(item["start"], datetime)
        and isinstance(item["end"], datetime)
        and item["start"] <= timestamp < item["end"]
    ]
    return matches[0] if len(matches) == 1 else None


def validate_fixture(data: dict[str, object]) -> tuple[list[str], str]:
    registry = data["registry"]
    requests = data["requests"]
    baseline = data["baseline"]
    assert isinstance(registry, list)
    assert isinstance(requests, list)
    assert isinstance(baseline, list)
    errors: list[str] = []
    categories: Counter[str] = Counter()
    identities: Counter[str] = Counter()
    groups: dict[tuple[str, str], list[dict[str, object]]] = defaultdict(list)

    for row in requests:
        request_id = str(row["request_id"])
        expected_category, expected_identity = classify_identity(row, registry)
        categories[expected_category] += 1
        identities[expected_identity] += 1
        if row["crawler_category"] != expected_category:
            errors.append(diagnostic("LOG_CATEGORY_MISMATCH", request_id))
        if row["identity_status"] != expected_identity:
            errors.append(diagnostic("LOG_IDENTITY_MISMATCH", request_id))
        if expected_identity == "verified" and expected_category not in GOOGLE_CATEGORIES:
            errors.append(diagnostic("LOG_UNKNOWN_TRUSTED", request_id))
        expected_class = expected_url_class(row)
        if expected_class is None or row["url_class"] != expected_class:
            errors.append(diagnostic("LOG_URL_CLASS_MISMATCH", request_id))
        baseline_row = find_baseline(row, baseline)
        if baseline_row is None:
            errors.append(diagnostic("LOG_WINDOW_MISMATCH", request_id))
        elif expected_identity == "verified":
            groups[(str(baseline_row["window_id"]), str(row["url_class"]))].append(row)

    for baseline_row in baseline:
        key = (str(baseline_row["window_id"]), str(baseline_row["url_class"]))
        rows = groups.get(key, [])
        subject = f"{key[0]}/{key[1]}"
        count = len(rows)
        if count < float(baseline_row["min_verified_requests"]):
            errors.append(diagnostic("BASELINE_VERIFIED_COUNT_LOW", subject))
        if count > float(baseline_row["max_verified_requests"]):
            errors.append(diagnostic("BASELINE_VERIFIED_COUNT_HIGH", subject))
        if rows:
            five_x_rate = sum(int(row["status_value"]) >= 500 for row in rows) / count
            cache_observations = [row for row in rows if row["cache_status"] in {"hit", "miss"}]
            cache_hit_rate = (
                sum(row["cache_status"] == "hit" for row in cache_observations) / len(cache_observations)
                if cache_observations
                else 0.0
            )
        else:
            five_x_rate = 0.0
            cache_hit_rate = 0.0
        if five_x_rate > float(baseline_row["max_5xx_rate"]):
            errors.append(diagnostic("BASELINE_5XX_RATE_HIGH", subject))
        if cache_hit_rate < float(baseline_row["min_cache_hit_rate"]):
            errors.append(diagnostic("BASELINE_CACHE_HIT_RATE_LOW", subject))

    report_lines = [
        "schema_version=crawl_log_fixture_v1",
        "fixture_contract=last_known_good",
        f"total_requests={len(requests)}",
        f"verified_requests={identities['verified']}",
        f"spoofed_requests={identities['spoofed']}",
        f"unknown_requests={identities['unknown']}",
        f"anomalies={sum(1 for error in set(errors) if error.startswith(('BASELINE_', 'LOG_')))}",
    ]
    for category in ("common_crawler", "special_case_crawler", "user_triggered_fetcher", "non_google", "unknown"):
        report_lines.append(
            f"category={category}|verified={sum(1 for row in requests if row['crawler_category'] == category and row['identity_status'] == 'verified')}|spoofed={sum(1 for row in requests if row['crawler_category'] == category and row['identity_status'] == 'spoofed')}"
        )
    return sorted(set(errors)), "\n".join(report_lines) + "\n"


def read_bytes(path: Path) -> bytes:
    try:
        return path.read_bytes()
    except OSError:
        return b""


def verify_one(fixture_name: str) -> tuple[bytes, int]:
    data, load_errors = load_fixture(FIXTURE_ROOT / fixture_name)
    diagnostics = load_errors
    report = ""
    if data is not None:
        diagnostics, report = validate_fixture(data)
    if fixture_name == "broken":
        output = render_diagnostics(diagnostics)
        return output, 1 if diagnostics else 0
    if diagnostics:
        return render_diagnostics(diagnostics), 1
    expected_report = read_bytes(FIXED_GOLDEN_PATH)
    actual_report = report.encode("utf-8")
    if actual_report != expected_report:
        return diagnostic("REPORT_GOLDEN_MISMATCH", fixture_name).encode("utf-8") + b"\n", 1
    return actual_report, 0


def run_suite() -> int:
    broken_output, broken_exit = verify_one("broken")
    fixed_output, fixed_exit = verify_one("fixed")
    rollback_output, rollback_exit = verify_one("rollback")
    fixed_dir = FIXTURE_ROOT / "fixed"
    rollback_dir = FIXTURE_ROOT / "rollback"
    parity = all(
        read_bytes(fixed_dir / filename) == read_bytes(rollback_dir / filename)
        for filename in REQUIRED_FILES
    )
    expected_broken = read_bytes(BROKEN_GOLDEN_PATH)
    broken_ok = broken_exit == 1 and broken_output == expected_broken
    fixed_ok = fixed_exit == 0 and fixed_output == read_bytes(FIXED_GOLDEN_PATH)
    rollback_ok = rollback_exit == 0 and rollback_output == read_bytes(FIXED_GOLDEN_PATH)
    print(f"broken diagnostics: {'PASS' if broken_ok else 'FAIL'}")
    print(f"fixed report: {'PASS' if fixed_ok else 'FAIL'}")
    print(f"rollback report: {'PASS' if rollback_ok else 'FAIL'}")
    print(f"rollback byte equivalence: {'PASS' if parity else 'FAIL'}")
    if not (broken_ok and fixed_ok and rollback_ok and parity):
        return 1
    print("verification: PASS")
    return 0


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
