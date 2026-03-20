from django.urls import path, include
from . import views
urlpatterns = [
  path("<slug:org_slug>/", include([
    path("", views.org_index, name="org_index"),
    path("profile", views.org_profile, name="org_profile"),
    path("tickets/", include("apps.tickets.urls")),
  ])),
]