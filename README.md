django-devtracker
=================

Simple time tracking and invoice generation web app.

Runs on Django 5.2 LTS and PostgreSQL 19. PostgreSQL does not publish a
separate LTS label; each major release is supported for five years, and 19 is
the newest of those releases.

## Setup

```bash
docker compose up --build
```

The app is at http://localhost:8001 and PostgreSQL is published on host port
5437. Override those with `DEVTRACKER_PORT` and `DEVTRACKER_DB_PORT`.

Create a user from another terminal:

```bash
docker compose exec web python3 manage.py createsuperuser
```

Local Compose keeps using Django's development server. On Heroku the image
runs Gunicorn through `/code/bin/web`, which listens on `$PORT`. Set
`DJANGO_SECRET_KEY`. Heroku Postgres provides `DATABASE_URL`, and `heroku.yml`
applies migrations before the web process starts.
