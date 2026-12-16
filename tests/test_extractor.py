from unittest.mock import Mock, patch

import pytest
import requests

from web_info_extractor.extractor import WebExtractor
from web_info_extractor.parser import parse_html


def test_parse_html_normal():
    html = """
    <html><head><title>Example Page</title></head>
    <body>
      <a href="/docs">Documentation</a>
      <a href="https://example.com/about">About</a>
      <a href="/docs">Documentation</a>
    </body></html>
    """
    title, links = parse_html(html, "https://example.com/")
    assert title == "Example Page"
    assert links == ["https://example.com/docs", "https://example.com/about"]


def test_parse_html_no_title():
    html = "<html><body><a href='/a'>A</a></body></html>"
    title, links = parse_html(html, "https://example.com/")
    assert title == ""
    assert links == ["https://example.com/a"]


def test_parse_html_no_links():
    html = "<html><head><title>Empty</title></head><body><p>No links</p></body></html>"
    title, links = parse_html(html, "https://example.com/")
    assert title == "Empty"
    assert links == []


def test_parse_html_invalid_and_empty_href():
    html = (
        '<html><body>'
        '<a href="">empty</a>'
        '<a href="mailto:a@b.com">mail</a>'
        '<a href="javascript:void(0)">js</a>'
        '<a href="https://ok.com">ok</a>'
        '</body></html>'
    )
    title, links = parse_html(html, "https://example.com/")
    assert links == ["https://ok.com"]


@patch("web_info_extractor.extractor.requests.get")
def test_extractor_success(mock_get):
    mock_resp = Mock()
    mock_resp.text = (
        "<html><head><title>T</title></head>"
        "<body><a href='/x'>x</a></body></html>"
    )
    mock_resp.raise_for_status.return_value = None
    mock_get.return_value = mock_resp

    extractor = WebExtractor()
    title, links = extractor.extract("https://example.com/")
    assert title == "T"
    assert links == ["https://example.com/x"]


@patch("web_info_extractor.extractor.requests.get")
def test_extractor_http_error(mock_get):
    mock_get.side_effect = requests.RequestException("boom")
    extractor = WebExtractor()
    with pytest.raises(requests.RequestException):
        extractor.extract("https://example.com/")


def test_main_no_args(monkeypatch):
    import sys
    from web_info_extractor.__main__ import main

    monkeypatch.setattr(sys, "argv", ["prog"])
    with pytest.raises(SystemExit) as exc:
        main()
    assert exc.value.code == 1


@patch("web_info_extractor.__main__.WebExtractor")
def test_main_success(mock_cls, monkeypatch):
    import sys
    from web_info_extractor.__main__ import main

    mock_instance = mock_cls.return_value
    mock_instance.extract.return_value = ("T", ["https://a.com"])
    monkeypatch.setattr(sys, "argv", ["prog", "https://example.com"])
    main()


@patch("web_info_extractor.__main__.WebExtractor")
def test_main_http_error(mock_cls, monkeypatch):
    import sys
    from web_info_extractor.__main__ import main

    mock_instance = mock_cls.return_value
    mock_instance.extract.side_effect = requests.RequestException("boom")
    monkeypatch.setattr(sys, "argv", ["prog", "https://example.com"])
    with pytest.raises(SystemExit) as exc:
        main()
    assert exc.value.code == 1


def test_main_module_entry(monkeypatch):
    import runpy
    import sys
    from unittest.mock import patch

    monkeypatch.setattr(sys, "argv", ["prog", "https://example.com"])
    with patch("web_info_extractor.__main__.WebExtractor") as mock_cls:
        mock_cls.return_value.extract.return_value = ("T", [])
        runpy.run_module("web_info_extractor", run_name="__main__")
