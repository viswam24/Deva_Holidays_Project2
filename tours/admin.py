from django.contrib import admin
from .models import Package
from .models import Booking

admin.site.register(Booking)
admin.site.register(Package)
