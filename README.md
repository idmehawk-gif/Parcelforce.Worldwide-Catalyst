# Parcelforce Worldwide Catalyst

A Django-based shipping delivery website with a real shipment-tracking backend, branded frontend pages, and deployment guidance for PythonAnywhere.

## Features

- **Core pages**: Home, About, Services, and Track Shipment.
- **Tracking backend**:
  - `Shipment` model for tracking-level parcel data.
  - `TrackingEvent` model for shipment timeline events.
  - Admin-ready management with inline event editing.
- **Tracking UI**:
  - Search by tracking number.
  - Status summary and event timeline rendering.
- **Brand assets**:
  - Logo placeholder (`logo-placeholder.svg`).
  - Template-matching background pattern (`bg-pattern.svg`).
- **Production-ready structure**:
  - Separated app/project modules.
  - Static file configuration.
  - Initial migration included.

## Project Structure

```text
Parcelforce.Worldwide-Catalyst/
├── manage.py
├── requirements.txt
├── .env.example
├── parcelforce_catalyst/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── shipping/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── forms.py
    ├── models.py
    ├── tests.py
    ├── urls.py
    ├── views.py
    ├── migrations/
    │   ├── __init__.py
    │   └── 0001_initial.py
    ├── static/shipping/
    │   ├── css/styles.css
    │   └── images/
    │       ├── bg-pattern.svg
    │       └── logo-placeholder.svg
    └── templates/shipping/
        ├── base.html
        ├── home.html
        ├── about.html
        ├── services.html
        └── track_shipment.html
```

## Local Setup

1. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run migrations:
   ```bash
   python manage.py migrate
   ```
4. Create an admin user:
   ```bash
   python manage.py createsuperuser
   ```
5. Start the development server:
   ```bash
   python manage.py runserver
   ```

Open `http://127.0.0.1:8000/`.

## Loading Sample Tracking Data (optional)

Use Django Admin (`/admin/`) to create a `Shipment` and add associated `TrackingEvent` entries.

Example shipment:
- Tracking number: `PFWC123456789`
- Status: `In Transit`
- Origin: `Coventry, UK`
- Destination: `Manchester, UK`

## PythonAnywhere Deployment Guide

1. Create a PythonAnywhere account and open a **Bash Console**.
2. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd Parcelforce.Worldwide-Catalyst
   ```
3. Create a virtual environment and install dependencies:
   ```bash
   mkvirtualenv --python=/usr/bin/python3.11 pfwc-env
   pip install -r requirements.txt
   ```
4. Run migrations and collect static files:
   ```bash
   python manage.py migrate
   python manage.py collectstatic --noinput
   ```
5. In the **Web** tab, create a new web app (Manual config, Python 3.11).
6. Set the **Virtualenv** path to your environment (`/home/<username>/.virtualenvs/pfwc-env`).
7. Edit the WSGI file to point to this project:
   ```python
   import os
   import sys

   path = '/home/<username>/Parcelforce.Worldwide-Catalyst'
   if path not in sys.path:
       sys.path.append(path)

   os.environ['DJANGO_SETTINGS_MODULE'] = 'parcelforce_catalyst.settings'

   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```
8. Configure **Static files** in the Web tab:
   - URL: `/static/`
   - Directory: `/home/<username>/Parcelforce.Worldwide-Catalyst/staticfiles`
9. Add environment variables in your WSGI file or PythonAnywhere dashboard:
   - `DJANGO_SECRET_KEY`
   - `DJANGO_DEBUG=False`
   - `DJANGO_ALLOWED_HOSTS=<username>.pythonanywhere.com`
10. Reload the web app.

## Notes

- For production, keep `DEBUG=False` and use a strong secret key.
- Consider switching to MySQL or PostgreSQL for production-grade persistence.
