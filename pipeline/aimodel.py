# movie_finder.py
import os
import json
import requests
from google import genai
from dotenv import load_dotenv
from django.conf import settings

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

TMDB_KEY = settings.TMDB_API_KEY
TMDB_BASE_URL = settings.TMDB_BASE_URL
TMDB_IMAGE_BASE_URL = "https://image.tmdb.org/t/p"

def find_movie(dialogue: str):
    """
    Given a line of dialogue, uses AI to find the movie,
    then enriches it with TMDB details.
    """
    prompt = f"""
You are a movie recognition system.

Given this line of dialogue, return a list of up to 5 possible movies it could be from.

Rules:
- Return ONLY valid JSON
- Do NOT explain anything
- Format exactly like this:

{{
  "candidates": [
    {{"title": "Movie Name", "confidence": 0.00}}
  ]
}}

Dialogue:
\"\"\"{dialogue}\"\"\"
"""

    try:
        # Step 1: Use AI to identify the movie
        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=prompt
        )

        raw_text = response.text.strip()
        data = json.loads(raw_text)
        candidates = data.get("candidates", [])

        if not candidates:
            return None

        # Get the top candidate
        top_candidate = candidates[0]
        movie_title = top_candidate.get("title")
        ai_confidence = top_candidate.get("confidence")

        # Step 2: Get detailed info from TMDB
        tmdb_details = get_tmdb_details(movie_title)

        if tmdb_details:
            # Combine AI confidence with TMDB details
            tmdb_details["ai_confidence"] = ai_confidence
            print(f"find_movie result: {tmdb_details}")
            return tmdb_details
        else:
            # Fallback to just AI result if TMDB fails
            return {
                "title": movie_title,
                "ai_confidence": ai_confidence
            }

    except Exception as e:
        print(f"Error in find_movie: {e}")
        return None


def get_tmdb_details(movie_title: str):
    """
    Search TMDB and return detailed movie information
    """
    try:
        # Search for the movie
        search_url = f"{TMDB_BASE_URL}/search/movie"
        search_response = requests.get(search_url, params={
            "api_key": TMDB_KEY,
            "query": movie_title
        }).json()

        results = search_response.get("results", [])

        if not results:
            return None

        # Get the first result (most relevant)
        movie = results[0]
        movie_id = movie.get("id")

        # Get detailed information
        details_url = f"{TMDB_BASE_URL}/movie/{movie_id}"
        details_response = requests.get(details_url, params={
            "api_key": TMDB_KEY
        }).json()

        # Format the response
        return {
            "id": details_response.get("id"),
            "title": details_response.get("title"),
            "original_title": details_response.get("original_title"),
            "overview": details_response.get("overview"),
            "release_date": details_response.get("release_date"),
            "poster_path": f"{TMDB_IMAGE_BASE_URL}/w500{details_response.get('poster_path')}" if details_response.get('poster_path') else None,
            "backdrop_path": f"{TMDB_IMAGE_BASE_URL}/original{details_response.get('backdrop_path')}" if details_response.get('backdrop_path') else None,
            "vote_average": details_response.get("vote_average"),
            "vote_count": details_response.get("vote_count"),
            "popularity": details_response.get("popularity"),
            "genres": [genre.get("name") for genre in details_response.get("genres", [])],
            "runtime": details_response.get("runtime"),
            "tagline": details_response.get("tagline"),
            "status": details_response.get("status"),
            "imdb_id": details_response.get("imdb_id"),
        }

    except Exception as e:
        print(f"Error in get_tmdb_details: {e}")
        return None