#!/usr/bin/env python3
"""Verify deterministic SEO measurement teaching fixtures."""

from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import io
import math
import re
import sys
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path
from statistics import NormalDist, mean, stdev


ROOT = Path(__file__).resolve().parents[1]
LAB_ROOT = ROOT / "labs" / "seo-measurement"
FIXTURE_ROOT = LAB_ROOT / "fixtures"
BROKEN_GOLDEN_PATH = LAB_ROOT / "expected" / "broken-diagnostics.txt"
FIXED_GOLDEN_PATH = LAB_ROOT / "expected" / "fixed-report.txt"
BUNDLE_TEMPLATE_PATH = LAB_ROOT / "templates" / "evidence-bundle.md"
BUNDLE_EXAMPLE_PATH = (
    LAB_ROOT / "templates" / "evidence-bundle-example.md"
)
BUNDLE_GOLDEN_PATH = (
    LAB_ROOT / "expected" / "blank-bundle-diagnostics.txt"
)
FIXTURE_SCHEMA_VERSION = "seo_measurement_fixture_v1"

EXPERIMENT_FIELDS = (
    "experiment_id",
    "design_version",
    "eligibility_as_of",
    "assignment_at",
    "window_start",
    "window_end",
    "assignment_unit",
    "observation_unit",
    "analysis_unit",
    "inference_unit",
    "randomization_method",
    "assignment_seed",
    "allocation_ratio",
    "roster_sha256",
    "assignment_sha256",
    "control_version",
    "treatment_version",
    "primary_metric",
    "estimand",
    "weighting",
    "confidence_method",
    "confidence_level",
    "power",
    "planned_pair_sd",
    "mde_method",
    "minimum_useful_effect",
    "harm_floor",
    "min_treatment_exposure_rate",
    "max_primary_missing_rate",
    "missing_policy",
    "interference_policy",
    "decision_rule",
    "next_wave_max_pairs",
    "multiplicity_method",
    "secondary_fdr_q",
)
CLUSTER_FIELDS = (
    "experiment_id",
    "cluster_id",
    "pair_id",
    "eligible",
    "exclusion_reason",
    "assigned_arm",
    "assignment_probability",
    "assignment_digest",
    "eligible_pages_at_assignment",
    "baseline_clicks",
    "baseline_impressions",
)
EXPOSURE_FIELDS = (
    "experiment_id",
    "cluster_id",
    "deployed_arm",
    "deployed_version",
    "deployment_status",
    "crawler_exposure_status",
    "first_exposure_date",
    "exposed_pages",
)
OUTCOME_FIELDS = (
    "experiment_id",
    "cluster_id",
    "window_start",
    "window_end",
    "clicks",
    "clicks_status",
    "impressions",
    "impressions_status",
    "known_brand_clicks",
    "known_nonbrand_clicks",
    "unknown_query_clicks",
    "query_classification_status",
    "critical_guardrail_events",
)
CLAIM_FIELDS = (
    "claim_id",
    "evidence_basis",
    "report_status",
    "decision_eligible",
    "limitation",
)
HYPOTHESIS_FIELDS = (
    "hypothesis_id",
    "family_id",
    "p_value",
    "role",
    "planned",
    "decision_use",
)
REQUIRED_FILES = (
    "experiment.csv",
    "clusters.csv",
    "exposures.csv",
    "outcomes.csv",
    "claims.csv",
    "hypotheses.csv",
)

EXPECTED_CLAIM_CONTRACT = {
    "sample_itt_clicks_per_eligible_page": (
        "matched_assignment_complete_counts",
        "ASSUMPTION_CONDITIONAL",
        True,
        (
            "pair_independence_randomization_exchangeability_"
            "and_student_t_model_assumed"
        ),
    ),
    "aggregate_ctr": (
        "observed_clicks_and_impressions",
        "DESCRIPTIVE_ONLY",
        False,
        "post_assignment_denominator",
    ),
    "exposure_conditioned_effect": (
        "post_assignment_exposure_status",
        "NOT_IDENTIFIABLE",
        False,
        "post_assignment_selection_without_iv_assumptions",
    ),
    "nonbrand_clicks": (
        "known_and_unknown_query_buckets",
        "PARTIALLY_IDENTIFIED",
        False,
        (
            "arm_ratio_of_sums_bounds_are_descriptive_and_not_"
            "the_primary_equal_pair_estimand"
        ),
    ),
    "total_incremental_profit": (
        "no_business_outcome",
        "NOT_IDENTIFIABLE",
        False,
        "outcome_not_observed",
    ),
    "global_transportability": (
        "synthetic_sample_only",
        "NOT_IDENTIFIABLE",
        False,
        "external_population_not_observed",
    ),
}
T_CRITICAL_975 = {
    # NIST rounds this df=5 value to 2.571.
    5: 2.570581835636305,
}

BUNDLE_SECTIONS = {
    "Decision identity": (
        "Bundle schema version",
        "Evidence mode",
        "Experiment ID",
        "Design version",
        "Decision owner",
        "Fixture contract",
        "Schema version",
        "Analysis snapshot hash",
        "Experiment contract hash",
        "Assignment manifest hash",
        "Analysis window",
    ),
    "Pre-assignment contract": (
        "Frozen eligibility timestamp",
        "Assignment unit",
        "Analysis／inference unit",
        "Estimand and weights",
        "Primary metric",
        "Minimum useful effect",
        "Harm floor",
        "MDE method and assumptions",
        "Maximum next-wave pairs",
    ),
    "Automated evidence": (
        "Broken diagnostics exact match",
        "Fixed analysis exact match",
        "Rollback snapshot parity",
        "Assignment replay",
        "Missingness gate",
        "Exposure gate",
        "Ratio／CI／MDE answer-key parity",
        "Query bounds",
        "Multiple-testing family",
    ),
    "Identification assumptions": (
        "Cross-cluster interference assessment",
        "Treatment-version fidelity",
        "Assignment integrity",
        "Missing-data mechanism",
        "Exposure is descriptive only",
        "Production data source completeness",
    ),
    "Manual and live evidence": (
        "Production deployment history",
        "Append-only assignment／outcome／decision location",
        "Crawler exposure observation",
        "Search-system observation",
        "Guardrail review",
        "Query classification coverage",
        "Concurrent events",
    ),
    "Decision": (
        "Computed synthetic decision",
        "Production decision",
        "Evidence supporting the production decision",
        "Unresolved limitations",
        "Owner and timestamp",
    ),
    "Rollback drill": (
        "Synthetic last-known-good snapshot restored",
        "Deployment artifact restored",
        "Production history preserved append-only",
        "Post-rollback exposure observation",
        "Treatment rollback remains unproven unless live evidence is attached",
    ),
}

BUNDLE_PROVENANCE_FIELDS = {
    "Automated evidence": {
        field: "automated_fixture"
        for field in BUNDLE_SECTIONS["Automated evidence"]
    },
    "Identification assumptions": {
        field: (
            "automated_fixture"
            if field == "Exposure is descriptive only"
            else None
        )
        for field in BUNDLE_SECTIONS["Identification assumptions"]
    },
    "Manual and live evidence": {
        "Production deployment history": "live_observation",
        "Append-only assignment／outcome／decision location": "manual_review",
        "Crawler exposure observation": "live_observation",
        "Search-system observation": "live_observation",
        "Guardrail review": "manual_review",
        "Query classification coverage": "live_observation",
        "Concurrent events": "manual_review",
    },
    "Rollback drill": {
        "Synthetic last-known-good snapshot restored": "automated_fixture",
        "Deployment artifact restored": "live_observation",
        "Production history preserved append-only": "manual_review",
        "Post-rollback exposure observation": "live_observation",
        (
            "Treatment rollback remains unproven unless live evidence "
            "is attached"
        ): "manual_review",
    },
}

BUNDLE_AUTOMATED_ARTIFACTS = {
    "Broken diagnostics exact match": (
        "labs/seo-measurement/expected/broken-diagnostics.txt",
        "1",
    ),
    "Fixed analysis exact match": (
        "labs/seo-measurement/expected/fixed-report.txt",
        "0",
    ),
    "Rollback snapshot parity": (
        "labs/seo-measurement/fixtures/rollback",
        "0",
    ),
    "Assignment replay": (
        "labs/seo-measurement/expected/fixed-report.txt",
        "0",
    ),
    "Missingness gate": (
        "labs/seo-measurement/expected/fixed-report.txt",
        "0",
    ),
    "Exposure gate": (
        "labs/seo-measurement/expected/fixed-report.txt",
        "0",
    ),
    "Ratio／CI／MDE answer-key parity": (
        "labs/seo-measurement/expected/fixed-report.txt",
        "0",
    ),
    "Query bounds": (
        "labs/seo-measurement/expected/fixed-report.txt",
        "0",
    ),
    "Multiple-testing family": (
        "labs/seo-measurement/expected/fixed-report.txt",
        "0",
    ),
    "Synthetic last-known-good snapshot restored": (
        "labs/seo-measurement/fixtures/rollback",
        "0",
    ),
    "Exposure is descriptive only": (
        "labs/seo-measurement/expected/fixed-report.txt",
        "0",
    ),
}

BUNDLE_REQUIRED_ASSUMPTIONS = frozenset(
    {
        "Cross-cluster interference assessment",
        "Treatment-version fidelity",
        "Assignment integrity",
        "Missing-data mechanism",
        "Production data source completeness",
    }
)
BUNDLE_PROVENANCE_KEYS = frozenset(
    {"source", "evidence", "sha256", "at", "owner", "exit", "reason"}
)
BUNDLE_PLACEHOLDER_RE = re.compile(
    r"(?i)(?:\b(?:TODO|TBD|FIXME|UNSET|UNKNOWN)\b|<[^>]+>)"
)
BUNDLE_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


def diagnostic(code: str, subject: str) -> str:
    """Build a stable diagnostic with an unambiguous delimiter."""
    clean_subject = subject.replace("\n", " ").replace("\r", " ")
    return f"{code}|{clean_subject.replace('|', '/')}"


def render_lines(lines: list[str]) -> bytes:
    """Render stable terminal-LF text."""
    if not lines:
        return b""
    return ("\n".join(lines) + "\n").encode("utf-8")


def render_diagnostics(diagnostics: list[str]) -> bytes:
    """Render sorted unique diagnostics."""
    return render_lines(sorted(set(diagnostics)))


def parse_bool(value: str) -> bool | None:
    if value == "true":
        return True
    if value == "false":
        return False
    return None


def parse_int(value: str, *, minimum: int = 0) -> int | None:
    try:
        result = int(value)
    except ValueError:
        return None
    return result if result >= minimum else None


