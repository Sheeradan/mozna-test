import os
import requests
API_URL = "https://serpapi.com/search"
def fetch_raw(query):
    params = {
        "engine": "google",
        "q": query,
        "hl": "cs",
        "gl": "cz",
        "api_key": os.environ["SERPAPI_KEY"],
    }
    response = requests.get(API_URL, params=params)
    return response.json()
def parse_results(raw):
    if "error" in raw:
        raise ValueError(raw["error"])
    results = []
    organic = raw.get("organic_results", [])
    for item in organic:
        results.append({
            "position": item.get("position"),
            "title": item.get("title"),
            "link": item.get("link"),
            "snippet": item.get("snippet"),
        })
    return results