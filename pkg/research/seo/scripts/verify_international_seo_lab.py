#!/usr/bin/env python3
"""Verify the deterministic international SEO teaching fixtures."""

from __future__ import annotations

import argparse
import csv
import io
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
LAB_ROOT = ROOT / "labs" / "international-seo"
FIXTURE_ROOT = LAB_ROOT / "fixtures"
GOLDEN_PATH = LAB_ROOT / "expected" / "broken-diagnostics.txt"

REGISTRY_FIELDS = (
    "page_group_id",
    "variant_id",
    "product_locale",
    "hreflang_code",
    "hreflang_eligible",
    "url",
    "canonical_url",
    "indexable",
    "expected_status",
    "is_x_default",
    "annotation_method",
    "deployment_host",
    "content_owner",
    "technical_owner",
    "registry_version",
)
RESPONSE_FIELDS = (
    "url",
    "status",
    "indexable",
    "canonical_url",
    "content_locale",
)
HREFLANG_FIELDS = (
    "source_url",
    "hreflang_code",
    "target_url",
    "annotation_method",
)
REQUEST_FIELDS = (
    "request_id",
    "url",
    "requested_locale",
    "status",
    "final_url",
    "content_locale",
    "cache_key",
)
REQUIRED_FILES = (
    "registry.csv",
    "responses.csv",
    "hreflang.csv",
    "sitemap.txt",
    "requests.csv",
)
ANNOTATION_METHODS = {"html", "http", "sitemap"}


def diagnostic(code: str, subject: str) -> str:
    """Build a stable diagnostic and reject ambiguous delimiters."""
    clean_subject = subject.replace("\n", " ").replace("\r", " ")
    if "|" in clean_subject:
        clean_subject = clean_subject.replace("|", "/")
    return f"{code}|{clean_subject}"


def render_diagnostics(diagnostics: list[str]) -> bytes:
    """Return sorted, unique diagnostics with a terminal LF."""
    lines = sorted(set(diagnostics))
    if not lines:
        return b""
    return ("\n".join(lines) + "\n").encode("utf-8")


def parse_bool(value: str) -> bool | None:
    if value == "true":
        return True
    if value == "false":
        return False
    return None


def parse_status(value: str) -> int | None:
    try:
        status = int(value)
    except ValueError:
        return None
    return status if 100 <= status <= 599 else None


def valid_test_url(value: str) -> bool:
    parsed = urlsplit(value)
    return (
        parsed.scheme == "https"
        and parsed.hostname is not None
        and parsed.hostname.endswith(".test")
        and parsed.username is None
        and parsed.password is None
        and not parsed.fragment
    )


def locale_key(value: str) -> str:
    return value.strip().lower()


def primary_language(value: str) -> str:
    return locale_key(value).split("-", maxsplit=1)[0]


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
        raw = path.read_bytes()
        text = raw.decode("utf-8")
    except (OSError, UnicodeDecodeError):
        errors.append(diagnostic("DATA_ENCODING_INVALID", filename))
        return []
    if not text.strip():
        errors.append(diagnostic("DATA_EMPTY_FILE", filename))
        return []

    reader = csv.DictReader(io.StringIO(text, newline=""))
    if tuple(reader.fieldnames or ()) != expected_fields:
        errors.append(diagnostic("DATA_SCHEMA_INVALID", filename))
        return []

    rows = list(reader)
    if not rows:
        errors.append(diagnostic("DATA_EMPTY_FILE", filename))
        return []
    if any(None in row or any(value is None for value in row.values()) for row in rows):
        errors.append(diagnostic("DATA_SCHEMA_INVALID", filename))
        return []
    return rows


def read_sitemap(directory: Path, errors: list[str]) -> list[str]:
    filename = "sitemap.txt"
    path = directory / filename
    if not path.is_file():
        errors.append(diagnostic("DATA_FILE_MISSING", filename))
        return []
    try:
        text = path.read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError):
        errors.append(diagnostic("DATA_ENCODING_INVALID", filename))
        return []
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines:
        errors.append(diagnostic("DATA_EMPTY_FILE", filename))
    if len(lines) != len(set(lines)):
        errors.append(diagnostic("DATA_DUPLICATE_KEY", filename))
    return lines


