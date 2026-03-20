from __future__ import annotations

import hashlib
from django.conf import settings
from django.db import models

from apps.common.models import TimeStampedModel, SoftDeleteModel, UUIDModel, ActorStampedModel
from apps.orgs.models import Organization
from apps.tickets.models import Ticket


def attachment_upload_to(instance: "Attachment", filename: str) -> str:
    return f"orgs/{instance.org_id}/tickets/{instance.ticket_id}/attachments/{instance.id}/{filename}"


class Attachment(UUIDModel, TimeStampedModel, SoftDeleteModel, ActorStampedModel):
    org = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="attachments")
    ticket = models.ForeignKey(Ticket, on_delete=models.CASCADE, related_name="attachments")

    file = models.FileField(upload_to=attachment_upload_to)
    original_name = models.CharField(max_length=255)
    content_type = models.CharField(max_length=120, blank=True, default="")
    size_bytes = models.BigIntegerField(default=0)
    sha256 = models.CharField(max_length=64, blank=True, default="")

    def save(self, *args, **kwargs):
        if self.file and not self.original_name:
            self.original_name = getattr(self.file, "name", "")
        if self.file and hasattr(self.file, "size"):
            self.size_bytes = self.file.size or 0
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f"{self.org.slug}:{self.original_name}"
