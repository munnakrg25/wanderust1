

from django.contrib import admin
from .models import Destination, Booking, Service, ServiceBooking, Profile

admin.site.register(Destination)
admin.site.register(Booking)
admin.site.register(Service)
admin.site.register(ServiceBooking)
admin.site.register(Profile)
