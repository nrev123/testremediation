from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.db import IntegrityError
from .forms import PetitionForm
from .models import Petition, Vote

def petition_list(request):
    petitions = Petition.objects.select_related("created_by").prefetch_related("votes").order_by("-created_at")
    return render(request, "petitions/petition_list.html", {"petitions": petitions})

@login_required
def petition_create(request):
    if request.method == "POST":
        form = PetitionForm(request.POST)
        if form.is_valid():
            petition = form.save(commit=False)
            petition.created_by = request.user
            petition.save()
            messages.success(request, "Petition created.")
            return redirect("petition_list")
    else:
        form = PetitionForm()
    return render(request, "petitions/petition_create.html", {"form": form})

@login_required
def petition_vote(request, petition_id):
    petition = get_object_or_404(Petition, pk=petition_id)
    try:
        Vote.objects.create(petition=petition, user=request.user, vote=True)
        messages.success(request, "Your vote was recorded.")
    except IntegrityError:
        messages.info(request, "You already voted on this petition.")
    return redirect("petition_list")