def parse_float(
    value: str,
    *,
    minimum: float | None = None,
    maximum: float | None = None,
) -> float | None:
    try:
        result = float(value)
    except ValueError:
        return None
    if not math.isfinite(result):
        return None
    if minimum is not None and result < minimum:
        return None
    if maximum is not None and result > maximum:
        return None
    return result


def canonical_fixture_snapshot_hash(directory: Path) -> str:
    """Hash six sorted relative filenames and their exact length-framed bytes."""
    hasher = hashlib.sha256()
    for filename in sorted(REQUIRED_FILES):
        name = filename.encode("utf-8")
        content = (directory / filename).read_bytes()
        hasher.update(len(name).to_bytes(8, "big"))
        hasher.update(name)
        hasher.update(len(content).to_bytes(8, "big"))
        hasher.update(content)
    return hasher.hexdigest()


def read_csv(
    directory: Path,
    filename: str,
    expected_fields: tuple[str, ...],
    errors: list[str],
) -> list[dict[str, str]]:
    """Read one exact-header UTF-8 CSV, failing closed."""
    path = directory / filename
    if not path.is_file():
        errors.append(diagnostic("DATA_FILE_MISSING", filename))
        return []
    try:
        text = path.read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError):
        errors.append(diagnostic("DATA_ENCODING_INVALID", filename))
        return []
    if "\x00" in text:
        errors.append(diagnostic("DATA_ENCODING_INVALID", filename))
        return []
    if not text.strip():
        errors.append(diagnostic("DATA_EMPTY_FILE", filename))
        return []

    try:
        reader = csv.DictReader(io.StringIO(text, newline=""))
        fieldnames = tuple(reader.fieldnames or ())
        rows = list(reader)
    except csv.Error:
        errors.append(diagnostic("DATA_CSV_INVALID", filename))
        return []
    if fieldnames != expected_fields:
        errors.append(diagnostic("DATA_SCHEMA_INVALID", filename))
        return []
    if not rows:
        errors.append(diagnostic("DATA_EMPTY_FILE", filename))
        return []
    if any(
        None in row
        or any(value is None for value in row.values())
        for row in rows
    ):
        errors.append(diagnostic("DATA_SCHEMA_INVALID", filename))
        return []
    return rows


def load_fixture(
    directory: Path,
) -> tuple[dict[str, object] | None, list[str]]:
    """Parse and type-check a complete fixture before semantic validation."""
    if not directory.is_dir():
        return None, [diagnostic("DATA_SCHEMA_INVALID", "fixture-files")]
    try:
        entries = list(directory.iterdir())
    except OSError:
        return None, [diagnostic("DATA_SCHEMA_INVALID", "fixture-files")]
    if (
        any(path.is_symlink() or not path.is_file() for path in entries)
        or {path.name for path in entries} != set(REQUIRED_FILES)
    ):
        return None, [diagnostic("DATA_SCHEMA_INVALID", "fixture-files")]
    try:
        fixture_sha256 = canonical_fixture_snapshot_hash(directory)
    except OSError:
        return None, [
            diagnostic("DATA_FILE_READ_ERROR", "fixture-files")
        ]

    errors: list[str] = []
    experiment_rows = read_csv(
        directory, "experiment.csv", EXPERIMENT_FIELDS, errors
    )
    cluster_rows = read_csv(
        directory, "clusters.csv", CLUSTER_FIELDS, errors
    )
    exposure_rows = read_csv(
        directory, "exposures.csv", EXPOSURE_FIELDS, errors
    )
    outcome_rows = read_csv(
        directory, "outcomes.csv", OUTCOME_FIELDS, errors
    )
    claim_rows = read_csv(directory, "claims.csv", CLAIM_FIELDS, errors)
    hypothesis_rows = read_csv(
        directory, "hypotheses.csv", HYPOTHESIS_FIELDS, errors
    )
    if errors:
        return None, sorted(set(errors))
    if len(experiment_rows) != 1:
        return None, [diagnostic("DATA_ROW_COUNT_INVALID", "experiment.csv")]

    raw_experiment = experiment_rows[0]
    try:
        eligibility_date = date.fromisoformat(
            raw_experiment["eligibility_as_of"]
        )
        assignment_time = datetime.fromisoformat(
            raw_experiment["assignment_at"].replace("Z", "+00:00")
        )
        window_start_date = date.fromisoformat(
            raw_experiment["window_start"]
        )
        window_end_date = date.fromisoformat(raw_experiment["window_end"])
    except ValueError:
        return None, [diagnostic("DATA_VALUE_INVALID", "experiment.csv")]
    confidence_level = parse_float(
        raw_experiment["confidence_level"], minimum=0.0, maximum=1.0
    )
    power = parse_float(
        raw_experiment["power"], minimum=0.0, maximum=1.0
    )
    planned_pair_sd = parse_float(
        raw_experiment["planned_pair_sd"], minimum=0.0
    )
    minimum_useful_effect = parse_float(
        raw_experiment["minimum_useful_effect"]
    )
    harm_floor = parse_float(raw_experiment["harm_floor"])
    min_exposure_rate = parse_float(
        raw_experiment["min_treatment_exposure_rate"],
        minimum=0.0,
        maximum=1.0,
    )
    max_missing_rate = parse_float(
        raw_experiment["max_primary_missing_rate"],
        minimum=0.0,
        maximum=1.0,
    )
    max_pairs = parse_int(
        raw_experiment["next_wave_max_pairs"], minimum=1
    )
    secondary_fdr_q = parse_float(
        raw_experiment["secondary_fdr_q"],
        minimum=0.0,
        maximum=1.0,
    )
    if (
        any(not value for value in raw_experiment.values())
        or confidence_level is None
        or confidence_level <= 0.0
        or confidence_level >= 1.0
        or power is None
        or power <= 0.5
        or power >= 1.0
        or planned_pair_sd is None
        or planned_pair_sd <= 0.0
        or minimum_useful_effect is None
        or harm_floor is None
        or min_exposure_rate is None
        or max_missing_rate is None
        or max_pairs is None
        or secondary_fdr_q is None
        or secondary_fdr_q <= 0.0
        or assignment_time.tzinfo is None
    ):
        return None, [diagnostic("DATA_VALUE_INVALID", "experiment.csv")]

    experiment: dict[str, object] = dict(raw_experiment)
    experiment.update(
        {
            "_confidence_level": confidence_level,
            "_power": power,
            "_planned_pair_sd": planned_pair_sd,
            "_minimum_useful_effect": minimum_useful_effect,
            "_harm_floor": harm_floor,
            "_min_exposure_rate": min_exposure_rate,
            "_max_missing_rate": max_missing_rate,
            "_max_pairs": max_pairs,
            "_secondary_fdr_q": secondary_fdr_q,
            "_eligibility_date": eligibility_date,
            "_assignment_time": assignment_time,
            "_window_start_date": window_start_date,
            "_window_end_date": window_end_date,
        }
    )
    experiment_id = raw_experiment["experiment_id"]

    clusters: dict[str, dict[str, object]] = {}
    for row in cluster_rows:
        eligible = parse_bool(row["eligible"])
        pages = parse_int(row["eligible_pages_at_assignment"], minimum=1)
        baseline_clicks = parse_int(row["baseline_clicks"])
        baseline_impressions = parse_int(row["baseline_impressions"], minimum=1)
        probability: float | None
        if row["assignment_probability"] == "NA":
            probability = None
        else:
            probability = parse_float(
                row["assignment_probability"], minimum=0.0, maximum=1.0
            )
        if (
            any(not value for value in row.values())
            or row["experiment_id"] != experiment_id
            or eligible is None
            or pages is None
            or baseline_clicks is None
            or baseline_impressions is None
            or baseline_clicks > baseline_impressions
            or (
                row["assignment_probability"] != "NA"
                and probability is None
            )
        ):
            errors.append(diagnostic("DATA_VALUE_INVALID", "clusters.csv"))
            continue
        if row["cluster_id"] in clusters:
            errors.append(diagnostic("DATA_DUPLICATE_KEY", "clusters.csv"))
            continue
        parsed: dict[str, object] = dict(row)
        parsed.update(
            {
                "_eligible": eligible,
                "_pages": pages,
                "_baseline_clicks": baseline_clicks,
                "_baseline_impressions": baseline_impressions,
                "_probability": probability,
            }
        )
        clusters[row["cluster_id"]] = parsed

    eligible_ids = {
        cluster_id
        for cluster_id, row in clusters.items()
        if row["_eligible"]
    }

    exposures: dict[str, dict[str, object]] = {}
    for row in exposure_rows:
        exposed_pages = parse_int(row["exposed_pages"])
        first_exposure_date: date | None = None
        if row["crawler_exposure_status"] == "observed":
            try:
                first_exposure_date = date.fromisoformat(
                    row["first_exposure_date"]
                )
            except ValueError:
                errors.append(
                    diagnostic("DATA_VALUE_INVALID", "exposures.csv")
                )
                continue
        if (
            any(not value for value in row.values())
            or row["experiment_id"] != experiment_id
            or exposed_pages is None
            or row["cluster_id"] not in eligible_ids
            or row["deployed_arm"] not in {"control", "treatment"}
            or row["deployment_status"] != "as_assigned"
            or row["crawler_exposure_status"]
            not in {"observed", "not_observed"}
            or (
                row["crawler_exposure_status"] == "observed"
                and (
                    row["first_exposure_date"] == "NA"
                    or exposed_pages == 0
                )
            )
            or (
                row["crawler_exposure_status"] == "not_observed"
                and (
                    row["first_exposure_date"] != "NA"
                    or exposed_pages != 0
                )
            )
        ):
            errors.append(diagnostic("DATA_VALUE_INVALID", "exposures.csv"))
            continue
        if row["cluster_id"] in exposures:
            errors.append(diagnostic("DATA_DUPLICATE_KEY", "exposures.csv"))
            continue
        parsed = dict(row)
        parsed["_exposed_pages"] = exposed_pages
        parsed["_first_exposure_date"] = first_exposure_date
        exposures[row["cluster_id"]] = parsed

    outcomes: dict[str, dict[str, object]] = {}
    for row in outcome_rows:
        clicks: int | None = None
        missing_clicks_raw: int | None = None
        if row["clicks_status"] == "observed":
            clicks = parse_int(row["clicks"])
            if clicks is None:
                errors.append(
                    diagnostic("DATA_VALUE_INVALID", "outcomes.csv")
                )
                continue
        elif row["clicks_status"] == "missing":
            if row["clicks"] != "NA":
                missing_clicks_raw = parse_int(row["clicks"])
                if missing_clicks_raw is None:
                    errors.append(
                        diagnostic("DATA_VALUE_INVALID", "outcomes.csv")
                    )
                    continue
        else:
            errors.append(diagnostic("DATA_VALUE_INVALID", "outcomes.csv"))
            continue

        impressions: int | None = None
        if row["impressions_status"] == "observed":
            impressions = parse_int(row["impressions"])
            if impressions is None:
                errors.append(
                    diagnostic("DATA_VALUE_INVALID", "outcomes.csv")
                )
                continue
        elif not (
            row["impressions_status"] == "missing"
            and row["impressions"] == "NA"
        ):
            errors.append(diagnostic("DATA_VALUE_INVALID", "outcomes.csv"))
            continue

        query_counts: dict[str, int | None] = {}
        for field in (
            "known_brand_clicks",
            "known_nonbrand_clicks",
            "unknown_query_clicks",
        ):
            query_counts[field] = (
                None if row[field] == "NA" else parse_int(row[field])
            )
        query_status_valid = bool(
            (
                row["query_classification_status"] == "partial"
                and all(value is not None for value in query_counts.values())
            )
            or (
                row["query_classification_status"] == "not_available"
                and all(value is None for value in query_counts.values())
            )
        )
        guardrail_events = parse_int(row["critical_guardrail_events"])
        if (
            any(not value for value in row.values())
            or row["experiment_id"] != experiment_id
            or row["cluster_id"] not in eligible_ids
            or row["window_start"] != raw_experiment["window_start"]
            or row["window_end"] != raw_experiment["window_end"]
            or guardrail_events is None
            or not query_status_valid
        ):
            errors.append(diagnostic("DATA_VALUE_INVALID", "outcomes.csv"))
            continue
        if row["cluster_id"] in outcomes:
            errors.append(diagnostic("DATA_DUPLICATE_KEY", "outcomes.csv"))
            continue
        parsed = dict(row)
        parsed.update(
            {
                "_clicks": clicks,
                "_missing_clicks_raw": missing_clicks_raw,
                "_impressions": impressions,
                "_known_brand": query_counts["known_brand_clicks"],
                "_known_nonbrand": query_counts["known_nonbrand_clicks"],
                "_unknown_query": query_counts["unknown_query_clicks"],
                "_guardrail_events": guardrail_events,
            }
        )
        outcomes[row["cluster_id"]] = parsed

    claims: dict[str, dict[str, object]] = {}
    for row in claim_rows:
        decision_eligible = parse_bool(row["decision_eligible"])
        if (
            any(not value for value in row.values())
            or decision_eligible is None
            or row["claim_id"] in claims
        ):
            errors.append(diagnostic("DATA_VALUE_INVALID", "claims.csv"))
            continue
        parsed = dict(row)
        parsed["_decision_eligible"] = decision_eligible
        claims[row["claim_id"]] = parsed

    hypotheses: dict[str, dict[str, object]] = {}
    for row in hypothesis_rows:
        p_value = parse_float(row["p_value"], minimum=0.0, maximum=1.0)
        planned = parse_bool(row["planned"])
        if (
            any(not value for value in row.values())
            or p_value is None
            or planned is None
            or row["hypothesis_id"] in hypotheses
        ):
            errors.append(
                diagnostic("DATA_VALUE_INVALID", "hypotheses.csv")
            )
            continue
        parsed = dict(row)
        parsed["_p_value"] = p_value
        parsed["_planned"] = planned
        hypotheses[row["hypothesis_id"]] = parsed

    if not errors:
        if clusters and set(exposures) != eligible_ids:
            errors.append(
                diagnostic("DATA_REFERENCE_NOT_FOUND", "exposures.csv")
            )
        if clusters and set(outcomes) != eligible_ids:
            errors.append(
                diagnostic("DATA_REFERENCE_NOT_FOUND", "outcomes.csv")
            )
    if errors:
        return None, sorted(set(errors))
    return (
        {
            "experiment": experiment,
            "clusters": clusters,
            "exposures": exposures,
            "outcomes": outcomes,
            "claims": claims,
            "hypotheses": hypotheses,
            "fixture_sha256": fixture_sha256,
        },
        [],
    )


