import pytest


@pytest.fixture(autouse=True)
def plain_static_files(settings):
    # The manifest storage needs collectstatic first. Tests use the plain one.
    settings.STORAGES = {
        **settings.STORAGES,
        "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"},
    }
