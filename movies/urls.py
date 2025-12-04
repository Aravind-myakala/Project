# from django.urls import path
# from .views import home, movie_list, movie_detail

# urlpatterns = [
#     path('', home, name='home'),
#     path('movies/', movie_list, name='movie_list'),
#     path('movie/<int:id>/', movie_detail, name='movie_detail'),
# ]

from django.urls import path
from . import views

urlpatterns = [
    path('', views.all_movies, name='all_movies'),
    # New path: Captures the movie ID as an integer (int:pk)
    path('<int:movie_id>/', views.movie_details, name='movie_details'), 
]