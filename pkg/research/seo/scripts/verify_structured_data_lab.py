#!/usr/bin/env python3
"""Verify the deterministic structured-data evidence lab fixtures."""

from __future__ import annotations

import argparse
import csv
import io
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
LAB_ROOT = ROOT / "labs" / "structured-data"
FIXTURE_ROOT = Path(
    os.environ.get(
        "SEO_STRUCTURED_DATA_FIXTURE_ROOT",
        str(LAB_ROOT / "fixtures"),
    )
)
BROKEN_GOLDEN_PATH = LAB_ROOT / "expected" / "broken-diagnostics.txt"
FIXED_GOLDEN_PATH = LAB_ROOT / "expected" / "fixed-report.txt"

PAGE_FIELDS = ("page_id", "url", "jsonld", "rendered")
CLAIM_FIELDS = (
    "page_id",
    "expected_schema_status",
    "expected_google_eligibility",
    "expected_rendered_status",
)
MATRIX_FIELDS = ("dimension", "rule_id", "source_boundary", "automatic_gate")
EXPECTED_MATRIX = (
    {
        "dimension": "schema_org",
        "rule_id": "SCHEMA_PRODUCT_V1",
        "source_boundary": "Schema.org vocabulary subset",
        "automatic_gate": "required",
    },
    {
        "dimension": "google_product",
        "rule_id": "GOOGLE_PRODUCT_SNIPPET_V1",
        "source_boundary": "Google Product snippet required-property subset",
        "automatic_gate": "required",
    },
    {
        "dimension": "rendered_evidence",
        "rule_id": "RENDERED_PARITY_V1",
        "source_boundary": "visible page parity contract",
        "automatic_gate": "required",
    },
)
ALLOWED_CONTEXTS = {"https://schema.org", "https://schema.org/"}
ALLOWED_SCHEMA_KEYS = {
    "@context",
    "@type",
    "@id",
    "name",
    "image",
    "description",
    "offers",
    "brand",
    "sku",
    "url",
    "aggregateRating",
    "review",
}
ALLOWED_STATUS = {"PASS", "FAIL"}
ALLOWED_GOOGLE_STATUS = {"ELIGIBLE", "NOT_ELIGIBLE"}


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


def is_absolute_test_url(value: object) -> bool:
    if not isinstance(value, str):
        return False
    parsed = urlsplit(value)
    return (
        parsed.scheme == "https"
        and parsed.hostname is not None
        and parsed.hostname.endswith(".test")
        and bool(parsed.path)
        and not parsed.fragment
    )


def is_schema_url(value: object) -> bool:
    return isinstance(value, str) and value.startswith("https://schema.org/")