def expected_assignment(
    experiment_id: str,
    assignment_seed: str,
    pair_id: str,
    cluster_ids: list[str],
) -> tuple[dict[str, str], dict[str, str]]:
    """Replay the matched-pair SHA-256 rank assignment."""
    digests = {
        cluster_id: hashlib.sha256(
            (
                f"{experiment_id}|{assignment_seed}|"
                f"{pair_id}|{cluster_id}"
            ).encode("utf-8")
        ).hexdigest()
        for cluster_id in cluster_ids
    }
    ordered = sorted(cluster_ids, key=lambda item: (digests[item], item))
    arms = {ordered[0]: "control", ordered[1]: "treatment"}
    return arms, digests


def canonical_experiment_hash(experiment: dict[str, object]) -> str:
    """Hash the exact experiment header and row in canonical CSV form."""
    buffer = io.StringIO(newline="")
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(EXPERIMENT_FIELDS)
    writer.writerow(
        [str(experiment[field]) for field in EXPERIMENT_FIELDS]
    )
    return hashlib.sha256(buffer.getvalue().encode("utf-8")).hexdigest()


def canonical_roster_hash(
    clusters: dict[str, dict[str, object]],
) -> str:
    """Hash every eligible and excluded pre-assignment roster row."""
    lines = [
        (
            "cluster_id,pair_id,eligible,exclusion_reason,"
            "eligible_pages_at_assignment,baseline_clicks,"
            "baseline_impressions"
        )
    ]
    for cluster_id, row in sorted(clusters.items()):
        lines.append(
            ",".join(
                (
                    cluster_id,
                    str(row["pair_id"]),
                    str(row["eligible"]),
                    str(row["exclusion_reason"]),
                    str(row["eligible_pages_at_assignment"]),
                    str(row["baseline_clicks"]),
                    str(row["baseline_impressions"]),
                )
            )
        )
    payload = ("\n".join(lines) + "\n").encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def canonical_assignment_hash(
    eligible: dict[str, dict[str, object]],
) -> str:
    """Hash the exact replayable assignment manifest in sorted order."""
    lines = [
        (
            "cluster_id,pair_id,assigned_arm,assignment_probability,"
            "assignment_digest"
        )
    ]
    for cluster_id, row in sorted(eligible.items()):
        lines.append(
            ",".join(
                (
                    cluster_id,
                    str(row["pair_id"]),
                    str(row["assigned_arm"]),
                    str(row["assignment_probability"]),
                    str(row["assignment_digest"]),
                )
            )
        )
    payload = ("\n".join(lines) + "\n").encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def semantic_diagnostics(loaded: dict[str, object]) -> list[str]:
    """Validate independent design roots without deriving cascade errors."""
    experiment = loaded["experiment"]
    clusters = loaded["clusters"]
    exposures = loaded["exposures"]
    outcomes = loaded["outcomes"]
    claims = loaded["claims"]
    hypotheses = loaded["hypotheses"]
    assert isinstance(experiment, dict)
    assert isinstance(clusters, dict)
    assert isinstance(exposures, dict)
    assert isinstance(outcomes, dict)
    assert isinstance(claims, dict)
    assert isinstance(hypotheses, dict)

    diagnostics: list[str] = []
    experiment_id = str(experiment["experiment_id"])

    timeline_valid = bool(
        experiment["_eligibility_date"]
        < experiment["_assignment_time"].date()
        <= experiment["_window_start_date"]
        <= experiment["_window_end_date"]
    )
    if not timeline_valid:
        diagnostics.append(diagnostic("TIMELINE_INVALID", experiment_id))

    if experiment["assignment_unit"] != "hreflang_family":
        diagnostics.append(
            diagnostic("ASSIGNMENT_UNIT_MISMATCH", experiment_id)
        )
    if experiment["allocation_ratio"] != "1:1":
        diagnostics.append(
            diagnostic("ASSIGNMENT_ALLOCATION_INVALID", experiment_id)
        )
    if experiment["control_version"] == experiment["treatment_version"]:
        diagnostics.append(
            diagnostic("TREATMENT_VERSION_COLLISION", experiment_id)
        )
    if experiment["observation_unit"] != "cluster_window":
        diagnostics.append(
            diagnostic("OBSERVATION_UNIT_MISMATCH", experiment_id)
        )
    if experiment["analysis_unit"] != "matched_pair_difference":
        diagnostics.append(
            diagnostic("ANALYSIS_UNIT_MISMATCH", experiment_id)
        )
    if experiment["inference_unit"] != "matched_pair":
        diagnostics.append(
            diagnostic("INFERENCE_UNIT_MISMATCH", experiment_id)
        )
    if (
        experiment["randomization_method"]
        != "matched_pair_sha256_rank_v1"
    ):
        diagnostics.append(
            diagnostic("ASSIGNMENT_METHOD_INVALID", experiment_id)
        )
    if experiment["estimand"] != "eligible_cluster_calendar_window_itt":
        diagnostics.append(
            diagnostic("ESTIMAND_POST_TREATMENT_SELECTION", experiment_id)
        )
    if experiment["weighting"] != "equal_pair":
        diagnostics.append(
            diagnostic("ESTIMAND_WEIGHTING_MISMATCH", experiment_id)
        )
    if experiment["primary_metric"] != "clicks_per_eligible_page":
        diagnostics.append(
            diagnostic("PRIMARY_METRIC_MISMATCH", experiment_id)
        )
    if experiment["confidence_method"] != "paired_student_t_v1":
        diagnostics.append(
            diagnostic("CONFIDENCE_METHOD_INVALID", experiment_id)
        )
    if experiment["_confidence_level"] != 0.95:
        diagnostics.append(
            diagnostic("CONFIDENCE_LEVEL_INVALID", experiment_id)
        )
    if experiment["mde_method"] != "paired_normal_approximation_v1":
        diagnostics.append(
            diagnostic("MDE_METHOD_INCOMPATIBLE", experiment_id)
        )
    if experiment["missing_policy"] != "fail_closed_no_imputation":
        diagnostics.append(
            diagnostic("MISSING_POLICY_INVALID", experiment_id)
        )
    if experiment["_max_missing_rate"] != 0.0:
        diagnostics.append(
            diagnostic("MISSING_RATE_POLICY_INVALID", experiment_id)
        )
    if (
        experiment["interference_policy"]
        != "no_cross_cluster_interference_assumed"
    ):
        diagnostics.append(
            diagnostic("INTERFERENCE_POLICY_INVALID", experiment_id)
        )
    if experiment["decision_rule"] != "ci_mue_v1":
        diagnostics.append(
            diagnostic("DECISION_RULE_INVALID", experiment_id)
        )
    if (
        experiment["_harm_floor"] >= 0.0
        or experiment["_minimum_useful_effect"] <= 0.0
        or experiment["_harm_floor"]
        >= experiment["_minimum_useful_effect"]
    ):
        diagnostics.append(
            diagnostic("DECISION_THRESHOLDS_INVALID", experiment_id)
        )
    if experiment["multiplicity_method"] != "benjamini_hochberg":
        diagnostics.append(
            diagnostic("MULTIPLICITY_METHOD_INVALID", experiment_id)
        )

    eligible: dict[str, dict[str, object]] = {}
    pairs: dict[str, list[str]] = defaultdict(list)
    for cluster_id, row in sorted(clusters.items()):
        assert isinstance(row, dict)
        if row["_eligible"]:
            eligible[cluster_id] = row
            pair_id = str(row["pair_id"])
            pairs[pair_id].append(cluster_id)
            if (
                row["exclusion_reason"] != "NA"
                or row["assigned_arm"] not in {"control", "treatment"}
                or row["_probability"] != 0.5
                or row["assignment_digest"] == "NA"
            ):
                diagnostics.append(
                    diagnostic("ELIGIBILITY_CONTRACT_INVALID", cluster_id)
                )
        elif (
            row["pair_id"] != "NA"
            or row["exclusion_reason"] == "NA"
            or row["assigned_arm"] != "not_assigned"
            or row["assignment_probability"] != "NA"
            or row["assignment_digest"] != "NA"
        ):
            diagnostics.append(
                diagnostic(
                    "ELIGIBILITY_ASSIGNED_INELIGIBLE", cluster_id
                )
            )

    treatment_ids = sorted(
        cluster_id
        for cluster_id, row in eligible.items()
        if row["assigned_arm"] == "treatment"
    )
    control_ids = sorted(
        cluster_id
        for cluster_id, row in eligible.items()
        if row["assigned_arm"] == "control"
    )
    if not treatment_ids:
        diagnostics.append(
            diagnostic("ASSIGNMENT_ARM_EMPTY", "treatment")
        )
    if not control_ids:
        diagnostics.append(
            diagnostic("ASSIGNMENT_ARM_EMPTY", "control")
        )

    if canonical_roster_hash(clusters) != experiment["roster_sha256"]:
        diagnostics.append(
            diagnostic("ROSTER_HASH_MISMATCH", experiment_id)
        )
    if len(pairs) != 6:
        diagnostics.append(
            diagnostic("PAIR_COUNT_INVALID", experiment_id)
        )

    assignment_structure_valid = True
    assignment_replay_valid = True
    for pair_id, cluster_ids in sorted(pairs.items()):
        arms = {
            str(eligible[cluster_id]["assigned_arm"])
            for cluster_id in cluster_ids
        }
        if len(cluster_ids) != 2 or arms != {"control", "treatment"}:
            diagnostics.append(
                diagnostic("ASSIGNMENT_PAIR_INVALID", pair_id)
            )
            assignment_structure_valid = False
            continue
        expected_arms, expected_digests = expected_assignment(
            experiment_id,
            str(experiment["assignment_seed"]),
            pair_id,
            sorted(cluster_ids),
        )
        if any(
            eligible[cluster_id]["assigned_arm"]
            != expected_arms[cluster_id]
            or eligible[cluster_id]["assignment_digest"]
            != expected_digests[cluster_id]
            for cluster_id in cluster_ids
        ):
            diagnostics.append(
                diagnostic("ASSIGNMENT_REPLAY_MISMATCH", pair_id)
            )
            assignment_replay_valid = False

    if (
        assignment_structure_valid
        and assignment_replay_valid
        and canonical_assignment_hash(eligible)
        != experiment["assignment_sha256"]
    ):
        diagnostics.append(
            diagnostic("ASSIGNMENT_HASH_MISMATCH", experiment_id)
        )

    deployment_valid = True
    for cluster_id, exposure in sorted(exposures.items()):
        assert isinstance(exposure, dict)
        cluster = eligible[cluster_id]
        if exposure["deployed_arm"] != cluster["assigned_arm"]:
            diagnostics.append(
                diagnostic("EXPOSURE_DEPLOYMENT_MISMATCH", cluster_id)
            )
            deployment_valid = False
            continue
        first_exposure_date = exposure["_first_exposure_date"]
        if (
            timeline_valid
            and first_exposure_date is not None
            and not (
                experiment["_window_start_date"]
                <= first_exposure_date
                <= experiment["_window_end_date"]
            )
        ):
            diagnostics.append(
                diagnostic(
                    "EXPOSURE_DATE_OUTSIDE_WINDOW", cluster_id
                )
            )
            deployment_valid = False
        expected_version = (
            experiment["treatment_version"]
            if cluster["assigned_arm"] == "treatment"
            else experiment["control_version"]
        )
        if exposure["deployed_version"] != expected_version:
            diagnostics.append(
                diagnostic("TREATMENT_VERSION_MISMATCH", cluster_id)
            )
            deployment_valid = False
        elif exposure["_exposed_pages"] > cluster["_pages"]:
            diagnostics.append(
                diagnostic("EXPOSURE_PAGE_COUNT_INVALID", cluster_id)
            )
            deployment_valid = False

    treatment_exposed = sum(
        exposures[cluster_id]["crawler_exposure_status"] == "observed"
        for cluster_id in treatment_ids
    )
    if (
        treatment_ids
        and treatment_exposed / len(treatment_ids)
        < experiment["_min_exposure_rate"]
    ):
        diagnostics.append(
            diagnostic("EXPOSURE_RATE_BELOW_MINIMUM", "treatment")
        )

    missing_cluster_ids: list[str] = []
    for cluster_id, outcome in sorted(outcomes.items()):
        assert isinstance(outcome, dict)
        clicks = outcome["_clicks"]
        impressions = outcome["_impressions"]
        if clicks is None:
            missing_cluster_ids.append(cluster_id)
            continue
        if impressions is None:
            diagnostics.append(
                diagnostic("RATIO_DENOMINATOR_MISSING", cluster_id)
            )
            continue
        if impressions == 0:
            diagnostics.append(
                diagnostic("RATIO_DENOMINATOR_ZERO", cluster_id)
            )
        elif clicks > impressions:
            diagnostics.append(
                diagnostic(
                    "RATIO_NUMERATOR_EXCEEDS_DENOMINATOR", cluster_id
                )
            )
        query_values = (
            outcome["_known_brand"],
            outcome["_known_nonbrand"],
            outcome["_unknown_query"],
        )
        if any(value is None for value in query_values):
            diagnostics.append(
                diagnostic("QUERY_BUCKET_MISSING", cluster_id)
            )
        elif sum(query_values) != clicks:
            diagnostics.append(
                diagnostic("QUERY_BUCKET_TOTAL_MISMATCH", cluster_id)
            )

    primary_missing_rate = len(missing_cluster_ids) / len(eligible)
    if primary_missing_rate > experiment["_max_missing_rate"]:
        for cluster_id in missing_cluster_ids:
            outcome = outcomes[cluster_id]
            if outcome["_missing_clicks_raw"] == 0:
                diagnostics.append(
                    diagnostic("MISSING_AS_ZERO", cluster_id)
                )
            else:
                diagnostics.append(
                    diagnostic("OUTCOME_PRIMARY_MISSING", cluster_id)
                )

    if set(claims) != set(EXPECTED_CLAIM_CONTRACT):
        diagnostics.append(diagnostic("CLAIM_SET_MISMATCH", experiment_id))
    else:
        for claim_id, (
            evidence_basis,
            status,
            decision_eligible,
            limitation,
        ) in sorted(
            EXPECTED_CLAIM_CONTRACT.items()
        ):
            claim = claims[claim_id]
            assert isinstance(claim, dict)
            if (
                claim["evidence_basis"] != evidence_basis
                or claim["report_status"] != status
                or claim["_decision_eligible"] != decision_eligible
                or claim["limitation"] != limitation
            ):
                diagnostics.append(
                    diagnostic(
                        "IDENTIFICATION_UNSUPPORTED_CLAIM", claim_id
                    )
                )

    expected_hypothesis_ids = {"h01", "h02", "h03", "h04", "h05"}
    if set(hypotheses) != expected_hypothesis_ids:
        diagnostics.append(
            diagnostic("MULTIPLICITY_FAMILY_INVALID", "secondary-title")
        )
    for hypothesis_id, hypothesis in sorted(hypotheses.items()):
        assert isinstance(hypothesis, dict)
        if (
            hypothesis["family_id"] == "NA"
            or hypothesis["family_id"] != "secondary-title"
            or hypothesis["role"] != "secondary"
            or not hypothesis["_planned"]
            or hypothesis["decision_use"] != "secondary_only"
        ):
            diagnostics.append(
                diagnostic(
                    "MULTIPLICITY_FAMILY_INVALID", hypothesis_id
                )
            )
    return sorted(set(diagnostics))


