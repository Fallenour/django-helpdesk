from django.http import JsonResponse
from django.shortcuts import render

def home(request):
    # Keep it dead simple for now; templates later.
    return JsonResponse({
        "app": "django-helpdesk-core",
        "status": "running",
        "next": ["/admin/", "/orgs/", "/tickets/"],
    })

def health(request):
    return JsonResponse({"status": "ok"})
