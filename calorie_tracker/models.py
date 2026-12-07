from django.db import models
from django.core.validators import MinValueValidator
from django.utils import timezone
from django.conf import settings

# Create your models here.
class FoodItem(models.Model):
    """A food eaten on a particular day."""

    name = models.CharField(max_length=100)
    calories = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    date = models.DateField(default=timezone.localdate)

    def __str__(self):
        return f"{self.name} ({self.calories} kcal)"
    
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True
    )  # null=True only so rows saved before accounts existed still migrate