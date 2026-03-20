from django.contrib import admin
from .models import Ticket, TicketEvent, Tag

admin.site.register(Ticket)
admin.site.register(TicketEvent)
admin.site.register(Tag)
