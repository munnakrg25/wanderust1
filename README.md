# WanderLust

WanderLust is a Django web app for browsing travel destinations and booking trips
and services. It includes user authentication, destination listings, bookings,
and a simple user profile area.

## Features

- User signup, login, and logout
- Destination listing and detail pages
- Trip booking with travel dates
- Optional service booking per destination
- Profile page with booking history
- Media uploads for destination images and profile photos

## Tech Stack

- Django 6.0.1
- SQLite (default development database)
- HTML templates + static assets (CSS/images)

## Project Structure

- `project/` Django project root (settings, URLs, WSGI/ASGI)
- `accounts/` App with models, views, forms, and URLs
- `templates/` HTML templates
- `static/` CSS and images
- `media/` Uploaded images
- `db.sqlite3` Local development database

## Setup (Development)

1) Create and activate a virtual environment.
2) Install dependencies:

```bash
pip install -r project/requirements.txt
```

3) Run migrations:

```bash
python project/manage.py migrate
```

4) Start the dev server:

```bash
python project/manage.py runserver
```

Then visit http://127.0.0.1:8000/ in your browser.

## Common Commands

```bash
python project/manage.py makemigrations
python project/manage.py migrate
python project/manage.py createsuperuser
```

## Notes

- Media files are served in development when `DEBUG = True`.
- Update `ALLOWED_HOSTS` and `SECRET_KEY` before deploying.
