# Automated SEO Keyword Mapper: Alphabet Soup Sketch

A Python sketch: give a seed keyword, harvest Google Suggest alphabet soup suggestions concurrently, cluster them with a language model, and export a CSV of Cluster, Intent, and Keyword rows.

Write-up with honest limits: https://muhammadrauf.com/automated-seo-keyword-mapper-topic-clusters/

## Honest scope first

This is a brainstorming harvest sketch, not a complete content strategy generator and not a writer ready content plan. The concurrent alphabet soup scraper and JSON clustering shape are sound starting points. Provenance, ranking, hierarchy, and demand data need building.

- Alphabet soup, suffix only, English only: seed plus a to z, no prefixes, question modifiers, or comparison terms. Language hardcoded English, no country parameter. The endpoint is the undocumented Google Suggest toolbar feed over http with a bare Mozilla user agent, no fallback, no cache, no collection timestamp. People Also Ask is promised in the requirements document and absent in code.
- Twenty seven requests, no brakes, no error record: all queries gather concurrently with no semaphore, delay, or jitter despite the comment promising delays. Non 200, timeout, connection error, and malformed XML all return the same empty list as no suggestions, so a blocked harvest and an empty niche look identical. XML parsing has no size limit.
- The set eats the ranking, then 150 is a lottery: suggestions deduplicate into a set, become a list in arbitrary order, and clustering truncates to the first 150 with the rest silently dropped. No normalisation, so case and spacing variants count as distinct. Irrelevant suggestions are never filtered.
- Clusters are flat rows wearing a pillar costume: Cluster, Intent, Keyword columns only. No pillar page record, primary keyword, hierarchy, internal link plan, volume, difficulty, cannibalization check, priority, or brief. Model output is unvalidated: invented, omitted, or duplicated keywords, extra or missing columns, and intent values outside the named set all pass through. Missing Intent crashes the summary after the CSV is saved. Seed and keywords enter the prompt directly, a prompt injection surface. Hardcoded older model.
- No key, no mock, and a dead method that lies: the mapper calls the safe clustering method, which has no mock branch, and the client constructor can raise on a missing key before any graceful path. The uncalled method has a mock returning Care Guides and Buying rows for any seed, unlabelled. Dead code that fabricates output must be removed or labelled before anyone wires it up.
- The CSV is not writer ready: alphabetical sort, no target URL, brief, outline, or priority. Filename replaces only spaces in the seed, so a slash writes elsewhere. Keyword cells starting with equals, plus, minus, or at signs are a spreadsheet formula injection risk.
- The single test calls the live scraper and asserts a list, passing even if every request fails. Pytest is not in requirements, requests is listed and never imported, nothing is pinned.
- The old README setup example contained a key shaped value; it is removed here, and if it was ever real it must be revoked and rotated. The requirements document contains a backdating commit strategy. It was not followed: dates in the release and changelog are labelled honestly and nothing is backdated.

## What is in the code

- Async autocomplete scraper: seed plus a to z against Google Suggest, XML parsing, set deduplication.
- Keyword clustering via JSON mode model call, truncated to 150 keywords.
- Mapper CLI with seed argument, pandas DataFrame, cluster sorted CSV export, and cluster intent summary.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Automated-SEO-Keyword-Mapper.git
cd Automated-SEO-Keyword-Mapper
pip install -r requirements.txt
python -m src.mapper --seed "Indoor Plants"
```

Keep runs small and local. Treat the CSV as a brainstorming harvest to feed a real keyword tool and a human strategist, never as a complete content plan, and never present cluster labels as demand evidence.

## Configuration

Environment variable name referenced by the code:

- `OPENAI_API_KEY`

No environment example or boot time validation is committed. Use placeholders only in documentation, never a real secret or key.

## Testing

One test checks the live scraper returns a list. Before real use, add recorded suggestion fixtures and tests for partial harvest warnings, truncation ranking, malformed or invented model output, missing columns, prompt injection through suggestions, filename safety, and CSV formula injection. Pytest must be added to requirements first.

Dependencies, Google Suggest, and the model were not run in the 27 December 2026 check. This README is based on a static trace of the committed source.

## Build order

1. Provenance per suggestion: query, locale, timestamp, per query success or failure, partial harvest warning.
2. Bounded concurrency, delays with jitter, retries, https, cache.
3. Prefixes, question modifiers, language and country inputs.
4. Normalise, filter, and rank before truncation. Report cut count.
5. Schema validation: every keyword mapped once, no invented keywords, intent from the named set.
6. Real hierarchy: pillar, child pages, primary keyword, internal links, cannibalization check.
7. Demand data from a named source before prioritising. Export a brief.
8. Pin dependencies, drop unused ones, add pytest and fixture based tests.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Sample seeds only in issues and tests, never secrets or keys.

## License

MIT, see [LICENSE](LICENSE).
