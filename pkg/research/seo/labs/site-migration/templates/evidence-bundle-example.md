# Site Migration Evidence Bundle

## Decision identity

- Schema version: 1
- Fixture SHA-256: c9f6c74e4c0b707473516983301bc9ba4cef3f185348cf52b318895f58f8a4d5
- Contract version: site_migration_contract_v1
- Source checked at: 2026-07-24

## Frozen URL inventory

- Evidence: PASS; source=automated_fixture; evidence=labs/site-migration/fixtures/fixed/url-map.csv; sha256=e0585d48a7131126fe11cf05345d31afc94931d89b7e5bb360bee8817cea6017; at=2026-07-24T04:00:00+08:00; owner=seo-migration-owner; exit=0; reason=Ten frozen inventory rows preserve eight approved mappings and two explicit exclusions before observations.

## HTTP cutover

- Evidence: PASS; source=automated_fixture; evidence=labs/site-migration/fixtures/fixed/http-observations.csv; sha256=6e725c92c750bed6f004b91b9ee71e82d122f988a494d347d979f8c15904d11b; at=2026-07-24T04:00:00+08:00; owner=platform-owner; exit=0; reason=Per-probe hop continuity proves direct permanent redirects and healthy self-canonical indexable targets.

## Internal links

- Evidence: PASS; source=automated_fixture; evidence=labs/site-migration/fixtures/fixed/internal-links.csv; sha256=5dface9fea2bcacf922bdd60ccd14035f3845fc256d13f4a0d2beb6d004eb519; at=2026-07-24T04:00:00+08:00; owner=content-owner; exit=0; reason=Complete edge-set digests reconcile every mapped locator and eliminate active old targets.

## Sitemaps

- Evidence: PASS; source=automated_fixture; evidence=labs/site-migration/fixtures/fixed/sitemap-entries.csv; sha256=638347ce051b7c2d304970fb7008534450445533fc7189c46707a06176e93665; at=2026-07-24T04:00:00+08:00; owner=seo-migration-owner; exit=0; reason=Canonical-current and old-migration-monitor roles reconcile separately against the frozen map.

## Crawler revisit

- Evidence: HOLD; source=automated_fixture; evidence=labs/site-migration/fixtures/fixed/crawl-events.csv; sha256=46e72f17d19bc68ccc7990f1eec0da3511a7a89f91cb6eea84b9b5bfd71dc718; at=2026-07-24T04:00:00+08:00; owner=observability-owner; exit=0; reason=Raw Googlebot identity is revalidated but one of fifteen distinct endpoints remains right-censored.

## Search recovery

- Evidence: NOT_AVAILABLE; source=none; evidence=NOT_AVAILABLE; sha256=NOT_AVAILABLE; at=NOT_AVAILABLE; owner=search-owner; exit=NOT_AVAILABLE; reason=Crawl revisit does not prove indexing traffic ranking or signal-transfer recovery.

## Rollback

- Evidence: PASS; source=automated_fixture; evidence=labs/site-migration/fixtures/rollback; sha256=c9f6c74e4c0b707473516983301bc9ba4cef3f185348cf52b318895f58f8a4d5; at=2026-07-24T04:00:00+08:00; owner=incident-owner; exit=0; reason=Rollback fixture is byte-equivalent and preserves forward URLs under an app-release-only drill.

## Decision

- Postcheck gate: HOLD
- Search recovery claim: NOT_AVAILABLE
- Production decision: HOLD
- Reason: Synthetic technical checks have no live Search Console traffic ranking or human production authority.
