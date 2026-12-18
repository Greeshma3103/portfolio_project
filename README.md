# Greeshma — Developer Portfolio

A responsive, dark-gradient Django portfolio with editable content, project and certificate uploads, a replaceable PDF resume, and a validated contact form stored in SQLite.

## Requirements

- Python 3.10 or later
- pip

## Setup on Windows

Open PowerShell in this project folder and run:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open **http://127.0.0.1:8000/** for the portfolio and **http://127.0.0.1:8000/admin/** to manage its content. If PowerShell blocks activation, use `.\venv\Scripts\python.exe` in place of `python` for each command.

## First-time content setup

The initial migration adds editable sample projects, skills, certifications, education, and a profile for Greeshma. Sign in to Django Admin to personalize the profile and social links, add project repositories and demos, upload images/certificates, and set skill percentages if you want to display them. Blank skill percentages are intentionally not presented as proficiency claims.

Upload a PDF in **Resume** to enable the download button and PDF preview. The contact form saves messages in the admin inbox; it does not send email. Uploaded media is served locally while `DEBUG=True`.

## Configuration

For local development, the project uses SQLite and Django's default console email backend. Before deploying, set `DJANGO_SECRET_KEY` to a private random value, set `DJANGO_DEBUG=False`, set `DJANGO_ALLOWED_HOSTS` to a comma-separated list of hostnames, configure a production database and email backend, and serve collected static and uploaded media files with an appropriate web server or object store.

Collect static files for deployment with:

```powershell
python manage.py collectstatic
```

## Useful commands

```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py check
python manage.py test
```
