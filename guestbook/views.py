import platform

import django
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render

from .models import Entry


def render_page(request: HttpRequest, errors: list[str] | None = None, form: dict | None = None) -> HttpResponse:
    entries = list(Entry.objects.all()[:20])
    context = {
        "entries": entries,
        "errors": errors or [],
        "form": form or {},
        "django_version": django.get_version(),
        "python_version": ".".join(platform.python_version_tuple()[:2]),
    }
    return render(request, "guestbook/home.html", context, status=422 if errors else 200)


def guestbook(request: HttpRequest) -> HttpResponse:
    return render_page(request)


def add_entry(request: HttpRequest) -> HttpResponse:
    if request.method != "POST":
        return redirect("guestbook")
    name = request.POST.get("name", "").strip()
    message = request.POST.get("message", "").strip()
    errors = []
    if not name or len(name) > 80:
        errors.append("The name is required and can be up to 80 characters.")
    if not message or len(message) > 500:
        errors.append("The message is required and can be up to 500 characters.")
    if errors:
        return render_page(request, errors, {"name": name, "message": message})
    Entry.objects.create(name=name, message=message)
    return redirect("/#guestbook")