def benjamini_hochberg(
    hypotheses: dict[str, dict[str, object]],
    q_value: float,
) -> tuple[list[str], list[tuple[str, float]]]:
    """Return deterministic BH rejections and adjusted p-values."""
    ordered = sorted(
        (
            (hypothesis_id, float(row["_p_value"]))
            for hypothesis_id, row in hypotheses.items()
        ),
        key=lambda item: (item[1], item[0]),
    )
    total = len(ordered)
    reject_rank = 0
    for rank, (_, p_value) in enumerate(ordered, start=1):
        if p_value <= q_value * rank / total:
            reject_rank = rank
    rejected = sorted(
        hypothesis_id
        for hypothesis_id, _ in ordered[:reject_rank]
    )

    adjusted_reversed: list[tuple[str, float]] = []
    running = 1.0
    for rank in range(total, 0, -1):
        hypothesis_id, p_value = ordered[rank - 1]
        running = min(running, p_value * total / rank)
        adjusted_reversed.append((hypothesis_id, min(1.0, running)))
    adjusted = sorted(reversed(adjusted_reversed), key=lambda item: item[0])
    return rejected, adjusted


def analyze_fixture(loaded: dict[str, object]) -> list[str]:
    """Compute the exact answer report after every semantic gate passes."""
    experiment = loaded["experiment"]
    clusters = loaded["clusters"]
    exposures = loaded["exposures"]
    outcomes = loaded["outcomes"]
    claims = loaded["claims"]
    hypotheses = loaded["hypotheses"]
    fixture_sha256 = loaded["fixture_sha256"]
    assert isinstance(experiment, dict)
    assert isinstance(clusters, dict)
    assert isinstance(exposures, dict)
    assert isinstance(outcomes, dict)
    assert isinstance(claims, dict)
    assert isinstance(hypotheses, dict)
    assert isinstance(fixture_sha256, str)

    eligible = {
        cluster_id: row
        for cluster_id, row in clusters.items()
        if row["_eligible"]
    }
    pairs: dict[str, dict[str, str]] = defaultdict(dict)
    for cluster_id, row in eligible.items():
        pairs[str(row["pair_id"])][str(row["assigned_arm"])] = cluster_id

    control_ratios: list[float] = []
    treatment_ratios: list[float] = []
    pair_differences: list[float] = []
    for pair_id in sorted(pairs):
        control_id = pairs[pair_id]["control"]
        treatment_id = pairs[pair_id]["treatment"]
        control_ratio = (
            float(outcomes[control_id]["_clicks"])
            / float(eligible[control_id]["_pages"])
        )
        treatment_ratio = (
            float(outcomes[treatment_id]["_clicks"])
            / float(eligible[treatment_id]["_pages"])
        )
        control_ratios.append(control_ratio)
        treatment_ratios.append(treatment_ratio)
        pair_differences.append(treatment_ratio - control_ratio)

    pair_count = len(pair_differences)
    degrees_of_freedom = pair_count - 1
    if degrees_of_freedom not in T_CRITICAL_975:
        raise ValueError("unsupported teaching-fixture degrees of freedom")
    control_mean = mean(control_ratios)
    treatment_mean = mean(treatment_ratios)
    absolute_lift = mean(pair_differences)
    relative_lift = (
        None if control_mean == 0.0 else absolute_lift / control_mean
    )
    paired_sd = stdev(pair_differences)
    paired_se = paired_sd / math.sqrt(pair_count)
    ci_half_width = T_CRITICAL_975[degrees_of_freedom] * paired_se
    ci_lower = absolute_lift - ci_half_width
    ci_upper = absolute_lift + ci_half_width

    alpha = 1.0 - float(experiment["_confidence_level"])
    z_alpha = NormalDist().inv_cdf(1.0 - alpha / 2.0)
    z_power = NormalDist().inv_cdf(float(experiment["_power"]))
    normal_approx_mde = (
        (z_alpha + z_power)
        * float(experiment["_planned_pair_sd"])
        / math.sqrt(pair_count)
    )
    minimum_useful = float(experiment["_minimum_useful_effect"])
    harm_floor = float(experiment["_harm_floor"])

    treatment_ids = sorted(
        cluster_id
        for cluster_id, row in eligible.items()
        if row["assigned_arm"] == "treatment"
    )
    control_ids = sorted(
        cluster_id
        for cluster_id, row in eligible.items()
        if row["assigned_arm"] == "control"
    )
    treatment_exposed = sum(
        exposures[cluster_id]["crawler_exposure_status"] == "observed"
        for cluster_id in treatment_ids
    )
    treatment_exposure_rate = treatment_exposed / len(treatment_ids)
    primary_missing = sum(
        outcomes[cluster_id]["_clicks"] is None for cluster_id in eligible
    )
    primary_missing_rate = primary_missing / len(eligible)

    treatment_clicks = sum(
        int(outcomes[cluster_id]["_clicks"])
        for cluster_id in treatment_ids
    )
    control_clicks = sum(
        int(outcomes[cluster_id]["_clicks"])
        for cluster_id in control_ids
    )
    treatment_impressions = sum(
        int(outcomes[cluster_id]["_impressions"])
        for cluster_id in treatment_ids
    )
    control_impressions = sum(
        int(outcomes[cluster_id]["_impressions"])
        for cluster_id in control_ids
    )
    treatment_ctr = treatment_clicks / treatment_impressions
    control_ctr = control_clicks / control_impressions

    treatment_pages = sum(
        int(eligible[cluster_id]["_pages"])
        for cluster_id in treatment_ids
    )
    control_pages = sum(
        int(eligible[cluster_id]["_pages"])
        for cluster_id in control_ids
    )
    treatment_known_nonbrand = sum(
        int(outcomes[cluster_id]["_known_nonbrand"])
        for cluster_id in treatment_ids
    )
    control_known_nonbrand = sum(
        int(outcomes[cluster_id]["_known_nonbrand"])
        for cluster_id in control_ids
    )
    treatment_unknown = sum(
        int(outcomes[cluster_id]["_unknown_query"])
        for cluster_id in treatment_ids
    )
    control_unknown = sum(
        int(outcomes[cluster_id]["_unknown_query"])
        for cluster_id in control_ids
    )
    treatment_known_brand = sum(
        int(outcomes[cluster_id]["_known_brand"])
        for cluster_id in treatment_ids
    )
    control_known_brand = sum(
        int(outcomes[cluster_id]["_known_brand"])
        for cluster_id in control_ids
    )
    treatment_query_coverage = (
        None
        if treatment_clicks == 0
        else (
            treatment_known_brand + treatment_known_nonbrand
        )
        / treatment_clicks
    )
    control_query_coverage = (
        None
        if control_clicks == 0
        else (control_known_brand + control_known_nonbrand)
        / control_clicks
    )
    nonbrand_lower = (
        treatment_known_nonbrand / treatment_pages
        - (control_known_nonbrand + control_unknown) / control_pages
    )
    nonbrand_upper = (
        (treatment_known_nonbrand + treatment_unknown) / treatment_pages
        - control_known_nonbrand / control_pages
    )

    q_value = float(experiment["_secondary_fdr_q"])
    rejected, adjusted = benjamini_hochberg(hypotheses, q_value)

    guardrail_events = sum(
        int(row["_guardrail_events"]) for row in outcomes.values()
    )
    if guardrail_events > 0:
        decision = "ROLLBACK"
    elif ci_lower >= minimum_useful:
        decision = "SCALE"
    elif ci_upper <= harm_floor:
        decision = "ROLLBACK"
    elif ci_upper < minimum_useful:
        decision = "STOP_FUTILITY"
    elif pair_count < int(experiment["_max_pairs"]):
        decision = "CONTINUE"
    else:
        decision = "HOLD"

    adjusted_text = ",".join(
        f"{hypothesis_id}:{value:.6f}"
        for hypothesis_id, value in adjusted
    )
    pair_text = ",".join(f"{value:.6f}" for value in pair_differences)
    return [
        f"experiment_id={experiment['experiment_id']}",
        "evidence_mode=synthetic_fixture",
        "fixture_contract=last_known_good",
        f"schema_version={FIXTURE_SCHEMA_VERSION}",
        f"design_version={experiment['design_version']}",
        (
            "experiment_sha256="
            f"{canonical_experiment_hash(experiment)}"
        ),
        f"fixture_sha256={fixture_sha256}",
        "analysis_status=PASS",
        f"primary_estimand={experiment['estimand']}",
        "causal_scope=ASSUMPTION_CONDITIONAL",
        f"assignment_unit={experiment['assignment_unit']}",
        f"observation_unit={experiment['observation_unit']}",
        f"analysis_unit={experiment['analysis_unit']}",
        f"inference_unit={experiment['inference_unit']}",
        f"roster_sha256={experiment['roster_sha256']}",
        f"assignment_sha256={experiment['assignment_sha256']}",
        f"control_version={experiment['control_version']}",
        f"treatment_version={experiment['treatment_version']}",
        f"eligible_clusters={len(eligible)}",
        f"randomized_pairs={pair_count}",
        f"pair_count={pair_count}",
        f"treatment_clusters={len(treatment_ids)}",
        f"control_clusters={len(control_ids)}",
        f"itt_included_clusters={len(eligible)}",
        f"treatment_exposed_clusters={treatment_exposed}",
        f"treatment_exposure_rate={treatment_exposure_rate:.6f}",
        f"primary_missing_clusters={primary_missing}",
        f"primary_missing_rate={primary_missing_rate:.6f}",
        f"control_mean_clicks_per_eligible_page={control_mean:.6f}",
        f"treatment_mean_clicks_per_eligible_page={treatment_mean:.6f}",
        (
            "absolute_lift_clicks_per_eligible_page="
            f"{absolute_lift:.6f}"
        ),
        (
            "relative_lift=NOT_AVAILABLE"
            if relative_lift is None
            else f"relative_lift={relative_lift:.6f}"
        ),
        (
            "relative_lift_percent=NOT_AVAILABLE"
            if relative_lift is None
            else f"relative_lift_percent={relative_lift * 100.0:.6f}"
        ),
        f"paired_differences={pair_text}",
        f"paired_standard_deviation={paired_sd:.6f}",
        f"paired_standard_error={paired_se:.6f}",
        f"ci_method=paired_cluster_t_df_{degrees_of_freedom}",
        f"df={degrees_of_freedom}",
        f"t_critical={T_CRITICAL_975[degrees_of_freedom]:.6f}",
        f"ci95_lower={ci_lower:.6f}",
        f"ci95_upper={ci_upper:.6f}",
        "mde_method=paired_normal_approximation_v1",
        f"normal_approximation_planning_mde={normal_approx_mde:.6f}",
        f"minimum_useful_effect={minimum_useful:.6f}",
        (
            "design_sensitivity_gate="
            f"{'PASS' if normal_approx_mde <= minimum_useful else 'FAIL'}"
        ),
        (
            "ci_lower_ge_minimum_useful="
            f"{str(ci_lower >= minimum_useful).lower()}"
        ),
        f"aggregate_ctr_control_descriptive={control_ctr:.6f}",
        f"aggregate_ctr_treatment_descriptive={treatment_ctr:.6f}",
        (
            "aggregate_ctr_absolute_percentage_points_descriptive="
            f"{(treatment_ctr - control_ctr) * 100.0:.6f}"
        ),
        (
            "query_classification_coverage_control="
            + (
                "NOT_AVAILABLE"
                if control_query_coverage is None
                else f"{control_query_coverage:.6f}"
            )
        ),
        (
            "query_classification_coverage_treatment="
            + (
                "NOT_AVAILABLE"
                if treatment_query_coverage is None
                else f"{treatment_query_coverage:.6f}"
            )
        ),
        (
            "nonbrand_ratio_of_sums_effect_lower_bound_descriptive="
            f"{nonbrand_lower:.6f}"
        ),
        (
            "nonbrand_ratio_of_sums_effect_upper_bound_descriptive="
            f"{nonbrand_upper:.6f}"
        ),
        "nonbrand_effect_status=PARTIALLY_IDENTIFIED",
        f"bh_family=secondary-title",
        f"bh_q={q_value:.6f}",
        f"bh_rejections={','.join(rejected)}",
        f"bh_adjusted={adjusted_text}",
        "exposure_conditioned_effect=NOT_IDENTIFIABLE",
        "total_incremental_profit=NOT_IDENTIFIABLE",
        "global_transportability=NOT_IDENTIFIABLE",
        f"computed_synthetic_decision={decision}",
    ]


