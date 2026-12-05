from django.shortcuts import render

from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import FoodItemForm
from .models import FoodItem


def food_list(request):
    """Show today's foods and total, and handle adding a new one."""
    if request.method == "POST":
        form = FoodItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("food_list")  # stops resubmission on refresh
    else:
        form = FoodItemForm()

    items = FoodItem.objects.filter(date=timezone.localdate()).order_by("-id")
    total = items.aggregate(total=Sum("calories"))["total"] or 0

    context = {"form": form, "items": items, "total": total}
    return render(request, "calorie_tracker/food_list.html", context)


def edit_food(request, pk):
    """Update an existing food item."""
    item = get_object_or_404(FoodItem, pk=pk)
    form = FoodItemForm(request.POST or None, instance=item)
    if form.is_valid():
        form.save()
        return redirect("food_list")
    return render(request, "calorie_tracker/edit_food.html", {"form": form, "item": item})


@require_POST
def delete_food(request, pk):
    """Remove one food item. POST only, so a link can't delete data."""
    get_object_or_404(FoodItem, pk=pk).delete()
    return redirect("food_list")


@require_POST
def reset_day(request):
    """Delete all of today's items, setting the total back to zero."""
    FoodItem.objects.filter(date=timezone.localdate()).delete()
    return redirect("food_list")