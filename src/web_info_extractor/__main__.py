"""CLI entry point for web-info-extractor."""

import sys

import requests

from .extractor import WebExtractor


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python -m web_info_extractor <URL>")
        sys.exit(1)

    url = sys.argv[1]
    extractor = WebExtractor()
    try:
        title, links = extractor.extract(url)
    except requests.RequestException as exc:
        print(f"Request failed: {exc}")
        sys.exit(1)

    print(f"Title: {title}")
    print(f"Links: {len(links)}")
    for link in links:
        print(f"- {link}")


if __name__ == "__main__":
    main()
