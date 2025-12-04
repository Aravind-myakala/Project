from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from movies.models import ShowTime
from .models import Booking

@login_required
def book_seat(request, show_id):
    showtime = get_object_or_404(ShowTime, id=show_id)

    if request.method == "POST":
        seats = int(request.POST.get("seats"))
        Booking.objects.create(user=request.user, showtime=showtime, seats=seats)
        return redirect('my_bookings')

    return render(request, 'bookings/booking_page.html', {'showtime': showtime})


@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user)
    return render(request, 'bookings/my_bookings.html', {'bookings': bookings})
