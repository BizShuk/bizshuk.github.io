# Core Web Vitals Evidence Bundle

## Scope and metric contract

- Metric contract: `cwv_lcp_inp_cls_2026_07_24`
- Threshold source: `TODO`
- Threshold source checked at: `TODO`
- Scope: `url|origin|search_console_page_group|rum_route_group|synthetic_fixture`
- Page type: `TODO`
- Form factor: `mobile|desktop`
- Release version: `TODO`
- Owner: `TODO`

## Field evidence

- Data source: `crux|rum|NOT_AVAILABLE`
- Collection period start: `TODO`
- Collection period end: `TODO`
- Actual coverage: `TODO|NOT_AVAILABLE`
- Eligibility or sample status: `TODO|NO_DATA`
- Visit-level aggregation: `TODO`
- LCP p75 and N: `TODO`
- INP p75 and N: `TODO`
- CLS p75 and N: `TODO`
- Raw artifact SHA-256: `TODO`

## Lab diagnostics

- Tool and version: `Lighthouse|DevTools|web-vitals|TODO`
- Browser and version: `TODO`
- Pinned configuration: `TODO`
- Run count: `TODO`
- Aggregation method: `median|nearest_rank_v1|TODO`
- LCP diagnostic: `TODO`
- INP or TBT proxy boundary: `TODO`
- CLS navigation／post-load boundary: `TODO`
- Raw artifact SHA-256: `TODO`
- Decision use: `diagnostic_only`

## Regression and release gate

- Baseline release/window: `TODO`
- Candidate release/window: `TODO`
- Page-type budgets: `TODO`
- Field threshold gate: `TODO`
- Field regression budget gate: `TODO`
- Lab diagnostic gate: `TODO`
- Desktop evidence: `TODO|NOT_AVAILABLE`
- Synthetic gate: `TODO`
- Production decision: `HOLD`
- Reason: `production field coverage, form-factor parity and owner decision are not proven by fixture`

## Rollback

- Last-known-good release: `TODO`
- Four-file byte parity: `TODO`
- Production rollback reference: `TODO|NOT_AVAILABLE`

`NO_DATA` means insufficient or ineligible evidence; it is not `PASS`, `FAIL`, or zero. A single
Lighthouse run cannot establish field p75, production CWV status, release causality, ranking, traffic,
conversion, or revenue.
