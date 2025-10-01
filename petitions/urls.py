from django.urls import path
from . import views

urlpatterns = [
    path("", views.petition_list, name="petition_list"),
    path("new/", views.petition_create, name="petition_create"),
    path("vote/<int:petition_id>/", views.petition_vote, name="petition_vote"),  # <- name matches template
]
