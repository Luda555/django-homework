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