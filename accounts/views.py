from functools import wraps

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.exceptions import PermissionDenied
from django.db.models import Count, Q, Sum
from django.shortcuts import redirect, render
from django.utils import timezone

from .forms import RegisterForm


def register(request):
    """Create a normal (non-staff) account and log the user in."""
    if request.user.is_authenticated:
        return redirect("food_list")
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("food_list")
    return render(request, "accounts/register.html", {"form": form})


def staff_required(view):
    """Allow only logged-in staff; everyone else gets a 403."""

    @login_required
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_staff:
            raise PermissionDenied
        return view(request, *args, **kwargs)

    return wrapper


@staff_required
def admin_dashboard(request):
    """Staff-only overview of every user's calories today."""
    today = timezone.localdate()
    today_items = Q(fooditem__date=today)
    users = User.objects.annotate(
        items_today=Count("fooditem", filter=today_items),
        calories_today=Sum("fooditem__calories", filter=today_items),
    ).order_by("username")
    return render(request, "accounts/dashboard.html", {"users": users})