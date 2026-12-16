"""web-info-extractor package."""

from .extractor import WebExtractor
from .parser import parse_html

__all__ = ["WebExtractor", "parse_html"]