def validate_and_analyze(
    directory: Path,
) -> tuple[list[str], list[str]]:
    """Return diagnostics or an analysis report, never both."""
    loaded, data_errors = load_fixture(directory)
    if loaded is None:
        return data_errors, []
    diagnostics = semantic_diagnostics(loaded)
    if diagnostics:
        return diagnostics, []
    return [], analyze_fixture(loaded)


def directory_snapshot(directory: Path) -> dict[str, bytes] | None:
    """Read a regular-file-only recursive snapshot for parity checks."""
    if not directory.is_dir():
        return None
    snapshot: dict[str, bytes] = {}
    try:
        for path in sorted(directory.rglob("*")):
            if path.is_symlink() or (
                not path.is_file() and not path.is_dir()
            ):
                return None
            if path.is_file():
                snapshot[path.relative_to(directory).as_posix()] = (
                    path.read_bytes()
                )
    except OSError:
        return None
    return snapshot


def bundle_subject(section: str, field: str) -> str:
    """Return the stable subject used by bundle diagnostics."""
    return f"{section}/{field}"


def clean_bundle_value(value: str) -> str:
    """Remove Markdown code ticks from a one-line bundle scalar."""
    return value.strip().replace("`", "")


def artifact_sha256(path: Path) -> str | None:
    """Hash one declared bundle artifact without following unsafe paths."""
    try:
        if path.is_symlink():
            return None
        if path.is_file():
            return hashlib.sha256(path.read_bytes()).hexdigest()
        if path.is_dir() and path.parent == FIXTURE_ROOT:
            return canonical_fixture_snapshot_hash(path)
    except OSError:
        return None
    return None


