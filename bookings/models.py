from django.db import models
from django.contrib.auth.models import User
from movies.models import ShowTime

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    showtime = models.ForeignKey(ShowTime, on_delete=models.CASCADE)
    seats = models.IntegerField()
    booked_at = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"{self.user.username} booked {self.seats} seat(s)"