def load_fixture(
    directory: Path,
) -> tuple[dict[str, object] | None, list[str]]:
    """Load and fail-close the fixture before semantic validation."""
    errors: list[str] = []
    registry_rows = read_csv(
        directory, "registry.csv", REGISTRY_FIELDS, errors
    )
    response_rows = read_csv(
        directory, "responses.csv", RESPONSE_FIELDS, errors
    )
    hreflang_rows = read_csv(
        directory, "hreflang.csv", HREFLANG_FIELDS, errors
    )
    request_rows = read_csv(
        directory, "requests.csv", REQUEST_FIELDS, errors
    )
    sitemap_urls = read_sitemap(directory, errors)
    if errors:
        return None, sorted(set(errors))

    registry: dict[str, dict[str, object]] = {}
    registry_keys: set[tuple[str, str]] = set()
    versions: set[str] = set()
    for row in registry_rows:
        eligible = parse_bool(row["hreflang_eligible"])
        indexable = parse_bool(row["indexable"])
        is_x_default = parse_bool(row["is_x_default"])
        expected_status = parse_status(row["expected_status"])
        required_values = [
            value
            for key, value in row.items()
            if key != "hreflang_code"
        ]
        if (
            any(not value for value in required_values)
            or eligible is None
            or indexable is None
            or is_x_default is None
            or expected_status is None
            or not valid_test_url(row["url"])
            or not valid_test_url(row["canonical_url"])
            or row["annotation_method"] not in ANNOTATION_METHODS
            or urlsplit(row["url"]).hostname != row["deployment_host"]
            or (eligible and not row["hreflang_code"])
            or (not eligible and bool(row["hreflang_code"]))
            or (is_x_default != (row["hreflang_code"] == "x-default"))
        ):
            errors.append(diagnostic("DATA_VALUE_INVALID", "registry.csv"))
            continue

        registry_key = (row["page_group_id"], row["variant_id"])
        if registry_key in registry_keys or row["url"] in registry:
            errors.append(diagnostic("DATA_DUPLICATE_KEY", "registry.csv"))
            continue
        registry_keys.add(registry_key)
        versions.add(row["registry_version"])
        parsed_row: dict[str, object] = dict(row)
        parsed_row["_hreflang_eligible"] = eligible
        parsed_row["_indexable"] = indexable
        parsed_row["_expected_status"] = expected_status
        parsed_row["_is_x_default"] = is_x_default
        registry[row["url"]] = parsed_row

    if len(versions) != 1:
        errors.append(diagnostic("DATA_VERSION_MISMATCH", "registry.csv"))

    responses: dict[str, dict[str, object]] = {}
    for row in response_rows:
        status = parse_status(row["status"])
        indexable = parse_bool(row["indexable"])
        if (
            any(not value for value in row.values())
            or status is None
            or indexable is None
            or not valid_test_url(row["url"])
            or not valid_test_url(row["canonical_url"])
        ):
            errors.append(diagnostic("DATA_VALUE_INVALID", "responses.csv"))
            continue
        if row["url"] in responses:
            errors.append(diagnostic("DATA_DUPLICATE_KEY", "responses.csv"))
            continue
        if row["url"] not in registry or row["canonical_url"] not in registry:
            errors.append(
                diagnostic("DATA_REFERENCE_NOT_FOUND", "responses.csv")
            )
            continue
        parsed_row = dict(row)
        parsed_row["_status"] = status
        parsed_row["_indexable"] = indexable
        responses[row["url"]] = parsed_row

    if registry and set(responses) != set(registry):
        errors.append(diagnostic("DATA_REFERENCE_NOT_FOUND", "responses.csv"))

    hreflang_edges: list[dict[str, str]] = []
    hreflang_keys: set[tuple[str, str, str, str]] = set()
    for row in hreflang_rows:
        key = (
            row["source_url"],
            row["hreflang_code"],
            row["target_url"],
            row["annotation_method"],
        )
        if (
            any(not value for value in row.values())
            or row["annotation_method"] not in ANNOTATION_METHODS
            or not valid_test_url(row["source_url"])
            or not valid_test_url(row["target_url"])
        ):
            errors.append(diagnostic("DATA_VALUE_INVALID", "hreflang.csv"))
            continue
        if key in hreflang_keys:
            errors.append(diagnostic("DATA_DUPLICATE_KEY", "hreflang.csv"))
            continue
        if row["source_url"] not in registry or row["target_url"] not in registry:
            errors.append(
                diagnostic("DATA_REFERENCE_NOT_FOUND", "hreflang.csv")
            )
            continue
        source = registry[row["source_url"]]
        target = registry[row["target_url"]]
        if (
            not source["_hreflang_eligible"]
            or not target["_hreflang_eligible"]
            or row["hreflang_code"] != target["hreflang_code"]
            or row["annotation_method"] != source["annotation_method"]
        ):
            errors.append(diagnostic("DATA_VALUE_INVALID", "hreflang.csv"))
            continue
        hreflang_keys.add(key)
        hreflang_edges.append(dict(row))

    requests: list[dict[str, object]] = []
    request_ids: set[str] = set()
    for row in request_rows:
        status = parse_status(row["status"])
        if (
            any(not value for value in row.values())
            or status is None
            or not valid_test_url(row["url"])
            or not valid_test_url(row["final_url"])
        ):
            errors.append(diagnostic("DATA_VALUE_INVALID", "requests.csv"))
            continue
        if row["request_id"] in request_ids:
            errors.append(diagnostic("DATA_DUPLICATE_KEY", "requests.csv"))
            continue
        if row["url"] not in registry or row["final_url"] not in registry:
            errors.append(
                diagnostic("DATA_REFERENCE_NOT_FOUND", "requests.csv")
            )
            continue
        request_ids.add(row["request_id"])
        parsed_row = dict(row)
        parsed_row["_status"] = status
        requests.append(parsed_row)

    for url in sitemap_urls:
        if not valid_test_url(url):
            errors.append(diagnostic("DATA_VALUE_INVALID", "sitemap.txt"))
        elif url not in registry:
            errors.append(
                diagnostic("DATA_REFERENCE_NOT_FOUND", "sitemap.txt")
            )

    if errors:
        return None, sorted(set(errors))
    return (
        {
            "registry": registry,
            "responses": responses,
            "hreflang": hreflang_edges,
            "requests": requests,
            "sitemap": sitemap_urls,
        },
        [],
    )


