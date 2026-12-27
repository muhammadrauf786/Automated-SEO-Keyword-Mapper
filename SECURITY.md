# Security Policy

Supported version: v0.1.0, the initial public release.

The harvest uses an undocumented endpoint with no rate limiting, failures are silent, model output is unvalidated, suggestions enter the prompt directly, the CSV filename is built from the seed, and keyword cells can carry spreadsheet formulas. Keep runs small and local, treat output as brainstorming only, and do not open exports from untrusted seeds without checking formula cells.

Report vulnerabilities through the repository issue tracker, or contact the maintainer through https://muhammadrauf.com/ai-solutions/ for sensitive reports. Never post secrets or keys in an issue.