def parse_bundle_document(
    text: str,
) -> tuple[dict[str, dict[str, str]], list[str]]:
    """Parse exact H2 sections and `- Label: value` fields."""
    fields: dict[str, dict[str, str]] = {
        section: {} for section in BUNDLE_SECTIONS
    }
    errors: list[str] = []
    seen_sections: set[str] = set()
    current_section: str | None = None

    for line_number, line in enumerate(text.splitlines(), start=1):
        if line.startswith("## "):
            section = line[3:].strip()
            if section not in BUNDLE_SECTIONS:
                errors.append(
                    diagnostic(
                        "EVIDENCE_BUNDLE_SECTION_UNEXPECTED", section
                    )
                )
                current_section = None
                continue
            if section in seen_sections:
                errors.append(
                    diagnostic(
                        "EVIDENCE_BUNDLE_SECTION_DUPLICATE", section
                    )
                )
            seen_sections.add(section)
            current_section = section
            continue

        if not line.startswith("- "):
            continue
        if current_section is None or ":" not in line[2:]:
            errors.append(
                diagnostic(
                    "EVIDENCE_BUNDLE_SYNTAX_INVALID",
                    f"line-{line_number}",
                )
            )
            continue

        label, value = line[2:].split(":", maxsplit=1)
        label = label.strip()
        if label not in BUNDLE_SECTIONS[current_section]:
            errors.append(
                diagnostic(
                    "EVIDENCE_BUNDLE_FIELD_UNEXPECTED",
                    bundle_subject(current_section, label),
                )
            )
            continue
        if label in fields[current_section]:
            errors.append(
                diagnostic(
                    "EVIDENCE_BUNDLE_FIELD_DUPLICATE",
                    bundle_subject(current_section, label),
                )
            )
            continue
        fields[current_section][label] = value.strip()

    for section, expected_fields in BUNDLE_SECTIONS.items():
        if section not in seen_sections:
            errors.append(
                diagnostic("EVIDENCE_BUNDLE_SECTION_MISSING", section)
            )
        for field in expected_fields:
            if field not in fields[section]:
                errors.append(
                    diagnostic(
                        "EVIDENCE_BUNDLE_FIELD_MISSING",
                        bundle_subject(section, field),
                    )
                )
                continue
            value = fields[section][field]
            if not clean_bundle_value(value):
                errors.append(
                    diagnostic(
                        "EVIDENCE_BUNDLE_FIELD_EMPTY",
                        bundle_subject(section, field),
                    )
                )
            elif BUNDLE_PLACEHOLDER_RE.search(value):
                errors.append(
                    diagnostic(
                        "EVIDENCE_BUNDLE_PLACEHOLDER",
                        bundle_subject(section, field),
                    )
                )
    return fields, sorted(set(errors))


def parse_bundle_provenance(
    value: str,
    section: str,
    field: str,
    errors: list[str],
) -> tuple[str, dict[str, str]] | None:
    """Parse one strict status and provenance value."""
    subject = bundle_subject(section, field)
    parts = [part.strip() for part in value.split(";")]
    status = clean_bundle_value(parts[0]) if parts else ""
    if status not in {"PASS", "FAIL", "HOLD", "NOT_AVAILABLE"}:
        errors.append(
            diagnostic("EVIDENCE_BUNDLE_STATUS_INVALID", subject)
        )
        return None

    attributes: dict[str, str] = {}
    for part in parts[1:]:
        if "=" not in part:
            errors.append(
                diagnostic(
                    "EVIDENCE_BUNDLE_PROVENANCE_SYNTAX_INVALID", subject
                )
            )
            continue
        key, raw_value = part.split("=", maxsplit=1)
        key = key.strip()
        attribute_value = clean_bundle_value(raw_value)
        if key not in BUNDLE_PROVENANCE_KEYS:
            errors.append(
                diagnostic(
                    "EVIDENCE_BUNDLE_PROVENANCE_KEY_UNEXPECTED",
                    f"{subject}/{key}",
                )
            )
        elif key in attributes:
            errors.append(
                diagnostic(
                    "EVIDENCE_BUNDLE_PROVENANCE_KEY_DUPLICATE",
                    f"{subject}/{key}",
                )
            )
        else:
            attributes[key] = attribute_value

    for key in sorted(BUNDLE_PROVENANCE_KEYS - attributes.keys()):
        errors.append(
            diagnostic(
                "EVIDENCE_BUNDLE_PROVENANCE_KEY_MISSING",
                f"{subject}/{key}",
            )
        )
    if BUNDLE_PROVENANCE_KEYS - attributes.keys():
        return None
    return status, attributes


def validate_bundle_provenance(
    fields: dict[str, dict[str, str]],
    evidence_mode: str,
    errors: list[str],
) -> dict[tuple[str, str], str]:
    """Validate status, source class, artifact, hash, time, and reason."""
    statuses: dict[tuple[str, str], str] = {}
    for section, expected_fields in BUNDLE_PROVENANCE_FIELDS.items():
        for field, expected_source in expected_fields.items():
            value = fields[section].get(field, "")
            if not value or BUNDLE_PLACEHOLDER_RE.search(value):
                continue
            parsed = parse_bundle_provenance(
                value, section, field, errors
            )
            if parsed is None:
                continue
            status, attributes = parsed
            statuses[(section, field)] = status
            subject = bundle_subject(section, field)
            source = attributes["source"]
            evidence = attributes["evidence"]
            evidence_hash = attributes["sha256"]
            observed_at = attributes["at"]
            owner = attributes["owner"]
            exit_status = attributes["exit"]
            reason = attributes["reason"]

            if source not in {
                "automated_fixture",
                "manual_review",
                "live_observation",
                "none",
            }:
                errors.append(
                    diagnostic(
                        "EVIDENCE_BUNDLE_SOURCE_CLASS_INVALID", subject
                    )
                )
            if exit_status not in {"0", "1", "NOT_AVAILABLE"}:
                errors.append(
                    diagnostic(
                        "EVIDENCE_BUNDLE_EXIT_INVALID", subject
                    )
                )
            if not owner or owner == "NOT_AVAILABLE":
                errors.append(
                    diagnostic(
                        "EVIDENCE_BUNDLE_OWNER_REQUIRED", subject
                    )
                )
            if not reason or reason == "NOT_AVAILABLE":
                errors.append(
                    diagnostic(
                        "EVIDENCE_BUNDLE_REASON_REQUIRED", subject
                    )
                )

            if status == "NOT_AVAILABLE":
                if source != "none" or any(
                    value != "NOT_AVAILABLE"
                    for value in (
                        evidence,
                        evidence_hash,
                        observed_at,
                        exit_status,
                    )
                ):
                    errors.append(
                        diagnostic(
                            "EVIDENCE_BUNDLE_NOT_AVAILABLE_INVALID",
                            subject,
                        )
                    )
                continue

            if status == "HOLD" and source == "none":
                if any(
                    value != "NOT_AVAILABLE"
                    for value in (
                        evidence,
                        evidence_hash,
                        observed_at,
                        exit_status,
                    )
                ):
                    errors.append(
                        diagnostic(
                            "EVIDENCE_BUNDLE_HOLD_PROVENANCE_INVALID",
                            subject,
                        )
                    )
                continue

            if expected_source is not None and source != expected_source:
                errors.append(
                    diagnostic(
                        "EVIDENCE_BUNDLE_SOURCE_CLASS_INVALID", subject
                    )
                )
            if source == "none":
                errors.append(
                    diagnostic(
                        "EVIDENCE_BUNDLE_EVIDENCE_REQUIRED", subject
                    )
                )
            if not evidence or evidence == "NOT_AVAILABLE":
                errors.append(
                    diagnostic(
                        "EVIDENCE_BUNDLE_EVIDENCE_REQUIRED", subject
                    )
                )
            if not BUNDLE_SHA256_RE.fullmatch(evidence_hash):
                errors.append(
                    diagnostic("EVIDENCE_BUNDLE_HASH_INVALID", subject)
                )
            try:
                timestamp = datetime.fromisoformat(
                    observed_at.replace("Z", "+00:00")
                )
            except ValueError:
                timestamp = None
            if timestamp is None or timestamp.tzinfo is None:
                errors.append(
                    diagnostic("EVIDENCE_BUNDLE_TIME_INVALID", subject)
                )

            if source == "automated_fixture":
                expected_artifact = BUNDLE_AUTOMATED_ARTIFACTS.get(field)
                if expected_artifact is None:
                    errors.append(
                        diagnostic(
                            "EVIDENCE_BUNDLE_AUTOMATED_MISMATCH",
                            subject,
                        )
                    )
                    continue
                expected_path, expected_exit = expected_artifact
                if evidence != expected_path or exit_status != expected_exit:
                    errors.append(
                        diagnostic(
                            "EVIDENCE_BUNDLE_AUTOMATED_MISMATCH",
                            subject,
                        )
                    )
                    continue
                artifact = (ROOT / expected_path).resolve()
                try:
                    artifact.relative_to(ROOT)
                except ValueError:
                    actual_hash = None
                else:
                    actual_hash = artifact_sha256(artifact)
                if actual_hash is None or evidence_hash != actual_hash:
                    errors.append(
                        diagnostic(
                            "EVIDENCE_BUNDLE_HASH_MISMATCH", subject
                        )
                    )

            if (
                evidence_mode == "synthetic_fixture"
                and section == "Manual and live evidence"
                and status in {"PASS", "FAIL"}
            ):
                errors.append(
                    diagnostic(
                        "EVIDENCE_BUNDLE_SYNTHETIC_PROMOTION", subject
                    )
                )
            if (
                evidence_mode == "synthetic_fixture"
                and section == "Identification assumptions"
                and field in BUNDLE_REQUIRED_ASSUMPTIONS
                and status != "HOLD"
            ):
                errors.append(
                    diagnostic(
                        "EVIDENCE_BUNDLE_SYNTHETIC_PROMOTION", subject
                    )
                )
    return statuses


