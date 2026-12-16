# Project Agent Instructions (Final)

## Project Goal
Build a simple Python CLI tool `web-info-extractor` that fetches a web page, extracts its title, absolute HTTP/HTTPS links, and deduplicates links in order of first appearance.

## Tools
- Python managed by `uv`
- Dependencies: `requests`, `beautifulsoup4`
- Testing: `pytest`, `pytest-cov`
- Lint/Format: `ruff`, `pre-commit`

## Project Structure
- `src/web_info_extractor/` — core business code
  - `parser.py` — `parse_html()` HTML parsing function
  - `extractor.py` — `WebExtractor` HTTP fetching class
  - `__main__.py` — CLI entry point
- `tests/` — automated tests

## Commands
- Run: `uv run python -m web_info_extractor <URL>`
- Test + coverage: `uv run pytest --cov=web_info_extractor --cov-branch --cov-report=term-missing`
- Lint: `uv run ruff check .`
- Format check: `uv run ruff format --check .`
- Pre-commit: `uv run pre-commit run --all-files`

## Quality Requirements
- Statement coverage: 100%
- Branch coverage: >= 50% (actual: 100%)
- No `# pragma: no cover`
- Line length 88, ruff select `["E4", "E7", "E9", "F"]`
- Core business code under 150 lines
