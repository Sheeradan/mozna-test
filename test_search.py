import pytest

from search import parse_results


def test_parse_keeps_only_four_keys():
    raw = {
        "organic_results": [
            {"position": 1, "title": "GitHub", "link": "https://github.com",
             "snippet": "Text", "favicon": "nepotrebne"}
        ]
    }
    result = parse_results(raw)
    assert result == [
        {"position": 1, "title": "GitHub",
         "link": "https://github.com", "snippet": "Text"}
    ]

def test_parse_empty_response():
    raw = {}
    result = parse_results(raw)
    assert result == []

def test_parse_raises_on_error():
    raw = {"error": "Invalid API key."}
    with pytest.raises(ValueError):
        parse_results(raw)