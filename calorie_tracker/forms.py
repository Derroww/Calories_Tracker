from django import forms

from .models import FoodItem


class FoodItemForm(forms.ModelForm):
    """Form for adding and editing food items, with validation."""

    class Meta:
        model = FoodItem
        fields = ["name", "calories"]  # date is set automatically
        
        widgets = {
        "name": forms.TextInput(attrs={"class": "w-full rounded border p-2"}),
        "calories": forms.NumberInput(attrs={"class": "w-full rounded border p-2", "min": 1}),
        }