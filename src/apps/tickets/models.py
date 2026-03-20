from __future__ import annotations

import uuid
from django.conf import settings
from django.db import models
from django.utils import timezone

from apps.common.models import TimeStampedModel, SoftDeleteModel, UUIDModel, ActorStampedModel
from apps.orgs.models import Organization, Queue, Project, Team


class TicketStatus(models.TextChoices):
    NEW = "new", "New"
    OPEN = "open", "Open"
    PENDING = "pending", "Pending"
    RESOLVED = "resolved", "Resolved"
    CLOSED = "closed", "Closed"


class TicketPriority(models.TextChoices):
    P4 = "p4", "Low"
    P3 = "p3", "Normal"
    P2 = "p2", "High"
    P1 = "p1", "Urgent"


class Tag(UUIDModel, TimeStampedModel):
    org = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="tags")
    name = models.CharField(max_length=64)
    slug = models.SlugField(max_length=80, db_index=True)

    class Meta:
        unique_together = [("org", "slug")]
        indexes = [models.Index(fields=["org", "slug"])]

    def __str__(self) -> str:
        return f"{self.org.slug}:{self.slug}"


class Ticket(UUIDModel, TimeStampedModel, SoftDeleteModel, ActorStampedModel):
    org = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="tickets")

    queue = models.ForeignKey(Queue, null=True, blank=True, on_delete=models.PROTECT, related_name="tickets")
    team = models.ForeignKey(Team, null=True, blank=True, on_delete=models.SET_NULL, related_name="tickets")
    project = models.ForeignKey(Project, null=True, blank=True, on_delete=models.SET_NULL, related_name="tickets")

    title = models.CharField(max_length=240)
    description = models.TextField(blank=True, default="")

    status = models.CharField(max_length=16, choices=TicketStatus.choices, default=TicketStatus.NEW, db_index=True)
    priority = models.CharField(max_length=8, choices=TicketPriority.choices, default=TicketPriority.P3, db_index=True)

    requester = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="requested_tickets"
    )
    assignee = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="assigned_tickets"
    )

    closed_reason = models.CharField(max_length=255, blank=True, default="")
    closed_at = models.DateTimeField(null=True, blank=True, db_index=True)

    # SLA / scheduling
    due_at = models.DateTimeField(null=True, blank=True, db_index=True)
    sla_due_at = models.DateTimeField(null=True, blank=True, db_index=True)

    tags = models.ManyToManyField(Tag, blank=True, related_name="tickets")

    class Meta:
        indexes = [
            models.Index(fields=["org", "status"]),
            models.Index(fields=["org", "priority"]),
            models.Index(fields=["org", "created_at"]),
        ]

    def save(self, *args, **kwargs):
        # Enforce closure reason to avoid “orphaned closures”
        if self.status == TicketStatus.CLOSED:
            if not self.closed_reason:
                raise ValueError("closed_reason is required when Ticket.status is CLOSED")
            if not self.closed_at:
                self.closed_at = timezone.now()
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f"{self.org.slug}#{self.id}"


class TicketEvent(UUIDModel, TimeStampedModel):
    org = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="ticket_events")
    ticket = models.ForeignKey(Ticket, on_delete=models.CASCADE, related_name="events")
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL)

    type = models.CharField(max_length=64)  # e.g. status_changed, assigned, commented
    message = models.TextField(blank=True, default="")
    payload = models.JSONField(default=dict, blank=True)

    class Meta:
        indexes = [models.Index(fields=["org", "ticket", "created_at"])]

    def __str__(self) -> str:
        return f"{self.type} on {self.ticket_id}"
