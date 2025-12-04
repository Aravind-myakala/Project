from django.urls import path
from .views import book_seat, my_bookings

urlpatterns = [
    path('book/<int:show_id>/', book_seat, name='book_seat'),
    path('my/', my_bookings, name='my_bookings'),
]