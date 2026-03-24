from django.db import models

class Package(models.Model):
    state = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    package_name= models.CharField(max_length=100,default="Package")
    price = models.IntegerField(default=0)
    days = models.IntegerField(default=1)
    nights = models.IntegerField(default=0)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.destination
    
class Booking(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    package = models.CharField(max_length=100)
    package_type = models.CharField(max_length=50)

    travelers = models.IntegerField(null=True, blank=True)
    start_date= models.DateField(null=True,blank=True)
    end_date= models.DateField(null=True,blank=True)
    pickup = models.CharField(max_length=100, null=True, blank=True)
    drop = models.CharField(max_length=100, null=True, blank=True)
    destination = models.CharField(max_length=100,null=True,blank=True)
    transport = models.CharField(max_length=100, null=True, blank=True)
    hotel = models.CharField(max_length=100, null=True, blank=True)
    food = models.CharField(max_length=100, null=True, blank=True)
class Contact(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=15, blank=True)

    destination = models.CharField(max_length=100, blank=True)
    travellers = models.CharField(max_length=50, blank=True)
    tour_type = models.CharField(max_length=200, blank=True)

    travel_date = models.DateField(null=True, blank=True)
    message = models.TextField(blank=True)

    def __str__(self):
        return self.first_name    