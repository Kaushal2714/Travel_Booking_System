from django.db import models
from django.contrib.auth.models import User

class Package(models.Model):
    name = models.CharField(max_length=200)
    destination = models.CharField(max_length=200)
    location = models.CharField(max_length=200, default='India')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    days = models.IntegerField()
    description = models.TextField()
    image = models.ImageField(upload_to='packages/', blank=True, null=True)
    meals_included = models.BooleanField(default=True)
    dinner_included = models.BooleanField(default=True)
    breakfast_included = models.BooleanField(default=True)
    
    def __str__(self):
        return self.name

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    package = models.ForeignKey(Package, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    date = models.DateField()
    persons = models.IntegerField(default=1)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} - {self.package.name}"
