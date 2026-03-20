from django.urls import path
from . import views
urlpatterns=[
    path("", views.ticket_index, name="ticket_index"),
    path('<uuid:ticket_id>/',views.ticket_detail,name='ticket_detail')
]
