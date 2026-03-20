from __future__ import annotations

from django.conf import settings
from django.db import models

from apps.common.models import TimeStampedModel, SoftDeleteModel, UUIDModel, ActorStampedModel
from apps.orgs.models import Organization


class SavedFilter(UUIDModel, TimeStampedModel, SoftDeleteModel, ActorStampedModel):
    org = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="saved_filters")
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL)

    name = models.CharField(max_length=200)
    query = models.JSONField(default=dict, blank=True)  # store filter params safely

    class Meta:
        indexes = [models.Index(fields=["org", "owner", "created_at"])]
