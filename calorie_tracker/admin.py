from django.contrib import admin

from .models import FoodItem


@admin.register(FoodItem)
class FoodItemAdmin(admin.ModelAdmin):
    list_display = ("name", "calories", "user", "date")
    list_filter = ("date", "user")
    search_fields = ("name", "user__username")