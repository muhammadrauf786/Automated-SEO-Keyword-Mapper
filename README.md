# Automated SEO Keyword Mapper: Alphabet Soup Sketch

A Python sketch: give a seed keyword, harvest Google Suggest alphabet soup suggestions concurrently, cluster them with a language model, and export a CSV of Cluster, Intent, and Keyword rows.

Write-up with honest limits: https://muhammadrauf.com/automated-seo-keyword-mapper-topic-clusters/

![Screenshot](docs/screenshot.png)

Demo output: offline fallback clustering of a sample keyword list, no API key used.

## Honest scope first

This is a brainstorming harvest sketch, not a complete content strategy generator and not a writer ready content plan. The concurrent alphabet soup scraper and JSON clustering shape are sound starting points. Provenance, ranking, hierarchy, and demand data need building.

- Alphabet soup, suffix only, English only: seed plus a to z, no prefixes, question modifiers, or comparison terms. Language hardcoded English, no country parameter. The endpoint is the undocumented Google Suggest toolbar feed over https with a bare Mozilla user agent, no fallback, no cache, no collection timestamp. People Also Ask is promised in the requirements document and absent in code.
- Twenty seven requests, bounded but no error record: queries gather with at most five in flight, still no delay or jitter. Non 200, timeout, connection error, and malformed XML all return the same empty list as no suggestions, so a blocked harvest and an empty niche look identical. XML parsing has no size limit.
- Then 150 is still a cut, now a stated one: suggestions are cleaned, case and spacing variants deduplicated, and sorted before clustering, and a harvest over 150 prints how many keywords are left unmapped. Irrelevant suggestions are never filtered and there is still no ranking.
- Clusters are flat rows wearing a pillar costume: Cluster, Intent, Keyword columns only. No pillar page record, primary keyword, hierarchy, internal link plan, volume, difficulty, cannibalization check, priority, or brief. Model output is validated before export: invented or duplicated keywords, extra columns, empty clusters, and intent values outside the named set are dropped, and the run prints how many harvested keywords were not mapped. Omitted keywords are still simply absent. Seed and keywords enter the prompt directly, a prompt injection surface. Hardcoded older model.
- No key, no fabricated rows: a missing model key prints a clear message and clusters nothing. The old uncalled mock method that returned Care Guides and Buying rows for any seed is removed.
- The CSV is not writer ready: alphabetical sort, no target URL, brief, outline, or priority. The filename is built from safe characters only, so a slash in the seed cannot write elsewhere, and cells starting with equals, plus, minus, or at signs are prefixed so spreadsheets show them as text.
- Tests are offline: validation, filename, and CSV safety rules plus a stubbed scraper and model, with no live request. Pytest is not in requirements, requests is listed and never imported, nothing is pinned.
- The old README setup example contained a key shaped value; it is removed here, and if it was ever real it must be revoked and rotated. The requirements document contains a backdating commit strategy. It was not followed: dates in the release and changelog are labelled honestly and nothing is backdated.

## What is in the code

- Async autocomplete scraper: seed plus a to z against Google Suggest over https, at most five requests in flight, cleaned and sorted deduplication.
- Keyword clustering via JSON mode model call, truncated to 150 keywords with the cut reported, and every returned row validated against the harvest.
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

Run `python -m pytest tests -q`. The suite is offline and covers keyword cleaning, invented and duplicate model rows, bad intents, filename safety, CSV formula cells, a stubbed scraper, and the missing key path. Before real use, add recorded suggestion fixtures and tests for partial harvest warnings, truncation ranking, and prompt injection through suggestions.

## Build order

1. Provenance per suggestion: query, locale, timestamp, per query success or failure, partial harvest warning.
2. Delays with jitter, retries, cache. Bounded concurrency and https are done.
3. Prefixes, question modifiers, language and country inputs.
4. Filter and rank before truncation. Normalising, deduplication, sorting, and reporting the cut count are done.
5. Schema validation is done: every surviving keyword mapped once, no invented keywords, intent from the named set.
6. Real hierarchy: pillar, child pages, primary keyword, internal links, cannibalization check.
7. Demand data from a named source before prioritising. Export a brief.
8. Pin dependencies, drop unused ones, add pytest and fixture based tests.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Sample seeds only in issues and tests, never secrets or keys.

## License

MIT, see [LICENSE](LICENSE).
