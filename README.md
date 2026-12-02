# Spectivis Cloud sample: Django

A small Django 6 guestbook that shows the parts of an app Spectivis Cloud runs for you.

| Part | How the page shows it |
|---|---|
| Database | Entries are rows in the database, created by `python manage.py migrate`. The app reads `DATABASE_URL`: `mysql://` uses the pure-Python PyMySQL driver and `postgres://` uses `psycopg`. |
| Static files | WhiteNoise serves the collected CSS and fonts, so no extra web server is needed. |
| Proxy headers | `SECURE_PROXY_SSL_HEADER` tells Django that HTTPS ends at the edge, which sends `X-Forwarded-Proto`. |
| Health check | `GET /up` returns 200 without touching the database. |

This sample has no queue, scheduler, file uploads or broadcasting. Cloud's Django preset starts a Celery worker only when Valkey is attached, and has no scheduler process, no persistent folder and no Reverb. Rather than add infrastructure the platform does not give a Django app by default, the page shows the database only.

## Deploy it on Spectivis Cloud

1. In Spectivis Cloud, choose New app, then "Deploy a sample", then Django.
2. Leave the Django preset on. It sets the release command to `python manage.py migrate`, starts gunicorn on `0.0.0.0:$PORT` and runs `collectstatic` during the build.
3. Open the app. Add an entry and it appears at the top of the list.

Cloud sets `DJANGO_SECRET_KEY`, `DATABASE_URL`, and `DJANGO_ALLOWED_HOSTS` and `DJANGO_CSRF_TRUSTED_ORIGINS` for every domain the app answers on. `config/settings.py` reads them.

## Run it locally

You need Python 3.14 and uv. Without `DATABASE_URL` the app uses SQLite.

```
uv sync
export DJANGO_DEBUG=true
uv run python manage.py migrate
uv run python manage.py runserver
```

To use MySQL, MariaDB or PostgreSQL, set `DATABASE_URL` first, for example `mysql://root:root@localhost:3306/guestbook` or `postgres://postgres:postgres@localhost:5432/guestbook`. To serve like production, unset `DJANGO_DEBUG`, run `uv run python manage.py collectstatic --noinput` and then `uv run gunicorn --bind 0.0.0.0:8000 config.wsgi:application`.

## Test it

```
uv run --group dev pytest
```

The tests use SQLite, so they need no database server.

## Build check

`railpack plan .` with Railpack 0.43.0 detects the Python provider with uv, on Python 3.14. It runs `uv sync --locked --no-dev` and starts `python manage.py migrate && gunicorn --bind 0.0.0.0:${PORT:-8000} config.wsgi:application`. Cloud removes the `migrate &&` part, since the release command runs it, and adds `collectstatic --noinput` to the build with a throwaway secret key.
