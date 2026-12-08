import pytest
from search import parse_results
def test4keys():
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

def testemptyresponse():
    raw = {}
    result = parse_results(raw)
    assert result == []

def testerror():
    raw = {"error": "Invalid API key."}
    with pytest.raises(ValueError):
        parse_results(raw)