# SEO Measurement Evidence Bundle

此檔是待填 scaffold，不是完成證據。複製後逐欄填寫，再以
`--evidence-bundle` 驗證。需要 provenance 的欄位固定使用：

```text
STATUS; source=automated_fixture|manual_review|live_observation|none; evidence=REF|NOT_AVAILABLE; sha256=64HEX|NOT_AVAILABLE; at=ISO8601|NOT_AVAILABLE; owner=TEXT; exit=0|1|NOT_AVAILABLE; reason=TEXT
```

`NOT_AVAILABLE` 只表示來源不存在或無權限，且必須逐欄附理由。必要 production
assumption 未通過時 decision 必須是 `HOLD`。

## Decision identity

- Bundle schema version:
- Evidence mode:
- Experiment ID:
- Design version:
- Decision owner:
- Fixture contract:
- Schema version:
- Analysis snapshot hash:
- Experiment contract hash:
- Assignment manifest hash:
- Analysis window:

## Pre-assignment contract

- Frozen eligibility timestamp:
- Assignment unit:
- Analysis／inference unit:
- Estimand and weights:
- Primary metric:
- Minimum useful effect:
- Harm floor:
- MDE method and assumptions:
- Maximum next-wave pairs:

## Automated evidence

- Broken diagnostics exact match:
- Fixed analysis exact match:
- Rollback snapshot parity:
- Assignment replay:
- Missingness gate:
- Exposure gate:
- Ratio／CI／MDE answer-key parity:
- Query bounds:
- Multiple-testing family:

## Identification assumptions

- Cross-cluster interference assessment:
- Treatment-version fidelity:
- Assignment integrity:
- Missing-data mechanism:
- Exposure is descriptive only:
- Production data source completeness:

## Manual and live evidence

- Production deployment history:
- Append-only assignment／outcome／decision location:
- Crawler exposure observation:
- Search-system observation:
- Guardrail review:
- Query classification coverage:
- Concurrent events:

## Decision

- Computed synthetic decision:
- Production decision:
- Evidence supporting the production decision:
- Unresolved limitations:
- Owner and timestamp:

## Rollback drill

- Synthetic last-known-good snapshot restored:
- Deployment artifact restored:
- Production history preserved append-only:
- Post-rollback exposure observation:
- Treatment rollback remains unproven unless live evidence is attached:
