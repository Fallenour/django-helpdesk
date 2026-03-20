from __future__ import annotations

from django.conf import settings
from django.db import models

from apps.common.models import TimeStampedModel, UUIDModel
from apps.orgs.models import Organization


class AuditEvent(UUIDModel, TimeStampedModel):
    org = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="audit_events")
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL)

    action = models.CharField(max_length=64)  # created/updated/deleted/login/etc
    object_type = models.CharField(max_length=128)  # "tickets.Ticket"
    object_id = models.CharField(max_length=64, db_index=True)

    before = models.JSONField(default=dict, blank=True)
    after = models.JSONField(default=dict, blank=True)
    meta = models.JSONField(default=dict, blank=True)  # ip, user_agent, request_id, etc

    class Meta:
        indexes = [models.Index(fields=["org", "created_at"]), models.Index(fields=["org", "object_type", "object_id"])]
