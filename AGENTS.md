#Project Agent Instructions (Initial)
## Project Goal
Build a simple Python CLI tool `web-info-extractor` that fetches a web page, extracts its title, absolute HTTP/HTTPS links, and deduplicates links in order of first appearance.
## Tools
- Python managed by `uv`
- Dependencies: `requests` (HTTP), `beautifulsoup4` (HTML parsing)
- Testing: `pytest`, `pytest-cov`
- Lint/Format: `ruff`, `pre-commit`

## Code Organization & Conventions
- Keep core business logic under 150 lines (excluding tests/comments).
- Separate HTML parsing function from HTTP fetching/extraction class.
- Use type hints and docstrings.
- Set request timeout to avoid hanging.
- Graceful exception handling for HTTP errors.

## Agent Behavior Requirements
- Do not add unused dependencies or complex CLI frameworks.
- Follow PEP 8, line length 88.
- Write testable, modular code.