def nonempty_string(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def type_contains(value: object, expected: str) -> bool:
    if isinstance(value, str):
        return value == expected
    return isinstance(value, list) and expected in value


def parse_positive_number(value: object) -> float | None:
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        return None
    try:
        parsed = float(value)
    except (TypeError, ValueError):
        return None
    return parsed if parsed > 0 else None


def validate_image(value: object) -> bool:
    values = value if isinstance(value, list) else [value]
    return bool(values) and all(is_absolute_test_url(item) for item in values)


def validate_jsonld(page_id: str, jsonld: object) -> tuple[str, list[str]]:
    errors: list[str] = []
    if not isinstance(jsonld, dict):
        return "FAIL", [diagnostic("SCHEMA_INVALID", page_id)]
    unknown = set(jsonld) - ALLOWED_SCHEMA_KEYS
    for key in sorted(unknown):
        errors.append(diagnostic("SCHEMA_INVALID", f"{page_id}/{key}"))
    if jsonld.get("@context") not in ALLOWED_CONTEXTS:
        errors.append(diagnostic("SCHEMA_INVALID", f"{page_id}/@context"))
    if not type_contains(jsonld.get("@type"), "Product"):
        errors.append(diagnostic("SCHEMA_INVALID", f"{page_id}/@type"))
    if not nonempty_string(jsonld.get("name")):
        errors.append(diagnostic("SCHEMA_INVALID", f"{page_id}/name"))
    if "image" in jsonld and not validate_image(jsonld["image"]):
        errors.append(diagnostic("SCHEMA_INVALID", f"{page_id}/image"))
    if "description" in jsonld and not isinstance(jsonld["description"], str):
        errors.append(diagnostic("SCHEMA_INVALID", f"{page_id}/description"))

    if "offers" in jsonld:
        offers = jsonld["offers"]
        offer_values = offers if isinstance(offers, list) else [offers]
        if not offer_values or any(not isinstance(offer, dict) for offer in offer_values):
            errors.append(diagnostic("SCHEMA_INVALID", f"{page_id}/offers"))
        for index, offer in enumerate(offer_values):
            if not isinstance(offer, dict):
                continue
            subject = f"{page_id}/offers" if len(offer_values) == 1 else f"{page_id}/offers/{index}"
            if not type_contains(offer.get("@type"), "Offer") and not type_contains(
                offer.get("@type"), "AggregateOffer"
            ):
                errors.append(diagnostic("SCHEMA_INVALID", f"{subject}/@type"))
            if parse_positive_number(offer.get("price")) is None:
                errors.append(diagnostic("SCHEMA_INVALID", f"{subject}/price"))
            currency = offer.get("priceCurrency")
            if not isinstance(currency, str) or re.fullmatch(r"[A-Z]{3}", currency) is None:
                errors.append(diagnostic("SCHEMA_INVALID", f"{subject}/priceCurrency"))
            if "availability" in offer and not is_schema_url(offer["availability"]):
                errors.append(diagnostic("SCHEMA_INVALID", f"{subject}/availability"))

    return ("FAIL" if errors else "PASS"), sorted(set(errors))


def rendered_parity(page: dict[str, object]) -> str:
    jsonld = page["jsonld"]
    rendered = page["rendered"]
    if not isinstance(jsonld, dict) or not isinstance(rendered, dict):
        return "FAIL"
    if rendered.get("status") != 200 or rendered.get("indexable") is not True:
        return "FAIL"
    if rendered.get("name") != jsonld.get("name"):
        return "FAIL"
    if "image" in jsonld:
        image = jsonld["image"]
        expected_image = image[0] if isinstance(image, list) and image else image
        if rendered.get("image") != expected_image:
            return "FAIL"
    offers = jsonld.get("offers")
    if offers is None:
        return (
            "PASS"
            if rendered.get("price") == "NA" and rendered.get("priceCurrency") == "NA"
            else "FAIL"
        )
    offer = offers[0] if isinstance(offers, list) and offers else offers
    if not isinstance(offer, dict):
        return "FAIL"
    return (
        "PASS"
        if rendered.get("price") == str(offer.get("price"))
        and rendered.get("priceCurrency") == offer.get("priceCurrency")
        else "FAIL"
    )


def google_eligibility(page: dict[str, object], schema_status: str, rendered_status: str) -> str:
    if schema_status != "PASS" or rendered_status != "PASS":
        return "NOT_ELIGIBLE"
    jsonld = page["jsonld"]
    rendered = page["rendered"]
    if not isinstance(jsonld, dict) or not isinstance(rendered, dict):
        return "NOT_ELIGIBLE"
    has_product_signal = any(key in jsonld for key in ("offers", "review", "aggregateRating"))
    if not nonempty_string(jsonld.get("name")) or not has_product_signal:
        return "NOT_ELIGIBLE"
    if rendered.get("status") != 200 or rendered.get("indexable") is not True:
        return "NOT_ELIGIBLE"
    return "ELIGIBLE"


def load_fixture(directory: Path) -> tuple[dict[str, object] | None, list[str]]:
    errors: list[str] = []
    pages_path = directory / "pages.json"
    if not pages_path.is_file():
        errors.append(diagnostic("DATA_FILE_MISSING", "pages.json"))
        return None, errors
    try:
        payload = json.loads(pages_path.read_bytes().decode("utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        errors.append(diagnostic("DATA_JSON_INVALID", "pages.json"))
        return None, errors
    if not isinstance(payload, dict) or set(payload) != {"schema_version", "pages"}:
        errors.append(diagnostic("DATA_SCHEMA_INVALID", "pages.json"))
        return None, errors
    if payload.get("schema_version") != "structured_data_fixture_v1":
        errors.append(diagnostic("DATA_VERSION_INVALID", "pages.json"))
    pages_value = payload.get("pages")
    if not isinstance(pages_value, list) or not pages_value:
        errors.append(diagnostic("DATA_REQUIRED_EMPTY", "pages.json/pages"))
        pages_value = []

    pages: list[dict[str, object]] = []
    page_ids: set[str] = set()
    for raw_page in pages_value:
        if not isinstance(raw_page, dict) or set(raw_page) != set(PAGE_FIELDS):
            errors.append(diagnostic("DATA_SCHEMA_INVALID", "pages.json/pages"))
            continue
        page_id = raw_page.get("page_id")
        subject = str(page_id) if page_id else "<empty>"
        if not nonempty_string(page_id):
            errors.append(diagnostic("DATA_REQUIRED_EMPTY", "pages.json/page_id"))
        elif page_id in page_ids:
            errors.append(diagnostic("DATA_DUPLICATE_KEY", f"pages.json/{page_id}"))
        page_ids.add(str(page_id))
        if not is_absolute_test_url(raw_page.get("url")):
            errors.append(diagnostic("DATA_URL_INVALID", subject))
        if not isinstance(raw_page.get("rendered"), dict):
            errors.append(diagnostic("DATA_SCHEMA_INVALID", f"{subject}/rendered"))
        pages.append(raw_page)

    claims = read_csv(directory, "claims.csv", CLAIM_FIELDS, errors)
    matrix = read_csv(directory, "validator-matrix.csv", MATRIX_FIELDS, errors)
    claim_map: dict[str, dict[str, str]] = {}
    for row in claims:
        page_id = row["page_id"]
        if not page_id or page_id in claim_map:
            errors.append(diagnostic("DATA_DUPLICATE_KEY", f"claims.csv/{page_id}"))
        claim_map[page_id] = row
        if row["expected_schema_status"] not in ALLOWED_STATUS:
            errors.append(diagnostic("DATA_ENUM_INVALID", f"claims.csv/{page_id}/expected_schema_status"))
        if row["expected_google_eligibility"] not in ALLOWED_GOOGLE_STATUS:
            errors.append(diagnostic("DATA_ENUM_INVALID", f"claims.csv/{page_id}/expected_google_eligibility"))
        if row["expected_rendered_status"] not in ALLOWED_STATUS:
            errors.append(diagnostic("DATA_ENUM_INVALID", f"claims.csv/{page_id}/expected_rendered_status"))
    if set(claim_map) != page_ids:
        for page_id in sorted(page_ids - set(claim_map)):
            errors.append(diagnostic("CLAIM_MISSING", page_id))
        for page_id in sorted(set(claim_map) - page_ids):
            errors.append(diagnostic("CLAIM_UNKNOWN_PAGE", page_id))

    if tuple(matrix) != EXPECTED_MATRIX:
        errors.append(diagnostic("MATRIX_CONTRACT_INVALID", "validator-matrix.csv"))
    if errors:
        return None, sorted(set(errors))
    return {"pages": pages, "claims": claim_map}, []


def validate_fixture(data: dict[str, object]) -> tuple[list[str], str]:
    pages = data["pages"]
    claims = data["claims"]
    assert isinstance(pages, list)
    assert isinstance(claims, dict)
    errors: list[str] = []
    report_lines = [
        "schema_version=structured_data_fixture_v1",
        "fixture_contract=last_known_good",
        f"page_count={len(pages)}",
    ]
    for page in sorted(pages, key=lambda item: str(item["page_id"])):
        page_id = str(page["page_id"])
        schema_status, schema_errors = validate_jsonld(page_id, page["jsonld"])
        errors.extend(schema_errors)
        rendered_status = rendered_parity(page)
        google_status = google_eligibility(page, schema_status, rendered_status)
        claim = claims[page_id]
        if claim["expected_schema_status"] != schema_status:
            errors.append(diagnostic("SCHEMA_STATUS_MISMATCH", page_id))
        if claim["expected_google_eligibility"] != google_status:
            errors.append(diagnostic("GOOGLE_ELIGIBILITY_MISMATCH", page_id))
        if claim["expected_rendered_status"] != rendered_status:
            errors.append(diagnostic("RENDERED_PARITY_MISMATCH", page_id))
        report_lines.append(
            f"page={page_id}|schema={schema_status}|google={google_status}|rendered={rendered_status}"
        )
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
    expected_report = read_bytes(FIXED_GOLDEN_PATH)
    actual_report = report.encode("utf-8")
    if actual_report != expected_report:
        return render_diagnostics([diagnostic("REPORT_GOLDEN_MISMATCH", fixture_name)]), 1
    if fixture_name == "rollback":
        fixed = FIXTURE_ROOT / "fixed"
        rollback = FIXTURE_ROOT / "rollback"
        filenames = ("pages.json", "claims.csv", "validator-matrix.csv")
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
        read_bytes(fixed / name) == read_bytes(rollback / name)
        for name in ("pages.json", "claims.csv", "validator-matrix.csv")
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
