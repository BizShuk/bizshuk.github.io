# SEO Measurement Evidence Bundle — Synthetic Completed Example

此完成例只引用 repository 內的 synthetic artifacts。所有 production-required
assumptions 都維持 `HOLD`，manual／live source 則逐欄說明 `NOT_AVAILABLE`。

## Decision identity

- Bundle schema version: `1`
- Evidence mode: `synthetic_fixture`
- Experiment ID: `seo-title-cluster-001`
- Design version: `2026-07-23.1`
- Decision owner: `synthetic-training-owner`
- Fixture contract: `last_known_good`
- Schema version: `seo_measurement_fixture_v1`
- Analysis snapshot hash: `be28ed90b614e4d95a04b1088fc16e67e73ee381a847b961b7271d9815fc2512`
- Experiment contract hash: `27127756b6e74cdf4ff6047260868d8b666f55a21b3ce9a894e36a6ee1661175`
- Assignment manifest hash: `df7a739386cbb877db82dac60dfca715eed187e33fe7ced8e07c9c54e0d50fb9`
- Analysis window: `2026-06-01 to 2026-06-28`

## Pre-assignment contract

- Frozen eligibility timestamp: `2026-05-30`
- Assignment unit: `hreflang_family`
- Analysis／inference unit: `matched_pair_difference`／`matched_pair`
- Estimand and weights: `eligible_cluster_calendar_window_itt`／`equal_pair`
- Primary metric: `clicks_per_eligible_page`
- Minimum useful effect: `1.500000 clicks/page`
- Harm floor: `-0.500000 clicks/page`
- MDE method and assumptions: `paired_normal_approximation_v1`; not exact small-sample power
- Maximum next-wave pairs: `8`

## Automated evidence

- Broken diagnostics exact match: `PASS`; source=automated_fixture; evidence=labs/seo-measurement/expected/broken-diagnostics.txt; sha256=047dc07582de5cd3273aed4a2ed444bb74abc8612473a1c77b50fa885bf6f557; at=2026-07-23T23:30:00+08:00; owner=seo-lab-verifier; exit=1; reason=exact broken golden
- Fixed analysis exact match: `PASS`; source=automated_fixture; evidence=labs/seo-measurement/expected/fixed-report.txt; sha256=5b590d5e3fbfd97d189bacbd3c54464bade20889cf37e9603a0053523342434c; at=2026-07-23T23:30:00+08:00; owner=seo-lab-verifier; exit=0; reason=exact fixed report
- Rollback snapshot parity: `PASS`; source=automated_fixture; evidence=labs/seo-measurement/fixtures/rollback; sha256=be28ed90b614e4d95a04b1088fc16e67e73ee381a847b961b7271d9815fc2512; at=2026-07-23T23:30:00+08:00; owner=seo-lab-verifier; exit=0; reason=byte-equivalent last-known-good
- Assignment replay: `PASS`; source=automated_fixture; evidence=labs/seo-measurement/expected/fixed-report.txt; sha256=5b590d5e3fbfd97d189bacbd3c54464bade20889cf37e9603a0053523342434c; at=2026-07-23T23:30:00+08:00; owner=seo-lab-verifier; exit=0; reason=assignment manifest replayed
- Missingness gate: `PASS`; source=automated_fixture; evidence=labs/seo-measurement/expected/fixed-report.txt; sha256=5b590d5e3fbfd97d189bacbd3c54464bade20889cf37e9603a0053523342434c; at=2026-07-23T23:30:00+08:00; owner=seo-lab-verifier; exit=0; reason=primary missing rate is zero
- Exposure gate: `PASS`; source=automated_fixture; evidence=labs/seo-measurement/expected/fixed-report.txt; sha256=5b590d5e3fbfd97d189bacbd3c54464bade20889cf37e9603a0053523342434c; at=2026-07-23T23:30:00+08:00; owner=seo-lab-verifier; exit=0; reason=treatment exposure rate passes
- Ratio／CI／MDE answer-key parity: `PASS`; source=automated_fixture; evidence=labs/seo-measurement/expected/fixed-report.txt; sha256=5b590d5e3fbfd97d189bacbd3c54464bade20889cf37e9603a0053523342434c; at=2026-07-23T23:30:00+08:00; owner=seo-lab-verifier; exit=0; reason=answer key exact
- Query bounds: `PASS`; source=automated_fixture; evidence=labs/seo-measurement/expected/fixed-report.txt; sha256=5b590d5e3fbfd97d189bacbd3c54464bade20889cf37e9603a0053523342434c; at=2026-07-23T23:30:00+08:00; owner=seo-lab-verifier; exit=0; reason=partial-identification bounds exact
- Multiple-testing family: `PASS`; source=automated_fixture; evidence=labs/seo-measurement/expected/fixed-report.txt; sha256=5b590d5e3fbfd97d189bacbd3c54464bade20889cf37e9603a0053523342434c; at=2026-07-23T23:30:00+08:00; owner=seo-lab-verifier; exit=0; reason=BH family and adjusted values exact

## Identification assumptions

