from django.db import models
from django.core.validators import MinValueValidator
from django.utils import timezone

# Create your models here.
class FoodItem(models.Model):
    """A food eaten on a particular day."""

    name = models.CharField(max_length=100)
    calories = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    date = models.DateField(default=timezone.localdate)

    def __str__(self):
        return f"{self.name} ({self.calories} kcal)"