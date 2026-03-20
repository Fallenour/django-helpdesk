from __future__ import annotations

from django.db import models
from django.utils.text import slugify

from apps.common.models import TimeStampedModel, SoftDeleteModel, UUIDModel, ActorStampedModel
from apps.orgs.models import Organization


class KBCategory(UUIDModel, TimeStampedModel, SoftDeleteModel, ActorStampedModel):
    org = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="kb_categories")
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=80, db_index=True)

    class Meta:
        unique_together = [("org", "slug")]
        indexes = [models.Index(fields=["org", "slug"])]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)[:80]
        super().save(*args, **kwargs)


class KBArticle(UUIDModel, TimeStampedModel, SoftDeleteModel, ActorStampedModel):
    org = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="kb_articles")
    category = models.ForeignKey(KBCategory, null=True, blank=True, on_delete=models.SET_NULL, related_name="articles")

    title = models.CharField(max_length=240)
    slug = models.SlugField(max_length=120, db_index=True)
    body_md = models.TextField(default="", blank=True)
    is_published = models.BooleanField(default=False)

    class Meta:
        unique_together = [("org", "slug")]
        indexes = [models.Index(fields=["org", "is_published"]), models.Index(fields=["org", "slug"])]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)[:120]
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f"{self.org.slug}:{self.slug}"