def validate_bundle_fields(
    fields: dict[str, dict[str, str]],
    parse_errors: list[str],
) -> list[str]:
    """Apply identity, provenance, and fail-closed decision semantics."""
    errors = list(parse_errors)
    if parse_errors:
        return sorted(set(errors))

    identity = fields["Decision identity"]
    evidence_mode = clean_bundle_value(identity["Evidence mode"])
    if clean_bundle_value(identity["Bundle schema version"]) != "1":
        errors.append(
            diagnostic(
                "EVIDENCE_BUNDLE_SCHEMA_VERSION_INVALID",
                "Decision identity/Bundle schema version",
            )
        )
    if evidence_mode not in {"synthetic_fixture", "production"}:
        errors.append(
            diagnostic(
                "EVIDENCE_BUNDLE_MODE_INVALID",
                "Decision identity/Evidence mode",
            )
        )
        evidence_mode = ""

    decision_owner = clean_bundle_value(identity["Decision owner"])
    if (
        not decision_owner
        or decision_owner == "NOT_AVAILABLE"
        or BUNDLE_PLACEHOLDER_RE.search(decision_owner)
    ):
        errors.append(
            diagnostic(
                "EVIDENCE_BUNDLE_OWNER_REQUIRED",
                "Decision identity/Decision owner",
            )
        )

    for field in (
        "Analysis snapshot hash",
        "Experiment contract hash",
        "Assignment manifest hash",
    ):
        if not BUNDLE_SHA256_RE.fullmatch(
            clean_bundle_value(identity[field])
        ):
            errors.append(
                diagnostic(
                    "EVIDENCE_BUNDLE_HASH_INVALID",
                    bundle_subject("Decision identity", field),
                )
            )

    analysis_window = clean_bundle_value(identity["Analysis window"])
    window_match = re.fullmatch(
        r"(?P<start>\d{4}-\d{2}-\d{2}) to "
        r"(?P<end>\d{4}-\d{2}-\d{2})",
        analysis_window,
    )
    try:
        window_start = (
            date.fromisoformat(window_match.group("start"))
            if window_match
            else None
        )
        window_end = (
            date.fromisoformat(window_match.group("end"))
            if window_match
            else None
        )
    except ValueError:
        window_start = None
        window_end = None
    if (
        window_start is None
        or window_end is None
        or window_start > window_end
    ):
        errors.append(
            diagnostic(
                "EVIDENCE_BUNDLE_TIME_INVALID",
                "Decision identity/Analysis window",
            )
        )

    loaded, data_errors = load_fixture(FIXTURE_ROOT / "fixed")
    if loaded is None or data_errors:
        errors.append(
            diagnostic(
                "EVIDENCE_BUNDLE_AUTOMATED_MISMATCH", "fixed-fixture"
            )
        )
        return sorted(set(errors))
    semantic_errors = semantic_diagnostics(loaded)
    if semantic_errors:
        errors.append(
            diagnostic(
                "EVIDENCE_BUNDLE_AUTOMATED_MISMATCH", "fixed-fixture"
            )
        )
        return sorted(set(errors))

    report = analyze_fixture(loaded)
    report_values = {
        key: value
        for line in report
        for key, value in [line.split("=", maxsplit=1)]
    }
    experiment = loaded["experiment"]
    assert isinstance(experiment, dict)
    fixed_identity = {
        "Experiment ID": report_values["experiment_id"],
        "Design version": report_values["design_version"],
        "Fixture contract": report_values["fixture_contract"],
        "Schema version": report_values["schema_version"],
        "Analysis snapshot hash": report_values["fixture_sha256"],
        "Experiment contract hash": report_values["experiment_sha256"],
        "Assignment manifest hash": report_values["assignment_sha256"],
        "Analysis window": (
            f"{experiment['window_start']} to {experiment['window_end']}"
        ),
    }
    if evidence_mode == "synthetic_fixture":
        for field, expected in fixed_identity.items():
            if clean_bundle_value(identity[field]) != expected:
                errors.append(
                    diagnostic(
                        "EVIDENCE_BUNDLE_IDENTITY_MISMATCH",
                        bundle_subject("Decision identity", field),
                    )
                )

        preassignment = fields["Pre-assignment contract"]
        expected_preassignment = {
            "Frozen eligibility timestamp": str(
                experiment["eligibility_as_of"]
            ),
            "Assignment unit": str(experiment["assignment_unit"]),
            "Analysis／inference unit": (
                f"{experiment['analysis_unit']}／"
                f"{experiment['inference_unit']}"
            ),
            "Estimand and weights": (
                f"{experiment['estimand']}／{experiment['weighting']}"
            ),
            "Primary metric": str(experiment["primary_metric"]),
            "Minimum useful effect": (
                f"{experiment['minimum_useful_effect']} clicks/page"
            ),
            "Harm floor": f"{experiment['harm_floor']} clicks/page",
            "MDE method and assumptions": (
                f"{experiment['mde_method']}; "
                "not exact small-sample power"
            ),
            "Maximum next-wave pairs": str(
                experiment["next_wave_max_pairs"]
            ),
        }
        for field, expected in expected_preassignment.items():
            if clean_bundle_value(preassignment[field]) != expected:
                errors.append(
                    diagnostic(
                        "EVIDENCE_BUNDLE_IDENTITY_MISMATCH",
                        bundle_subject("Pre-assignment contract", field),
                    )
                )

    if (
        evidence_mode == "production"
        and clean_bundle_value(identity["Fixture contract"])
        != "production_snapshot"
    ):
        errors.append(
            diagnostic(
                "EVIDENCE_BUNDLE_IDENTITY_MISMATCH",
                "Decision identity/Fixture contract",
            )
        )
    if (
        evidence_mode == "production"
        and clean_bundle_value(identity["Schema version"])
        != "seo_measurement_fixture_v1"
    ):
        errors.append(
            diagnostic(
                "EVIDENCE_BUNDLE_IDENTITY_MISMATCH",
                "Decision identity/Schema version",
            )
        )

    statuses = validate_bundle_provenance(
        fields, evidence_mode, errors
    )
    decision = fields["Decision"]
    owner_and_timestamp = clean_bundle_value(
        decision["Owner and timestamp"]
    )
    owner_timestamp_parts = owner_and_timestamp.rsplit(",", maxsplit=1)
    bundle_owner = (
        owner_timestamp_parts[0].strip()
        if len(owner_timestamp_parts) == 2
        else ""
    )
    try:
        bundle_timestamp = (
            datetime.fromisoformat(
                owner_timestamp_parts[1].strip().replace("Z", "+00:00")
            )
            if len(owner_timestamp_parts) == 2
            else None
        )
    except ValueError:
        bundle_timestamp = None
    if not bundle_owner:
        errors.append(
            diagnostic(
                "EVIDENCE_BUNDLE_OWNER_REQUIRED",
                "Decision/Owner and timestamp",
            )
        )
    elif bundle_owner != decision_owner:
        errors.append(
            diagnostic(
                "EVIDENCE_BUNDLE_IDENTITY_MISMATCH",
                "Decision/Owner and timestamp",
            )
        )
    if bundle_timestamp is None or bundle_timestamp.tzinfo is None:
        errors.append(
            diagnostic(
                "EVIDENCE_BUNDLE_TIME_INVALID",
                "Decision/Owner and timestamp",
            )
        )

    computed_decision = clean_bundle_value(
        decision["Computed synthetic decision"]
    )
    if computed_decision != report_values["computed_synthetic_decision"]:
        errors.append(
            diagnostic(
                "EVIDENCE_BUNDLE_AUTOMATED_MISMATCH",
                "Decision/Computed synthetic decision",
            )
        )
    production_decision = clean_bundle_value(
        decision["Production decision"]
    )
    allowed_decisions = {
        "SCALE",
        "CONTINUE",
        "STOP_FUTILITY",
        "ROLLBACK",
        "HOLD",
    }
    if production_decision not in allowed_decisions:
        errors.append(
            diagnostic(
                "EVIDENCE_BUNDLE_DECISION_INVALID",
                "Decision/Production decision",
            )
        )
    elif evidence_mode == "synthetic_fixture" and production_decision != "HOLD":
        errors.append(
            diagnostic(
                "EVIDENCE_BUNDLE_SYNTHETIC_PROMOTION",
                "Decision/Production decision",
            )
        )
    elif production_decision != "HOLD":
        errors.append(
            diagnostic(
                "EVIDENCE_BUNDLE_DECISION_UNSUPPORTED",
                "Decision/Production decision",
            )
        )

    required_statuses = [
        statuses.get(("Identification assumptions", field))
        for field in BUNDLE_REQUIRED_ASSUMPTIONS
    ]
    required_statuses.extend(
        statuses.get(("Manual and live evidence", field))
        for field in BUNDLE_SECTIONS["Manual and live evidence"]
    )
    if (
        production_decision != "HOLD"
        and any(status != "PASS" for status in required_statuses)
    ):
        errors.append(
            diagnostic(
                "EVIDENCE_BUNDLE_DECISION_UNSUPPORTED",
                "Decision/Production decision",
            )
        )
    return sorted(set(errors))


def validate_evidence_bundle_text(text: str) -> list[str]:
    """Validate an already decoded bundle document."""
    fields, parse_errors = parse_bundle_document(text)
    return validate_bundle_fields(fields, parse_errors)


def validate_evidence_bundle(path: Path) -> list[str]:
    """Read and validate one Markdown evidence bundle."""
    if path.is_symlink() or not path.is_file():
        return [
            diagnostic(
                "EVIDENCE_BUNDLE_FILE_MISSING", "evidence-bundle"
            )
        ]
    try:
        payload = path.read_bytes()
        text = payload.decode("utf-8")
    except (OSError, UnicodeDecodeError):
        return [
            diagnostic(
                "EVIDENCE_BUNDLE_ENCODING_INVALID", "evidence-bundle"
            )
        ]
    if "\x00" in text:
        return [
            diagnostic(
                "EVIDENCE_BUNDLE_ENCODING_INVALID", "evidence-bundle"
            )
        ]
    return validate_evidence_bundle_text(text)


