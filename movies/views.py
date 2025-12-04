from django.shortcuts import render
from django.conf import settings
from .api_utils import fetch_now_playing_movies, fetch_movie_details # Correct Import

def all_movies(request):
    # Call the utility function to get the movie list
    tmdb_movies = fetch_now_playing_movies()
    
    context = {
        'movies': tmdb_movies,
        # Access the setting here
        'image_base_url': settings.TMDB_IMAGE_BASE_URL 
    }
    
    # Renders the list using the movie_list.html template (must be in templates/movies/)
    return render(request, 'movies/movie_list.html', context)


def movie_details(request, movie_id):
    # Fetch details for the specific movie ID
    movie = fetch_movie_details(movie_id)
    
    context = {
        'movie': movie,
        # Access the setting here (Target of the AttributeError)
        'image_base_url': settings.TMDB_IMAGE_BASE_URL 
    }
    
    # Renders the details template
    return render(request, 'movies/movie_details.html', context)