from django.http import HttpResponse

def org_index(request, org_slug):
    return HttpResponse(f'Org home: {org_slug}')

def org_profile(request, org_slug):
    return HttpResponse(f'Org profile: {org_slug}')
