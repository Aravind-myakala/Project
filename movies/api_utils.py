import requests
from django.conf import settings

# --- API URL CONSTANTS (Fixes NameError) ---
TMDB_DETAIL_URL = 'https://api.themoviedb.org/3/movie/' 
TMDB_NOW_PLAYING_URL = 'https://api.themoviedb.org/3/movie/now_playing' 


# --- Function to fetch the list of currently playing movies (Fixes ImportError) ---
def fetch_now_playing_movies():
    """Fetches the current list of 'Now Playing' movies from TMDb API."""
    params = {
        'api_key': settings.TMDB_API_KEY,
        'language': 'en-US',
        'region': 'IN' 
    }
    
    try:
        response = requests.get(TMDB_NOW_PLAYING_URL, params=params)
        response.raise_for_status()
        return response.json().get('results', []) 
    except requests.exceptions.RequestException as e:
        print(f"Error fetching movies from TMDb: {e}")
        return []


# --- Function to fetch details for a single movie ---
def fetch_movie_details(movie_id):
    """Fetches detailed information for a single movie ID."""
    endpoint = f'{TMDB_DETAIL_URL}{movie_id}'
    params = {
        'api_key': settings.TMDB_API_KEY,
        'language': 'en-US',
        'append_to_response': 'credits'
    }
    
    try:
        response = requests.get(endpoint, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching movie details for ID {movie_id}: {e}")
        return None