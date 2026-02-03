import requests
import os
from django.conf import settings

TMDB_KEY = settings.TMDB_API_KEY
TMDB_BASE_URL = settings.TMDB_BASE_URL

def find_movie(query):
    url = f"{TMDB_BASE_URL}/search/movie"
    res = requests.get(url, params={
        "api_key": TMDB_KEY,
        "query": query
    }).json()
    results = res.get("results", [])
    return results[0] if results else None
