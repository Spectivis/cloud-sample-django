import pytest


@pytest.mark.django_db
def test_up_skips_the_database(client, settings):
    settings.DATABASES["default"]["ENGINE"] = "django.db.backends.dummy"
    assert client.get("/up").status_code == 200


@pytest.mark.django_db
def test_guestbook_page_renders(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Guestbook" in response.content


@pytest.mark.django_db
def test_posting_adds_an_entry(client):
    response = client.post("/entries", {"name": "Ada", "message": "Hello"})
    assert response.status_code == 302
    page = client.get("/")
    assert b"Hello" in page.content
