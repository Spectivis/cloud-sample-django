from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render

from .models import Entry


def guestbook(request: HttpRequest) -> HttpResponse:
    return render(request, "guestbook/home.html", {"entries": Entry.objects.all()[:20]})


def add_entry(request: HttpRequest) -> HttpResponse:
    if request.method != "POST":
        return redirect("guestbook")
    name = request.POST.get("name", "").strip()
    message = request.POST.get("message", "").strip()
    if name and message and len(name) <= 80 and len(message) <= 500:
        Entry.objects.create(name=name, message=message)
    return redirect("guestbook")
