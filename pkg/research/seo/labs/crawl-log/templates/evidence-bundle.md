# Crawl log evidence bundle

Bundle schema version: `1`

Evidence mode: `synthetic_fixture`

## Baseline

- Fixture: `HOLD`
- Source: `none`
- Evidence: `NOT_AVAILABLE`
- SHA-256: `NOT_AVAILABLE`
- At: `NOT_AVAILABLE`
- Owner: `REQUIRED`
- Reason: `Fill this bundle only after a real log export has an owner and retention window.`

## Automated classification

- Status: `HOLD`
- Source: `automated_fixture`
- Evidence: `NOT_AVAILABLE`
- SHA-256: `NOT_AVAILABLE`
- At: `NOT_AVAILABLE`
- Owner: `REQUIRED`
- Reason: `Synthetic fixture is a teaching gate, not production crawler evidence.`

## Manual and live boundary

- Status: `HOLD`
- Source: `none`
- Evidence: `NOT_AVAILABLE`
- SHA-256: `NOT_AVAILABLE`
- At: `NOT_AVAILABLE`
- Owner: `REQUIRED`
- Reason: `Reverse DNS, forward DNS, IP range and production request retention require live evidence.`

## Decision

- Production decision: `HOLD`
- Reason: `No production log, Search Console, CDN or owner evidence is attached.`
