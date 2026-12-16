"""HTML parsing utilities."""

from urllib.parse import urljoin

from bs4 import BeautifulSoup


def parse_html(html: str, base_url: str) -> tuple[str, list[str]]:
    """Extract title and deduplicated absolute HTTP(S) links from HTML."""
    soup = BeautifulSoup(html, "html.parser")

    title_tag = soup.find("title")
    title = title_tag.get_text(strip=True) if title_tag else ""

    links: list[str] = []
    seen: set[str] = set()
    for anchor in soup.find_all("a", href=True):
        href = anchor["href"].strip()
        if not href:
            continue
        absolute = urljoin(base_url, href)
        if absolute.startswith(("http://", "https://")) and absolute not in seen:
            seen.add(absolute)
            links.append(absolute)

    return title, links
