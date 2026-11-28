from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db import IntegrityError
from django.db.models import Count
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .models import Candidate, Vote


# Main dashboard
def home(request):

    candidates = Candidate.objects.annotate(
        vote_count=Count("vote")
    ).order_by("-vote_count", "name")

    total_votes = Vote.objects.count()

    voted = (
        request.user.is_authenticated
        and Vote.objects.filter(voter=request.user).exists()
    )

    return render(request, "home.html", {
        "candidates": candidates,
        "total_votes": total_votes,
        "voted": voted,
    })


# User registration
@require_POST
def register(request):

    name = request.POST.get("name", "").strip()
    password = request.POST.get("password", "")

    if not name or len(password) < 8:
        messages.error(request, "Enter a name and password of at least 8 characters.")
        return redirect("home")

    if User.objects.filter(username__iexact=name).exists():
        messages.error(request, "Name already registered.")
        return redirect("home")

    user = User.objects.create_user(
        username=name,
        password=password
    )

    login(request, user)

    return redirect("home")


# User login
@require_POST
def login_view(request):

    name = request.POST.get("name", "").strip()
    password = request.POST.get("password", "")

    user = authenticate(
        request,
        username=name,
        password=password
    )

    if user:
        login(request, user)
    else:
        messages.error(request, "Invalid name or password.")

    return redirect("home")


# User logout
def logout_view(request):

    logout(request)

    return redirect("home")


# Add candidate
@login_required
@require_POST
def add_candidate(request):

    name = request.POST.get("candidate_name", "").strip()

    if not name:
        messages.error(request, "Enter a candidate name.")

    elif Candidate.objects.count() >= 5:
        messages.error(request, "Maximum five candidates.")

    else:
        _, created = Candidate.objects.get_or_create(
            name=name,
            defaults={"created_by": request.user}
        )

        if created:
            messages.success(request, "Candidate added.")
        else:
            messages.error(request, "Candidate already exists.")

    return redirect("home")


# Cast vote
@login_required
@require_POST
def cast_vote(request):

    try:
        candidate = Candidate.objects.get(
            pk=request.POST.get("candidate")
        )

        Vote.objects.create(
            voter=request.user,
            candidate=candidate
        )

        messages.success(request, "Your vote has been recorded.")

    except Candidate.DoesNotExist:
        messages.error(request, "Invalid candidate.")

    except IntegrityError:
        messages.error(request, "You have already voted.")

    return redirect("home")
