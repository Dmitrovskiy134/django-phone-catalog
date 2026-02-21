from django.contrib import admin
from .models import Car, Person, Phone

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ['brand', 'model', 'color']
    search_fields = ['brand', 'model']

@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    list_display = ['name', 'car']
    list_filter = ['car']

@admin.register(Phone)
class PhoneAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'release_date', 'lte_exists']
    list_filter = ['lte_exists', 'release_date']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}
