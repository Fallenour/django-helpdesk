import uuid
from django.http import Http404
from apps.orgs.models import Organization

class RequestIdMiddleware:
    def __init__(self, get_response): self.get_response = get_response
    def __call__(self, request):
        request.request_id = request.headers.get("X-Request-Id") or str(uuid.uuid4())
        response = self.get_response(request)
        response["X-Request-Id"] = request.request_id
        return response

class OrgResolverMiddleware:
    """Resolves org context from /org/<org_slug>/... and attaches request.org."""
    def __init__(self, get_response): self.get_response = get_response
    def __call__(self, request):
        parts = request.path.strip("/").split("/")
        if len(parts) >= 2 and parts[0] == "org":
            org_slug = parts[1]
            try:
                request.org = Organization.objects.get(slug=org_slug, deleted_at__isnull=True)
                request.org_id = request.org.id
            except Organization.DoesNotExist:
                raise Http404("Organization not found")
        return self.get_response(request)
