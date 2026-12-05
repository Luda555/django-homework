
import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework.authtoken.models import Token
from study.models import Issue


@pytest.fixture
def user(db):
    return User.objects.create_user(
        username="manager_test",
        password="testpassword123"
    )


@pytest.fixture
def another_user(db):
    return User.objects.create_user(
        username="editor_test",
        password="testpassword123"
    )


@pytest.fixture
def api_client(user):
    client = APIClient()
    token, _ = Token.objects.get_or_create(user=user)
    client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
    return client


@pytest.fixture
def issue(user):
    return Issue.objects.create(
        title="Test issue",
        description="Test description",
        issue_type="task",
        priority="medium",
        status="open",
        author=user,
    )


@pytest.fixture
def another_issue(another_user):
    return Issue.objects.create(
        title="Another issue",
        description="Another description",
        issue_type="bug",
        priority="high",
        status="open",
        author=another_user,
    )


@pytest.mark.django_db
def test_unauthenticated_list():
    response = APIClient().get("/api/issues/")
    assert response.status_code == 401


@pytest.mark.django_db
def test_unauthenticated_create():
    response = APIClient().post("/api/issues/", {
        "title": "New issue",
        "description": "Description",
        "issue_type": "task",
        "priority": "medium",
    })
    assert response.status_code == 401


@pytest.mark.django_db
def test_authenticated_list(api_client):
    response = api_client.get("/api/issues/")
    assert response.status_code == 200


@pytest.mark.django_db
def test_list_shows_only_own_issues(api_client, issue, another_issue):
    response = api_client.get("/api/issues/")
    ids = [item["id"] for item in response.data]
    assert issue.id in ids
    assert another_issue.id not in ids


@pytest.mark.django_db
def test_create_issue(api_client, user):
    response = api_client.post("/api/issues/", {
        "title": "New issue",
        "description": "Description",
        "issue_type": "task",
        "priority": "medium",
    })
    assert response.status_code == 201
    assert response.data["author"] == user.id


@pytest.mark.django_db
def test_retrieve_own_issue(api_client, issue):
    response = api_client.get(f"/api/issues/{issue.id}/")
    assert response.status_code == 200


@pytest.mark.django_db
def test_update_own_issue(api_client, issue):
    response = api_client.patch(
        f"/api/issues/{issue.id}/",
        {"title": "Updated title"},
        format="json",
    )
    assert response.status_code == 200
    assert response.data["title"] == "Updated title"


@pytest.mark.django_db
def test_delete_own_issue(api_client, issue):
    response = api_client.delete(f"/api/issues/{issue.id}/")
    assert response.status_code == 204
    assert not Issue.objects.filter(id=issue.id).exists()


@pytest.mark.django_db
def test_cannot_retrieve_another_users_issue(api_client, another_issue):
    response = api_client.get(f"/api/issues/{another_issue.id}/")
    assert response.status_code == 404


@pytest.mark.django_db
def test_cannot_update_another_users_issue(api_client, another_issue):
    response = api_client.patch(
        f"/api/issues/{another_issue.id}/",
        {"title": "Changed"},
        format="json",
    )
    assert response.status_code == 404


@pytest.mark.django_db
def test_cannot_delete_another_users_issue(api_client, another_issue):
    response = api_client.delete(f"/api/issues/{another_issue.id}/")
    assert response.status_code == 404


@pytest.mark.django_db
def test_close_own_issue(api_client, issue):
    response = api_client.post(f"/api/issues/{issue.id}/close/")
    assert response.status_code == 200
    issue.refresh_from_db()
    assert issue.status == "closed"


@pytest.mark.django_db
def test_filter_issues_by_status(api_client, issue):
    response = api_client.get("/api/issues/?status=open")
    assert response.status_code == 200
    assert all(item["status"] == "open" for item in response.data)


@pytest.mark.django_db
def test_invalid_issue_type(api_client):
    response = api_client.post("/api/issues/", {
        "title": "Invalid issue",
        "description": "Description",
        "issue_type": "invalid",
        "priority": "medium",
    })
    assert response.status_code == 400


@pytest.mark.django_db
def test_invalid_priority(api_client):
    response = api_client.post("/api/issues/", {
        "title": "Invalid priority",
        "description": "Description",
        "issue_type": "task",
        "priority": "invalid",
    })
    assert response.status_code == 400


@pytest.mark.django_db
def test_token_endpoint(user):
    response = APIClient().post("/api/token/", {
        "username": user.username,
        "password": "testpassword123",
    })
    assert response.status_code == 200
    assert "token" in response.data
