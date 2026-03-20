from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404
from .models import Ticket


def ticket_index(request, org_slug):
    qs = Ticket.objects.filter(org__slug=org_slug, deleted_at__isnull=True).exclude(status="CLOSED").order_by("-created_at")[:200]
    lines = ["<h2>Tickets (active by default)</h2>", "<ul>"]
    for t in qs:
        lines.append(f"<li><a href='/org/{org_slug}/tickets/{t.id}/'>{t.title}</a> [{t.status}]</li>")
    lines.append("</ul>")
    return HttpResponse("\n".join(lines))

def ticket_detail(request, org_slug, ticket_id):
    t = get_object_or_404(Ticket, org__slug=org_slug, id=ticket_id, deleted_at__isnull=True)
    return HttpResponse(f"<h2>{t.title}</h2><p>Status: {t.status}</p><p>{t.description}</p>")
