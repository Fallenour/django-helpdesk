from __future__ import annotations

from django.conf import settings
from django.db import models

from apps.common.models import TimeStampedModel, SoftDeleteModel, UUIDModel
from apps.orgs.models import Organization
from apps.tickets.models import Ticket


class NotificationChannel(models.TextChoices):
    IN_APP = "in_app", "In-app"
    EMAIL = "email", "Email"


class Notification(UUIDModel, TimeStampedModel, SoftDeleteModel):
    org = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="notifications")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="notifications")
    ticket = models.ForeignKey(Ticket, null=True, blank=True, on_delete=models.SET_NULL, related_name="notifications")

    channel = models.CharField(max_length=16, choices=NotificationChannel.choices, default=NotificationChannel.IN_APP)
    title = models.CharField(max_length=200)
    body = models.TextField(blank=True, default="")
    is_read = models.BooleanField(default=False, db_index=True)

    class Meta:
        indexes = [models.Index(fields=["org", "user", "is_read", "created_at"])]
