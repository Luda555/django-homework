# Task & Bug Manager

Django project for managing tasks and bugs.

## Technologies

- Python
- Django
- Django REST Framework
- drf-spectacular
- SQLite

## Installation

1. Clone the repository:

git clone https://github.com/Luda555/django-homework.git
cd django-homework

2. Create a virtual environment:

python -m venv .venv

3. Install dependencies:

pip install -r requirements.txt

4. Apply migrations:

python manage.py migrate

5. Run the server:

python manage.py runserver

## REST API

- GET /api/issues/ - get all issues.
- POST /api/issues/ - create a new issue.

## Swagger Documentation

Open: http://127.0.0.1:8000/api/docs/

## Features

- List and create issues through REST API.
- Nested serialization of comments.
- Interactive API documentation with Swagger.