def validate_fixture(directory: Path) -> list[str]:
    loaded, data_errors = load_fixture(directory)
    if loaded is None:
        return data_errors

    registry = loaded["registry"]
    responses = loaded["responses"]
    hreflang = loaded["hreflang"]
    requests = loaded["requests"]
    sitemap = loaded["sitemap"]
    assert isinstance(registry, dict)
    assert isinstance(responses, dict)
    assert isinstance(hreflang, list)
    assert isinstance(requests, list)
    assert isinstance(sitemap, list)

    diagnostics: list[str] = []

    def resource_eligible(url: str) -> bool:
        expected = registry[url]
        actual = responses[url]
        return bool(
            expected["_expected_status"] == 200
            and expected["_indexable"]
            and actual["_status"] == 200
            and actual["_indexable"]
            and actual["canonical_url"] == expected["canonical_url"]
        )

    def canonical_target_eligible(url: str) -> bool:
        expected = registry[url]
        actual = responses[url]
        return bool(
            resource_eligible(url)
            and expected["canonical_url"] == url
            and actual["canonical_url"] == url
        )

    for url, expected in registry.items():
        actual = responses[url]
        if actual["_status"] != expected["_expected_status"]:
            diagnostics.append(diagnostic("RESPONSE_STATUS_MISMATCH", url))
        if actual["_indexable"] != expected["_indexable"]:
            diagnostics.append(
                diagnostic("RESPONSE_INDEXABILITY_MISMATCH", url)
            )
        if actual["canonical_url"] != expected["canonical_url"]:
            diagnostics.append(
                diagnostic("CANONICAL_REGISTRY_MISMATCH", url)
            )
        canonical_url = str(expected["canonical_url"])
        if not canonical_target_eligible(canonical_url):
            diagnostics.append(
                diagnostic("CANONICAL_TARGET_INELIGIBLE", canonical_url)
            )
        if (
            not expected["_is_x_default"]
            and primary_language(str(actual["content_locale"]))
            != primary_language(str(expected["product_locale"]))
        ):
            diagnostics.append(
                diagnostic("CONTENT_LANGUAGE_MISMATCH", url)
            )

    edge_set = {
        (
            str(edge["source_url"]),
            str(edge["hreflang_code"]),
            str(edge["target_url"]),
        )
        for edge in hreflang
    }
    for url, row in registry.items():
        if not row["_hreflang_eligible"]:
            continue
        self_edge = (url, str(row["hreflang_code"]), url)
        if self_edge not in edge_set:
            diagnostics.append(diagnostic("HREFLANG_SELF_MISSING", url))

    for source_url, _, target_url in sorted(edge_set):
        source_code = str(registry[source_url]["hreflang_code"])
        reverse = (target_url, source_code, source_url)
        if reverse not in edge_set:
            diagnostics.append(
                diagnostic(
                    "HREFLANG_RETURN_MISSING",
                    f"{source_url}=>{target_url}",
                )
            )
        target = registry[target_url]
        target_canonical = str(target["canonical_url"])
        if not (
            resource_eligible(target_url)
            and canonical_target_eligible(target_canonical)
        ):
            diagnostics.append(
                diagnostic("HREFLANG_TARGET_INELIGIBLE", target_url)
            )

    sitemap_set = set(str(url) for url in sitemap)
    for url in sitemap_set:
        row = registry[url]
        if not (resource_eligible(url) and row["canonical_url"] == url):
            diagnostics.append(
                diagnostic("SITEMAP_URL_INELIGIBLE", url)
            )
    for url, row in registry.items():
        if (
            row["_expected_status"] == 200
            and row["_indexable"]
            and row["canonical_url"] == url
            and url not in sitemap_set
        ):
            diagnostics.append(diagnostic("SITEMAP_URL_MISSING", url))

    requests_by_cache_key: dict[str, list[dict[str, object]]] = defaultdict(
        list
    )
    for request in requests:
        source_url = str(request["url"])
        final_url = str(request["final_url"])
        source_locale = str(registry[source_url]["product_locale"])
        final_locale = str(registry[final_url]["product_locale"])
        if locale_key(source_locale) != locale_key(final_locale):
            diagnostics.append(
                diagnostic("LOCALE_REDIRECT_FORCED", source_url)
            )
        requests_by_cache_key[str(request["cache_key"])].append(request)

    for cache_key, observations in requests_by_cache_key.items():
        source_locales = {
            locale_key(str(registry[str(item["url"])]["product_locale"]))
            for item in observations
        }
        contaminated = any(
            locale_key(str(item["content_locale"]))
            != locale_key(
                str(registry[str(item["url"])]["product_locale"])
            )
            or locale_key(
                str(registry[str(item["final_url"])]["product_locale"])
            )
            != locale_key(
                str(registry[str(item["url"])]["product_locale"])
            )
            for item in observations
        )
        if len(source_locales) > 1 and contaminated:
            diagnostics.append(
                diagnostic("CACHE_LOCALE_COLLISION", cache_key)
            )

    return sorted(set(diagnostics))


