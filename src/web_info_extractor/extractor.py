"""Web page fetching and information extraction."""

from typing import List, Tuple

import requests

from .parser import parse_html


class WebExtractor:
    """Fetch a URL and extract title and links."""

    def __init__(self, timeout: float = 10.0) -> None:
        self.timeout = timeout

    def extract(self, url: str) -> Tuple[str, List[str]]:
        """Fetch URL and return (title, links)."""
        response = requests.get(url, timeout=self.timeout)
        response.raise_for_status()
        return parse_html(response.text, url)
