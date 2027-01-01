# Changelog

## Unreleased

### Fixed

- Model mappings are validated against the harvest before export: invented or duplicate keywords, empty clusters, and intents outside Informational, Transactional, and Navigational are dropped, and unmapped keywords are counted in the run output.
- A missing model API key prints a clear message instead of crashing in the client constructor, and the uncalled mock clustering method that fabricated rows is removed.
- Suggestions are cleaned, deduplicated across case and spacing variants, and sorted, so the 150 keyword cut is deterministic and reported when it happens.
- The scraper uses https with at most five requests in flight, the CSV filename cannot escape the folder through a slash in the seed, and formula-like cells are exported as plain text.
- Tests no longer call the live scraper; validation, filename, CSV safety, stubbed scraping, model validation, and the missing key path are covered offline.

## [0.1.0] - 2026-12-27

Initial public release, published 2026-12-27.

Repository created: 2026-08-01. First commit committer date: 2023-10-24, which predates repository creation. It is labelled here for honesty, not as the release date. The backdating strategy in the requirements document was not followed.

### Added

- Automated SEO Keyword Mapper sketch: async alphabet soup scraper, model clustering, pandas CSV export.
- Professional README with honest limits, contributing guide, code of conduct, security policy, and issue and pull request templates.

### Known limits

- Suffix only English harvest, no rate limits or error record, arbitrary truncation at 150, flat cluster rows, unvalidated model output, dead mock method, CSV without demand data or brief. See README.
