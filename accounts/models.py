from django.db import models

# Destination model to store travel destination information

# class Destination(models.Model):
#     city_name = models.CharField(max_length=100)
#     description = models.TextField()
#     image = models.ImageField(upload_to='destinations/')
#     price = models.IntegerField()
#     duration = models.CharField(max_length=50)

#     def __str__(self):
#         return self.city_name


# from django.contrib.auth.models import User

# class Destination(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     city_name = models.CharField(max_length=100)
#     description = models.TextField()
#     duration = models.IntegerField()
#     price = models.IntegerField()
#     image = models.ImageField(upload_to='destinations/')

#     def __str__(self):
#         return self.city_name


# from django.contrib.auth.models import User

# class Booking(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE )
#     full_name = models.CharField(max_length=100)
#     city = models.ForeignKey(Destination, on_delete=models.CASCADE)
#     travel_date = models.DateField()
#     booking_date = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"{self.full_name} - {self.city}"
    

from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='profiles/', default='profiles/default.png')

    def __str__(self):
        return self.user.username
    

from django.db import models
from django.contrib.auth.models import User

class Destination(models.Model):
    city_name = models.CharField(max_length=100)
    description = models.TextField()
    duration = models.IntegerField()
    price = models.IntegerField()
    image = models.ImageField(upload_to='destinations/')

    def __str__(self):
        return self.city_name


class Service(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='services')
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.IntegerField()

    def __str__(self):
        return f"{self.name} ({self.destination.city_name})"


class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    city = models.ForeignKey(Destination, on_delete=models.CASCADE)
    travel_date = models.DateField()
    booking_date = models.DateTimeField(auto_now_add=True)


class ServiceBooking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    booked_at = models.DateTimeField(auto_now_add=True)
