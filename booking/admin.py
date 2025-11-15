from django.contrib import admin
from .models import Package, Booking

@admin.register(Package)
class PackageAdmin(admin.ModelAdmin):
    list_display = ['name', 'destination', 'location', 'price', 'days', 'meals_included', 'dinner_included']

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['name', 'package', 'date', 'persons', 'total_price', 'created_at']
    list_filter = ['date', 'created_at']
