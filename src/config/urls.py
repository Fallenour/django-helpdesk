from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),

    # Core pages
    path("", include("apps.common.urls")),

    # App domains
    path("orgs/", include("apps.orgs.urls")),
    path("tickets/", include("apps.tickets.urls")),
]
