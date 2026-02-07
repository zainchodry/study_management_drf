# Study Management (Django + DRF)

A lightweight study management backend built with Django and Django REST Framework. This repository contains apps for accounts, academics, assignments, reviews, and analytics used to run a school/study management API.

## Tech stack

- Python 3.10+ (adjust per your environment)
- Django (core web framework)
- Django REST Framework (API)

## Repository layout

- `student_management/` — Django project settings and URLs
- `accounts/`, `academics/`, `assignments/`, `reviews/`, `analytics_app/` — main apps
- `manage.py` — Django management utility

## Prerequisites

- Python 3.10 or newer
- Git
- (Optional) Docker and Docker Compose

## Quick start

1. Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies (add a `requirements.txt` if you maintain one):

```bash
pip install -r requirements.txt
```

If you don't have `requirements.txt`, at minimum install:

```bash
pip install Django djangorestframework
```

3. Configure environment variables

Create a `.env` (ignored by git) or set environment variables for `SECRET_KEY`, `DEBUG`, and DB settings. Example `.env`:

```ini
DEBUG=True
SECRET_KEY=replace-with-your-secret
# For production, configure DATABASE_URL or DATABASE settings
```

4. Apply migrations and create a superuser:

```bash
python manage.py migrate
python manage.py createsuperuser
```

5. Run the development server:

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ to view the API root or admin at `/admin/`.

## Running tests

Run Django's test suite:

```bash
python manage.py test
```

If you use `pytest`:

```bash
pytest
```

## Static files & media

- Development: media files are served by Django when `DEBUG=True`.
- Production: configure a proper media/static storage (S3, CDN, or web server) and run:

```bash
python manage.py collectstatic --noinput
```

## Linting & formatting

Recommended tools:

```bash
pip install black isort flake8
black .
isort .
flake8
```

## Docker (optional)

Example build/run commands:

```bash
docker build -t study-management .
docker run --env-file .env -p 8000:8000 study-management
```

## Notes

- The project uses SQLite by default; `db.sqlite3` is ignored in `.gitignore`.
- Keep secrets out of source control; use environment variables or a secrets manager.

## Contributing

1. Fork the repo and create a feature branch.
2. Write tests for new behavior.
3. Open a pull request describing your changes.

## License

Include your chosen license here (e.g., MIT). If you're not sure, add a `LICENSE` file.

---

If you'd like, I can also:

- create a `requirements.txt` pinned to current dependencies,
- add a `Dockerfile` and `docker-compose.yml`, or
- run `git add` + commit this README for you.