def bundle_regressions() -> bool:
    """Protect the blank negative and completed synthetic bundle contracts."""
    try:
        expected_blank = BUNDLE_GOLDEN_PATH.read_bytes()
        template_text = BUNDLE_TEMPLATE_PATH.read_text(encoding="utf-8")
        example_text = BUNDLE_EXAMPLE_PATH.read_text(encoding="utf-8")
    except OSError:
        return False
    template_errors = validate_evidence_bundle_text(template_text)
    if render_diagnostics(template_errors) != expected_blank:
        return False
    if validate_evidence_bundle_text(example_text):
        return False

    mutations = (
        example_text.replace(
            "- Production decision: `HOLD`",
            "- Production decision: `SCALE`",
            1,
        ),
        example_text.replace(
            "reason=synthetic example has no production deployment",
            "reason=TODO",
            1,
        ),
        example_text.replace(
            "- Decision owner: `synthetic-training-owner`",
            "- Decision owner: ",
            1,
        ),
        example_text.replace(
            "## Decision\n",
            "## Decision\n- Unexpected field: value\n",
            1,
        ),
        example_text.replace(
            (
                "- Owner and timestamp: `synthetic-training-owner`, "
                "`2026-07-23T23:30:00+08:00`"
            ),
            "- Owner and timestamp: nonsense",
            1,
        ),
        example_text.replace(
            (
                "- Unresolved limitations: interference、treatment "
                "fidelity、missingness、source completeness、external "
                "validity"
            ),
            "- Unresolved limitations: ```",
            1,
        ),
        example_text.replace(
            (
                "- Exposure is descriptive only: `PASS`; "
                "source=automated_fixture"
            ),
            (
                "- Exposure is descriptive only: `PASS`; "
                "source=bogus"
            ),
            1,
        ),
        example_text.replace(
            (
                "evidence=labs/seo-measurement/expected/"
                "broken-diagnostics.txt"
            ),
            "evidence=",
            1,
        ),
        example_text.replace(
            "exit=NOT_AVAILABLE; reason=synthetic example has no production guardrail review",
            "exit=2; reason=synthetic example has no production guardrail review",
            1,
        ),
    )
    return all(validate_evidence_bundle_text(text) for text in mutations)


def boundary_regressions() -> bool:
    """Exercise non-crashing zero-arm and full-roster hash boundaries."""
    loaded, data_errors = load_fixture(FIXTURE_ROOT / "fixed")
    if loaded is None or data_errors or semantic_diagnostics(loaded):
        return False

    without_excluded = copy.deepcopy(loaded)
    clusters = without_excluded["clusters"]
    assert isinstance(clusters, dict)
    clusters.pop("x01", None)
    if semantic_diagnostics(without_excluded) != [
        diagnostic(
            "ROSTER_HASH_MISMATCH", "seo-title-cluster-001"
        )
    ]:
        return False

    experiment = loaded["experiment"]
    fixture_sha256 = loaded["fixture_sha256"]
    assert isinstance(experiment, dict)
    assert isinstance(fixture_sha256, str)
    baseline_experiment_hash = canonical_experiment_hash(experiment)
    try:
        exact_experiment_hash = hashlib.sha256(
            (FIXTURE_ROOT / "fixed" / "experiment.csv").read_bytes()
        ).hexdigest()
    except OSError:
        return False
    if baseline_experiment_hash != exact_experiment_hash:
        return False
    try:
        if (
            fixture_sha256
            != canonical_fixture_snapshot_hash(FIXTURE_ROOT / "fixed")
        ):
            return False
    except OSError:
        return False
    for field in EXPERIMENT_FIELDS:
        mutated_experiment = dict(experiment)
        mutated_experiment[field] = (
            f"{mutated_experiment[field]}__mutation__"
        )
        if (
            canonical_experiment_hash(mutated_experiment)
            == baseline_experiment_hash
        ):
            return False

    for zero_click_arm in ("control", "treatment"):
        mutated = copy.deepcopy(loaded)
        mutated_clusters = mutated["clusters"]
        mutated_outcomes = mutated["outcomes"]
        assert isinstance(mutated_clusters, dict)
        assert isinstance(mutated_outcomes, dict)
        for cluster_id, row in mutated_clusters.items():
            if (
                not row["_eligible"]
                or row["assigned_arm"] != zero_click_arm
            ):
                continue
            outcome = mutated_outcomes[cluster_id]
            outcome["_clicks"] = 0
            outcome["_known_brand"] = 0
            outcome["_known_nonbrand"] = 0
            outcome["_unknown_query"] = 0
        if semantic_diagnostics(mutated):
            return False
        try:
            report = analyze_fixture(mutated)
        except (ArithmeticError, ValueError):
            return False
        if (
            "query_classification_coverage_"
            f"{zero_click_arm}=NOT_AVAILABLE"
            not in report
        ):
            return False
        if zero_click_arm == "control" and (
            "relative_lift=NOT_AVAILABLE" not in report
            or "relative_lift_percent=NOT_AVAILABLE" not in report
        ):
            return False

    for retained_arm, empty_arm in (
        ("control", "treatment"),
        ("treatment", "control"),
    ):
        mutated = copy.deepcopy(loaded)
        mutated_clusters = mutated["clusters"]
        mutated_exposures = mutated["exposures"]
        mutated_experiment = mutated["experiment"]
        assert isinstance(mutated_clusters, dict)
        assert isinstance(mutated_exposures, dict)
        assert isinstance(mutated_experiment, dict)
        for cluster_id, row in mutated_clusters.items():
            if not row["_eligible"]:
                continue
            row["assigned_arm"] = retained_arm
            exposure = mutated_exposures[cluster_id]
            exposure["deployed_arm"] = retained_arm
            exposure["deployed_version"] = mutated_experiment[
                f"{retained_arm}_version"
            ]
        expected = [
            diagnostic("ASSIGNMENT_ARM_EMPTY", empty_arm),
            *[
                diagnostic("ASSIGNMENT_PAIR_INVALID", f"p{index:02d}")
                for index in range(1, 7)
            ],
        ]
        if semantic_diagnostics(mutated) != sorted(expected):
            return False
    return True


def run_suite() -> int:
    """Compare negative and positive outputs with their exact goldens."""
    broken_diagnostics, broken_report = validate_and_analyze(
        FIXTURE_ROOT / "broken"
    )
    fixed_diagnostics, fixed_report = validate_and_analyze(
        FIXTURE_ROOT / "fixed"
    )
    rollback_diagnostics, rollback_report = validate_and_analyze(
        FIXTURE_ROOT / "rollback"
    )
    try:
        broken_golden = BROKEN_GOLDEN_PATH.read_bytes()
    except OSError:
        broken_golden = b""
    try:
        fixed_golden = FIXED_GOLDEN_PATH.read_bytes()
    except OSError:
        fixed_golden = b""

    broken_payload = render_diagnostics(broken_diagnostics)
    fixed_payload = render_lines(fixed_report)
    rollback_payload = render_lines(rollback_report)
    broken_ok = bool(
        broken_payload
        and not broken_report
        and broken_payload == broken_golden
        and not any(item.startswith("DATA_") for item in broken_diagnostics)
    )
    fixed_ok = bool(
        not fixed_diagnostics
        and fixed_payload
        and fixed_payload == fixed_golden
        and boundary_regressions()
        and bundle_regressions()
    )
    rollback_ok = bool(
        not rollback_diagnostics
        and rollback_payload
        and rollback_payload == fixed_golden
    )
    fixed_snapshot = directory_snapshot(FIXTURE_ROOT / "fixed")
    rollback_snapshot = directory_snapshot(FIXTURE_ROOT / "rollback")
    parity_ok = bool(
        fixed_snapshot is not None
        and rollback_snapshot is not None
        and fixed_snapshot == rollback_snapshot
    )
    passed = broken_ok and fixed_ok and rollback_ok and parity_ok

    print(f"broken diagnostics: {'PASS' if broken_ok else 'FAIL'}")
    print(f"fixed analysis: {'PASS' if fixed_ok else 'FAIL'}")
    print(f"rollback analysis: {'PASS' if rollback_ok else 'FAIL'}")
    print(
        "rollback byte equivalence: "
        f"{'PASS' if parity_ok else 'FAIL'}"
    )
    print(f"verification: {'PASS' if passed else 'FAIL'}")
    return 0 if passed else 1


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Verify one SEO measurement fixture or completed evidence "
            "bundle, or run the complete suite when no input is given."
        )
    )
    inputs = parser.add_mutually_exclusive_group()
    inputs.add_argument(
        "--fixture",
        choices=("broken", "fixed", "rollback"),
        help=(
            "Broken exits 1 with stable diagnostics. Fixed and rollback "
            "exit 0 with the exact analysis report."
        ),
    )
    inputs.add_argument(
        "--evidence-bundle",
        type=Path,
        help=(
            "Validate one completed Markdown evidence bundle, then run "
            "the complete synthetic fixture suite."
        ),
    )
    args = parser.parse_args()
    if args.evidence_bundle is not None:
        bundle_errors = validate_evidence_bundle(args.evidence_bundle)
        if bundle_errors:
            sys.stdout.buffer.write(render_diagnostics(bundle_errors))
            return 1
        suite_status = run_suite()
        if suite_status != 0:
            return suite_status
        print("evidence bundle: PASS")
        print("production decision: HOLD")
        return 0

    if args.fixture is None:
        return run_suite()

    diagnostics, report = validate_and_analyze(
        FIXTURE_ROOT / args.fixture
    )
    if args.fixture == "broken":
        if diagnostics:
            sys.stdout.buffer.write(render_diagnostics(diagnostics))
        else:
            sys.stdout.buffer.write(
                render_diagnostics(
                    [
                        diagnostic(
                            "BROKEN_EXPECTED_FAILURE_MISSING", "broken"
                        )
                    ]
                )
            )
        return 1

    if diagnostics:
        sys.stdout.buffer.write(render_diagnostics(diagnostics))
        return 1
    payload = render_lines(report)
    try:
        expected = FIXED_GOLDEN_PATH.read_bytes()
    except OSError:
        expected = b""
    if payload != expected:
        sys.stdout.buffer.write(
            render_diagnostics(
                [
                    diagnostic(
                        "REPORT_GOLDEN_MISMATCH", args.fixture
                    )
                ]
            )
        )
        return 1
    if args.fixture == "rollback":
        fixed_snapshot = directory_snapshot(FIXTURE_ROOT / "fixed")
        rollback_snapshot = directory_snapshot(FIXTURE_ROOT / "rollback")
        if (
            fixed_snapshot is None
            or rollback_snapshot is None
            or fixed_snapshot != rollback_snapshot
        ):
            sys.stdout.buffer.write(
                render_diagnostics(
                    [
                        diagnostic(
                            "ROLLBACK_SNAPSHOT_MISMATCH", "rollback"
                        )
                    ]
                )
            )
            return 1
    sys.stdout.buffer.write(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
