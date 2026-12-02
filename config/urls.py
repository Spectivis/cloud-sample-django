from django.http import HttpRequest, HttpResponse
from django.urls import path

from guestbook import views


def up(request: HttpRequest) -> HttpResponse:
    # The health check answers without touching the database.
    return HttpResponse("OK")


urlpatterns = [
    path("up", up),
    path("", views.guestbook, name="guestbook"),
    path("entries", views.add_entry, name="add-entry"),
]
