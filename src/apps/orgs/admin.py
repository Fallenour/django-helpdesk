from django.contrib import admin
from .models import Organization, Team, Project, Queue, Membership

admin.site.register(Organization)
admin.site.register(Team)
admin.site.register(Project)
admin.site.register(Queue)
admin.site.register(Membership)
