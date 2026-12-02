# Spectivis Cloud sample: Django

A small Django guestbook that shows the parts of an app Spectivis Cloud runs for you.

| Part | How the page shows it |
|---|---|
| Database | Entries are rows in the database, created by `python manage.py migrate`. The app reads `DATABASE_URL`: `mysql://` uses the pure-Python PyMySQL driver and `postgres://` uses `psycopg`. |
| Static files | WhiteNoise serves the collected static files, so no extra web server is needed. |
| Proxy headers | `SECURE_PROXY_SSL_HEADER` tells Django that HTTPS ends at the edge, which sends `X-Forwarded-Proto`. |
| Health check | `GET /up` returns 200 without touching the database. |

There is no Redis. The page is a plain Django template with one small CSS block.

## Deploy it on Spectivis Cloud

1. In Spectivis Cloud, choose New app, then "Deploy a sample", then Django.
2. Leave the Django preset on. It sets the release command to `python manage.py migrate` and starts the app with gunicorn on `0.0.0.0:$PORT`.
3. Open the app. Add an entry and it appears at the top of the list.

Set `DJANGO_SECRET_KEY` to a long random value, `DJANGO_ALLOWED_HOSTS` to your app's host, and `DJANGO_CSRF_TRUSTED_ORIGINS` to `https://` plus your app's host.

## Run it locally

You need Python 3.14, uv, and a MySQL or Postgres database.

```
uv sync
export DJANGO_SECRET_KEY=local-dev-only
export DATABASE_URL='mysql://root:root@localhost:3306/guestbook'
# or: export DATABASE_URL='postgres://postgres:postgres@localhost:5432/guestbook'
uv run python manage.py migrate
uv run python manage.py runserver
```

To serve like production, run `uv run gunicorn --bind 0.0.0.0:8000 config.wsgi:application`.

## Test it

```
uv run --group dev pytest
```

The tests use SQLite, so they need no database server.

## Build check

`railpack plan .` with Railpack 0.43.0 detects the Python provider with uv. The build syncs dependencies and the platform preset adds `DJANGO_SECRET_KEY=dummy python manage.py collectstatic --noinput` before it. The start command serves gunicorn on `0.0.0.0:$PORT` and the release command is `python manage.py migrate`.