- Cross-cluster interference assessment: `HOLD`; source=none; evidence=NOT_AVAILABLE; sha256=NOT_AVAILABLE; at=NOT_AVAILABLE; owner=synthetic-training-owner; exit=NOT_AVAILABLE; reason=production interference evidence is absent
- Treatment-version fidelity: `HOLD`; source=none; evidence=NOT_AVAILABLE; sha256=NOT_AVAILABLE; at=NOT_AVAILABLE; owner=synthetic-training-owner; exit=NOT_AVAILABLE; reason=production deployment evidence is absent
- Assignment integrity: `HOLD`; source=none; evidence=NOT_AVAILABLE; sha256=NOT_AVAILABLE; at=NOT_AVAILABLE; owner=synthetic-training-owner; exit=NOT_AVAILABLE; reason=production assignment manifest is absent
- Missing-data mechanism: `HOLD`; source=none; evidence=NOT_AVAILABLE; sha256=NOT_AVAILABLE; at=NOT_AVAILABLE; owner=synthetic-training-owner; exit=NOT_AVAILABLE; reason=production extraction evidence is absent
- Exposure is descriptive only: `PASS`; source=automated_fixture; evidence=labs/seo-measurement/expected/fixed-report.txt; sha256=5b590d5e3fbfd97d189bacbd3c54464bade20889cf37e9603a0053523342434c; at=2026-07-23T23:30:00+08:00; owner=seo-lab-verifier; exit=0; reason=exposure does not filter calendar ITT
- Production data source completeness: `HOLD`; source=none; evidence=NOT_AVAILABLE; sha256=NOT_AVAILABLE; at=NOT_AVAILABLE; owner=synthetic-training-owner; exit=NOT_AVAILABLE; reason=production source inventory is absent

## Manual and live evidence

- Production deployment history: `NOT_AVAILABLE`; source=none; evidence=NOT_AVAILABLE; sha256=NOT_AVAILABLE; at=NOT_AVAILABLE; owner=synthetic-training-owner; exit=NOT_AVAILABLE; reason=synthetic example has no production deployment
- Append-only assignment／outcome／decision location: `NOT_AVAILABLE`; source=none; evidence=NOT_AVAILABLE; sha256=NOT_AVAILABLE; at=NOT_AVAILABLE; owner=synthetic-training-owner; exit=NOT_AVAILABLE; reason=synthetic example has no production repository
- Crawler exposure observation: `NOT_AVAILABLE`; source=none; evidence=NOT_AVAILABLE; sha256=NOT_AVAILABLE; at=NOT_AVAILABLE; owner=synthetic-training-owner; exit=NOT_AVAILABLE; reason=synthetic example has no live crawler log
- Search-system observation: `NOT_AVAILABLE`; source=none; evidence=NOT_AVAILABLE; sha256=NOT_AVAILABLE; at=NOT_AVAILABLE; owner=synthetic-training-owner; exit=NOT_AVAILABLE; reason=synthetic example has no live search observation
- Guardrail review: `NOT_AVAILABLE`; source=none; evidence=NOT_AVAILABLE; sha256=NOT_AVAILABLE; at=NOT_AVAILABLE; owner=synthetic-training-owner; exit=NOT_AVAILABLE; reason=synthetic example has no production guardrail review
- Query classification coverage: `NOT_AVAILABLE`; source=none; evidence=NOT_AVAILABLE; sha256=NOT_AVAILABLE; at=NOT_AVAILABLE; owner=synthetic-training-owner; exit=NOT_AVAILABLE; reason=synthetic coverage is not production evidence
- Concurrent events: `NOT_AVAILABLE`; source=none; evidence=NOT_AVAILABLE; sha256=NOT_AVAILABLE; at=NOT_AVAILABLE; owner=synthetic-training-owner; exit=NOT_AVAILABLE; reason=synthetic example has no production event registry

## Decision

- Computed synthetic decision: `CONTINUE`
- Production decision: `HOLD`
- Evidence supporting the production decision: required production assumptions and observations are unverified
- Unresolved limitations: interference、treatment fidelity、missingness、source completeness、external validity
- Owner and timestamp: `synthetic-training-owner`, `2026-07-23T23:30:00+08:00`

## Rollback drill

- Synthetic last-known-good snapshot restored: `PASS`; source=automated_fixture; evidence=labs/seo-measurement/fixtures/rollback; sha256=be28ed90b614e4d95a04b1088fc16e67e73ee381a847b961b7271d9815fc2512; at=2026-07-23T23:30:00+08:00; owner=seo-lab-verifier; exit=0; reason=rollback fixture matches fixed bytes
- Deployment artifact restored: `NOT_AVAILABLE`; source=none; evidence=NOT_AVAILABLE; sha256=NOT_AVAILABLE; at=NOT_AVAILABLE; owner=synthetic-training-owner; exit=NOT_AVAILABLE; reason=synthetic example has no deployment artifact
- Production history preserved append-only: `HOLD`; source=none; evidence=NOT_AVAILABLE; sha256=NOT_AVAILABLE; at=NOT_AVAILABLE; owner=synthetic-training-owner; exit=NOT_AVAILABLE; reason=production history location is not attached
- Post-rollback exposure observation: `NOT_AVAILABLE`; source=none; evidence=NOT_AVAILABLE; sha256=NOT_AVAILABLE; at=NOT_AVAILABLE; owner=synthetic-training-owner; exit=NOT_AVAILABLE; reason=synthetic example has no post-rollback live observation
- Treatment rollback remains unproven unless live evidence is attached: `HOLD`; source=none; evidence=NOT_AVAILABLE; sha256=NOT_AVAILABLE; at=NOT_AVAILABLE; owner=synthetic-training-owner; exit=NOT_AVAILABLE; reason=live treatment withdrawal is not observed
