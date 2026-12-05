# Task & Bug Manager

Django project for managing tasks, bugs, and comments.

## Technologies

- Python
- Django
- Django REST Framework
- drf-spectacular
- SQLite

## Models

- **Issue** – stores tasks and bugs.
- **Comment** – stores comments related to issues.
- **Tag** – stores tags.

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

The API uses Django REST Framework ModelViewSet and DefaultRouter.

### Issues

- GET /api/issues/ – get all issues.
- POST /api/issues/ – create an issue.
- GET /api/issues/{id}/ – get an issue by ID.
- PUT /api/issues/{id}/ – update an issue.
- PATCH /api/issues/{id}/ – partially update an issue.
- DELETE /api/issues/{id}/ – delete an issue.

### Comments

- GET /api/comments/ – get all comments.
- POST /api/comments/ – create a comment.
- GET /api/comments/{id}/ – get a comment by ID.
- PUT /api/comments/{id}/ – update a comment.
- PATCH /api/comments/{id}/ – partially update a comment.
- DELETE /api/comments/{id}/ – delete a comment.

### Tags

- GET /api/tags/ – get all tags.
- POST /api/tags/ – create a tag.
- GET /api/tags/{id}/ – get a tag by ID.
- PUT /api/tags/{id}/ – update a tag.
- PATCH /api/tags/{id}/ – partially update a tag.
- DELETE /api/tags/{id}/ – delete a tag.

## Custom Action

- POST /api/issues/{id}/close/ – close an issue.

## Filtering

Issues can be filtered by status using a query parameter.

Example:

/api/issues/?status=open

## Additional Features

- Automatic assignment of the authenticated user as the issue author.
- Nested serialization of comments in issue details.
- Interactive API documentation with Swagger.

## Swagger Documentation

Open:

http://127.0.0.1:8000/api/docs/

## Authentication and Permissions

The API uses Token Authentication provided by Django REST Framework.

### Authentication

To obtain an authentication token, send a POST request to:

`/api/token/`

Request body:
- username
- password

Use the received token in the Authorization header:

`Authorization: Token your_token`

Unauthenticated users cannot access the API.

### Permissions

- Only authenticated users can access the API.
- Users can view only their own issues.
- Users can create, update and delete their own issues.
- Users cannot modify issues created by other users.

### API Documentation

Swagger documentation is available at:

`http://127.0.0.1:8000/api/docs/`

### Automated Tests

The project uses pytest and pytest-django.

To run all tests:

```bash
pytest -v
```

The test suite covers authentication, permissions, issue creation, retrieval, updating, deletion, filtering and token generation.

## Security

### CSRF Protection
All POST forms include Django's `{% csrf_token %}`.
A POST request without a CSRF token returns HTTP 403.

CSRF protection prevents unauthorized requests from external websites.

### Environment Variables
Sensitive settings are stored in the `.env` file:
- SECRET_KEY
- DEBUG
- ALLOWED_HOSTS

The `.env` file is added to `.gitignore`.

### Secure Cookies
The following settings are enabled:
- SESSION_COOKIE_SECURE = True
- SESSION_COOKIE_HTTPONLY = True
- CSRF_COOKIE_SECURE = True

### Security Middleware
The project uses:
- SecurityMiddleware
- CsrfViewMiddleware
- XFrameOptionsMiddleware

### SQL Injection Protection
SQL queries in sqlite_homework use parameterized queries with `?` placeholders.
No unsafe SQL string concatenation was found.

### Deployment Check
Command: `python manage.py check --deploy`

Two warnings remain:
- W004: HSTS is not configured.
- W008: HTTPS redirect is not enabled.

These settings should be enabled after deploying the project with HTTPS.