def directory_snapshot(directory: Path) -> dict[str, bytes] | None:
    snapshot: dict[str, bytes] = {}
    if not directory.is_dir():
        return None
    for path in sorted(directory.rglob("*")):
        if path.is_symlink() or (not path.is_file() and not path.is_dir()):
            return None
        if path.is_file():
            snapshot[path.relative_to(directory).as_posix()] = path.read_bytes()
    return snapshot


def run_suite() -> int:
    broken = validate_fixture(FIXTURE_ROOT / "broken")
    fixed = validate_fixture(FIXTURE_ROOT / "fixed")
    rollback = validate_fixture(FIXTURE_ROOT / "rollback")
    broken_payload = render_diagnostics(broken)
    try:
        golden_payload = GOLDEN_PATH.read_bytes()
    except OSError:
        golden_payload = b""

    broken_ok = bool(
        broken_payload
        and broken_payload == golden_payload
        and not any(item.startswith("DATA_") for item in broken)
    )
    fixed_ok = not fixed
    rollback_ok = not rollback
    parity_ok = (
        directory_snapshot(FIXTURE_ROOT / "fixed")
        == directory_snapshot(FIXTURE_ROOT / "rollback")
        is not None
    )
    passed = broken_ok and fixed_ok and rollback_ok and parity_ok

    print(f"broken diagnostics: {'PASS' if broken_ok else 'FAIL'}")
    print(f"fixed diagnostics: {'PASS' if fixed_ok else 'FAIL'}")
    print(f"rollback diagnostics: {'PASS' if rollback_ok else 'FAIL'}")
    print(
        "rollback byte equivalence: "
        f"{'PASS' if parity_ok else 'FAIL'}"
    )
    print(f"verification: {'PASS' if passed else 'FAIL'}")
    return 0 if passed else 1


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Verify a single international SEO fixture, or run the complete "
            "broken/fixed/rollback suite when --fixture is omitted."
        )
    )
    parser.add_argument(
        "--fixture",
        choices=("broken", "fixed", "rollback"),
        help=(
            "Validate one fixture. Broken intentionally exits 1 with stable "
            "diagnostics; fixed and rollback succeed silently."
        ),
    )
    args = parser.parse_args()

    if args.fixture is None:
        return run_suite()
    diagnostics = validate_fixture(FIXTURE_ROOT / args.fixture)
    if diagnostics:
        sys.stdout.buffer.write(render_diagnostics(diagnostics))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
