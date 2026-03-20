from __future__ import annotations

from django.conf import settings
from django.db import models
from django.utils.text import slugify

from apps.common.models import TimeStampedModel, SoftDeleteModel, UUIDModel, ActorStampedModel


class OrganizationStatus(models.TextChoices):
    ACTIVE = "active", "Active"
    SUSPENDED = "suspended", "Suspended"
    CLOSED = "closed", "Closed"


class Organization(UUIDModel, TimeStampedModel, SoftDeleteModel, ActorStampedModel):
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=80, unique=True, db_index=True)
    status = models.CharField(max_length=16, choices=OrganizationStatus.choices, default=OrganizationStatus.ACTIVE)
    closed_reason = models.CharField(max_length=255, blank=True, default="")

    owner_user = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="owned_orgs"
    )

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)[:80]
        # Enforce closure reason if closed
        if self.status == OrganizationStatus.CLOSED and not self.closed_reason:
            raise ValueError("closed_reason is required when Organization.status is CLOSED")
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f"{self.name} ({self.slug})"


class Team(UUIDModel, TimeStampedModel, SoftDeleteModel, ActorStampedModel):
    org = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="teams")
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=80, db_index=True)

    class Meta:
        unique_together = [("org", "slug")]
        indexes = [models.Index(fields=["org", "slug"])]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)[:80]
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f"{self.org.slug}/{self.slug}"


class Project(UUIDModel, TimeStampedModel, SoftDeleteModel, ActorStampedModel):
    org = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="projects")
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=80, db_index=True)

    class Meta:
        unique_together = [("org", "slug")]
        indexes = [models.Index(fields=["org", "slug"])]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)[:80]
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f"{self.org.slug}/{self.slug}"


class Queue(UUIDModel, TimeStampedModel, SoftDeleteModel, ActorStampedModel):
    org = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="queues")
    team = models.ForeignKey(Team, null=True, blank=True, on_delete=models.SET_NULL, related_name="queues")
    project = models.ForeignKey(Project, null=True, blank=True, on_delete=models.SET_NULL, related_name="queues")

    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=80, db_index=True)
    is_default = models.BooleanField(default=False)

    class Meta:
        unique_together = [("org", "slug")]
        indexes = [models.Index(fields=["org", "slug"])]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)[:80]
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f"{self.org.slug}/{self.slug}"


class OrgRole(models.TextChoices):
    ORG_ADMIN = "org_admin", "Org Admin"
    ENG_MANAGER = "eng_manager", "Engineering Manager"
    CUSTOMER_MANAGER = "customer_manager", "Customer Manager"
    ENG_AGENT = "eng_agent", "Engineering Agent"
    CUSTOMER_USER = "customer_user", "Customer User"
    OBSERVER = "observer", "Observer"
    AUDITOR = "auditor", "Auditor"


class Membership(UUIDModel, TimeStampedModel, SoftDeleteModel, ActorStampedModel):
    org = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="memberships")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="memberships")
    role = models.CharField(max_length=32, choices=OrgRole.choices)

    # Optional scoping
    team = models.ForeignKey(Team, null=True, blank=True, on_delete=models.SET_NULL, related_name="memberships")
    project = models.ForeignKey(Project, null=True, blank=True, on_delete=models.SET_NULL, related_name="memberships")

    class Meta:
        unique_together = [("org", "user", "team", "project", "role")]
        indexes = [models.Index(fields=["org", "user"]), models.Index(fields=["org", "role"])]

    def __str__(self) -> str:
        return f"{self.user_id} in {self.org.slug} as {self.role}"
